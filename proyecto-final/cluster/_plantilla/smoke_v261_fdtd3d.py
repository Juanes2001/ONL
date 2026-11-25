#!/usr/bin/env python3
"""
smoke_v261_fdtd3d.py — prueba de humo del cluster (wegener / Lumerical 2026R1).

QUE SIMULA
    Una guia recta de SiN con EL STACK REAL de la plataforma sensora
    (nucleo SiN 850 x 400 nm, BOX de SiO2 abajo, agua n=1.33 arriba), 6 um de
    largo, excitada con el modo fundamental y medida con un monitor de
    expansion modal en el extremo opuesto. Es deliberadamente diminuta: debe
    terminar en segundos.

QUE VERIFICA (este es el verdadero objetivo, no la fisica)
    1. lumapi importa dentro del contenedor y abre una sesion FDTD headless.
    2. El servidor de licencias (1055@LicenciasMed) responde desde el nodo.
    3. El motor FDTD 3D corre de verdad y devuelve datos (T ~ 1.0, no 0.0000).
    4. QUE CADENAS DE 'mode selection' ACEPTA v261 -- el TROUBLESHOOTING del
       cluster dice que v261 rechaza "fundamental TE mode" y quiere
       "fundamental mode". Todo el codigo heredado de este proyecto (escrito
       contra v202) usa la primera. Esto lo resuelve por medida directa, no
       por suposicion.
    5. h5py escribe y el archivo sobrevive al stream tar de vuelta al host.

QUE PRODUCE
    resumen_smoke.json    veredicto legible, con la tabla de 'mode selection'
    smoke_v261_fdtd3d.npz espectro T(lambda) + metadatos completos
    smoke.fsp             proyecto, por si hay que abrirlo en la GUI noVNC

POR QUE NPZ Y NO HDF5
    Medido con sonda_python.py (job 1885): el python3 del contenedor ES el de
    Lumerical (/opt/lumerical/v261/python/bin/python3, 3.13.1) y trae numpy,
    scipy y matplotlib, pero NO h5py. Instalarlo en cada job costaria una
    descarga de PyPI por corrida y una dependencia de red que puede caerse.
    NPZ + JSON es dependencia cero y coincide con lo que ya usan los scripts
    que funcionan en este cluster. En LOCAL se sigue usando HDF5: son dos
    protocolos distintos a proposito, ver .claude/rules/fdtd-cluster.md.

COMO SE CORRE
    No se lanza a mano: lo lanza run_smoke_v261.slurm dentro del contenedor.
    Directorio de trabajo y JOB ID llegan por variables de entorno, porque el
    entorno del host NO cruza al contenedor (igual que en WSL->Windows).

        JS_RUN_DIR=/tmp/js_work_123 SLURM_JOB_ID=123 python3 smoke_v261_fdtd3d.py
"""
from __future__ import annotations

import datetime
import json
import os
import pathlib
import sys
import time

import numpy as np

SPEED_OF_LIGHT = 299_792_458.0  # exacto (CLAUDE.md §7); 3e8 mete 0.07 % de sesgo

# ╔═════════════════════════════════════════════════════════════════════════╗
# ║  CONFIG — todo lo editable, en SI salvo las variables *_NM / *_UM        ║
# ╚═════════════════════════════════════════════════════════════════════════╝
CONFIG = {
    # ── Instalacion de Lumerical DENTRO del contenedor ────────────────────
    # No se escribe la version: la imagen puede reconstruirse con otra. Se
    # resuelve por glob y se toma la mas nueva (patron de los scripts que ya
    # corren aqui, mzi_varfdtd_smoke_cluster.py:34).
    "LUMAPI_GLOB": "/opt/lumerical/v*/api/python",

    # ── Stack real de la plataforma sensora (CLAUDE.md §2) ───────────────
    "LAMBDA0_NM": 1550.0,
    "WG_WIDTH_UM": 0.850,       # ancho vigente del nucleo (plataforma_v2, paso02)
    "WG_HEIGHT_UM": 0.400,      # altura del nucleo SiN, comun a la plataforma
    "N_SIN": 1.99,
    "N_SIO2": 1.4469,           # BOX inferior
    "N_AGUA": 1.33,             # cladding superior: es la zona sensora
    "WG_LENGTH_UM": 6.0,        # tramo recto; solo tiene que caber el modo

    # ── Ventana espectral ─────────────────────────────────────────────────
    # Estrecha a proposito: aqui no se mide dispersion, se comprueba que el
    # monitor devuelve numeros.
    "LAMBDA_START_NM": 1540.0,
    "LAMBDA_STOP_NM": 1560.0,
    "N_FREQ_POINTS": 21,

    # ── Dominio y malla ───────────────────────────────────────────────────
    # mesh accuracy 2 es suficiente para un T~1 en una guia recta y mantiene
    # la corrida en segundos. El objetivo es el arranque, no la precision.
    "MESH_ACCURACY": 2,
    "PML_LAYERS": 12,
    "SIM_Z_BELOW_UM": 1.2,      # BOX bajo el nucleo
    "SIM_Z_ABOVE_UM": 1.2,      # agua sobre el nucleo
    "SIM_Y_HALF_UM": 1.6,       # margen lateral hasta el PML
    "SIM_TIME_FS": 2000.0,      # techo; el autoshutoff corta mucho antes
    "AUTOSHUTOFF_MIN": 1e-5,

    # ── Recursos (los inyecta el .slurm por entorno) ──────────────────────
    "CPU_THREADS_ENV": "JS_CPU_THREADS",
    "CPU_PROCESSES_ENV": "JS_CPU_PROCESSES",

    # ── Criterio de exito ─────────────────────────────────────────────────
    # Una guia recta bien construida transmite casi todo. Por debajo de esto
    # algo esta mal montado y el smoke debe FALLAR, no avisar en voz baja.
    "T_MINIMO_ACEPTABLE": 0.80,
}

# Cadenas candidatas de 'mode selection'. La primera es la que usa todo el
# codigo v202 de este repositorio; la segunda es la que el TROUBLESHOOTING del
# cluster dice que exige v261. Se prueban TODAS y se reporta cual acepta.
MODE_SELECTION_CANDIDATAS = [
    "fundamental TE mode",
    "fundamental TM mode",
    "fundamental mode",
    "user select",
]


def log(msg: str) -> None:
    """stdout con flush: SLURM captura stdout como log del job, y un job que
    muere sin flush no deja rastro de donde iba."""
    print(f"[{datetime.datetime.now():%H:%M:%S}] {msg}", flush=True)


def cargar_lumapi():
    """Resuelve lumapi dentro del contenedor y lo importa.

    En el cluster no hay que anadir directorios de DLL (eso es cosa de
    Windows): basta con meter api/python en sys.path.
    """
    import glob

    rutas = sorted(glob.glob(CONFIG["LUMAPI_GLOB"]))
    if not rutas:
        raise FileNotFoundError(
            f"No hay lumapi bajo {CONFIG['LUMAPI_GLOB']}. "
            "¿Se ejecuto 'source /etc/profile.d/lumerical.sh'? "
            "¿La imagen Docker es la que trae Lumerical instalado?"
        )
    ruta = rutas[-1]  # la mas nueva
    log(f"lumapi encontrado en {ruta} (candidatos: {len(rutas)})")
    sys.path.insert(0, ruta)
    import lumapi  # type: ignore

    return lumapi, ruta


def directorio_de_trabajo() -> pathlib.Path:
    """El .slurm lo pasa por entorno porque el entorno del host no cruza al
    contenedor. Si falta, se cae al directorio actual."""
    d = os.environ.get("JS_RUN_DIR", "").strip()
    p = pathlib.Path(d) if d else pathlib.Path.cwd()
    p.mkdir(parents=True, exist_ok=True)
    return p


def construir_guia(fdtd, cfg: dict) -> dict:
    """Guia recta de SiN sobre BOX de SiO2, con agua encima.

    El stack es ASIMETRICO en z (SiO2 abajo, agua arriba). Esa asimetria es
    fisica, no un descuido: es lo que hace que el modo del sensor vea el
    analito. Y es la razon de que aqui NO se pueda usar la simetria vertical
    que si vale para los anillos espectrometro encapsulados en silice.
    """
    w = cfg["WG_WIDTH_UM"] * 1e-6
    h = cfg["WG_HEIGHT_UM"] * 1e-6
    L = cfg["WG_LENGTH_UM"] * 1e-6
    y_half = cfg["SIM_Y_HALF_UM"] * 1e-6
    z_bajo = cfg["SIM_Z_BELOW_UM"] * 1e-6
    z_alto = cfg["SIM_Z_ABOVE_UM"] * 1e-6

    # Margen para que las cajas de fondo desborden el dominio y no dejen
    # rendijas de aire justo en el PML.
    m = 2e-6

    # BOX de SiO2: de z=-z_bajo a z=0 (el nucleo apoya en z=0).
    fdtd.addrect()
    fdtd.set("name", "BOX_SiO2")
    fdtd.set("x", 0.0); fdtd.set("x span", L + 2 * m)
    fdtd.set("y", 0.0); fdtd.set("y span", 2 * (y_half + m))
    fdtd.set("z min", -(z_bajo + m)); fdtd.set("z max", 0.0)
    fdtd.set("index", cfg["N_SIO2"])

    # Agua: todo lo que hay por encima de z=0 (el nucleo se dibuja despues y
    # tiene prioridad de mallado por orden de creacion).
    fdtd.addrect()
    fdtd.set("name", "AGUA")
    fdtd.set("x", 0.0); fdtd.set("x span", L + 2 * m)
    fdtd.set("y", 0.0); fdtd.set("y span", 2 * (y_half + m))
    fdtd.set("z min", 0.0); fdtd.set("z max", z_alto + m)
    fdtd.set("index", cfg["N_AGUA"])

    # Nucleo de SiN, apoyado sobre el BOX.
    fdtd.addrect()
    fdtd.set("name", "NUCLEO_SiN")
    fdtd.set("x", 0.0); fdtd.set("x span", L + 2 * m)
    fdtd.set("y", 0.0); fdtd.set("y span", w)
    fdtd.set("z min", 0.0); fdtd.set("z max", h)
    fdtd.set("index", cfg["N_SIN"])

    return {"L": L, "w": w, "h": h, "y_half": y_half,
            "z_bajo": z_bajo, "z_alto": z_alto}


def construir_region(fdtd, cfg: dict, geom: dict) -> None:
    """Region FDTD 3D completa, sin simetrias.

    Sin simetria a proposito: el stack es asimetrico en z, y en y la simetria
    valdria pero se renuncia a ella para que este smoke mida el caso
    desnudo. Una simetria mal puesta da resultados plausibles y falsos.
    """
    fdtd.addfdtd()
    fdtd.set("dimension", "3D")
    fdtd.set("x", 0.0)
    fdtd.set("x span", geom["L"])
    fdtd.set("y", 0.0)
    fdtd.set("y span", 2 * geom["y_half"])
    fdtd.set("z min", -geom["z_bajo"])
    fdtd.set("z max", geom["z_alto"])
    fdtd.set("mesh accuracy", cfg["MESH_ACCURACY"])
    fdtd.set("pml layers", cfg["PML_LAYERS"])
    fdtd.set("simulation time", cfg["SIM_TIME_FS"] * 1e-15)
    fdtd.set("auto shutoff min", cfg["AUTOSHUTOFF_MIN"])
    # El fondo es agua: lo que no cubre ninguna estructura queda como analito.
    fdtd.set("background index", cfg["N_AGUA"])


def probar_mode_selection(fdtd, nombre_objeto: str) -> dict:
    """Prueba cada cadena de 'mode selection' y registra cual acepta v261.

    ESTE es el resultado que justifica el smoke. `set` sobre un valor invalido
    SI lanza excepcion (a diferencia de las trampas silenciosas), asi que se
    puede sondear con try/except sin gastar una corrida.
    """
    resultado = {}
    fdtd.select(nombre_objeto)
    for cadena in MODE_SELECTION_CANDIDATAS:
        try:
            fdtd.set("mode selection", cadena)
            resultado[cadena] = "ACEPTADA"
        except Exception as exc:  # noqa: BLE001
            resultado[cadena] = f"RECHAZADA: {str(exc).strip()[:120]}"
    return resultado


def configurar_recursos(fdtd, cfg: dict) -> dict:
    """Fija procesos, hilos y MPI del recurso de cómputo del solver.

    ⚠ ESTO NO ES OPCIONAL EN ESTE CLUSTER. Sin configurarlo, `run()` vuelve en
    0.1 s sin simular nada y sin lanzar ninguna excepcion: el job manager por
    defecto intenta MPI, OpenMPI deduce el prefijo '/' y falla en silencio.
    Medido en el job 1886. Es la misma clase de fallo que el job manager en
    MPI con el servicio parado que ya mordio a este proyecto en Windows.

    Patron tomado de ~/raven_sims/FDTD_Validaciones/rr_add_drop_varfdtd_cluster.py,
    que es la version que ya sobrevivio a los fallos reales de este cluster.
    """
    procesos = int(os.environ.get(cfg["CPU_PROCESSES_ENV"], "1") or 1)
    hilos = int(os.environ.get(cfg["CPU_THREADS_ENV"], "") or
                os.environ.get("SLURM_CPUS_PER_TASK", "") or
                (os.cpu_count() or 1))
    info = {"procesos": procesos, "hilos": hilos, "configurado": False}

    try:
        n = int(fdtd.getresource("FDTD"))
        for i in range(1, n + 1):
            fdtd.setresource("FDTD", i, "active", 1 if i == 1 else 0)
        try:
            fdtd.setresource("FDTD", 1, "device type", "CPU")
        except Exception:  # noqa: BLE001
            pass
        fdtd.setresource("FDTD", 1, "processes", procesos)
        fdtd.setresource("FDTD", 1, "threads", hilos)

        for prop in ("mpi executable", "MPI executable"):
            try:
                fdtd.setresource("FDTD", 1, prop, "/usr/bin/mpiexec")
                info["mpi"] = prop
                break
            except Exception:  # noqa: BLE001
                continue

        for prop in ("environment", "environment variables"):
            try:
                fdtd.setresource("FDTD", 1, prop,
                                 "OPAL_PREFIX=/usr\nOMPI_MCA_opal_prefix=/usr")
                info["env"] = prop
                break
            except Exception:  # noqa: BLE001
                continue

        info["configurado"] = True
        info["n_recursos"] = n
    except Exception as exc:  # noqa: BLE001
        info["error"] = f"{type(exc).__name__}: {exc}"

    return info


def encontrar_motor() -> str:
    """Localiza el binario del motor FDTD dentro del contenedor."""
    import glob as _glob

    candidatos = []
    if os.environ.get("FDTD_ENGINE"):
        candidatos.append(os.environ["FDTD_ENGINE"])
    candidatos += sorted(_glob.glob("/opt/lumerical/v*/bin/fdtd-engine-ompi-lcl"),
                         reverse=True)
    candidatos += sorted(_glob.glob("/opt/lumerical/v*/bin/fdtd-engine"),
                         reverse=True)
    for c in candidatos:
        if os.path.exists(c):
            return c
    raise RuntimeError("No se encontro fdtd-engine-ompi-lcl en /opt/lumerical/v*/bin")


def correr_motor(fsp: pathlib.Path, log: pathlib.Path, hilos: int) -> dict:
    """Lanza el motor FDTD por subprocess sobre el .fsp ya guardado.

    ⚠ ESTE ES EL CAMINO OBLIGATORIO EN ESTE CLUSTER, no una optimizacion.
    `fdtd.run()` de lumapi es un NO-OP en esta imagen: vuelve en 0.07 s
    incluso sobre un proyecto vacio, no deja ningun log de motor y no produce
    ningun resultado -- y no lanza ninguna excepcion. Medido en los jobs
    1886-1889. El binario del motor, en cambio, funciona perfectamente lanzado
    a mano (job 1889: inicializo al 100 %, exit 0).

    Es el mismo patron que usa ~/raven_sims/rr_varfdtd_fsr/, que es el paquete
    que ya resolvio esto en este cluster.
    """
    import subprocess

    motor = encontrar_motor()
    comando = [motor, "-t", str(hilos), str(fsp)]
    entorno = os.environ.copy()
    entorno.setdefault("OPAL_PREFIX", "/usr")
    entorno.setdefault("OMPI_MCA_opal_prefix", "/usr")

    log_txt = "[MOTOR] " + " ".join(comando) + "\n"
    t0 = time.time()
    r = subprocess.run(comando, cwd=str(fsp.parent), env=entorno,
                       text=True, capture_output=True)
    dt = time.time() - t0

    log.write_text(log_txt + "\n[STDOUT]\n" + r.stdout +
                   "\n\n[STDERR]\n" + r.stderr, encoding="utf-8")

    info = {"motor": motor, "hilos": hilos, "returncode": r.returncode,
            "segundos": round(dt, 2)}
    if r.returncode != 0:
        raise RuntimeError(
            f"El motor FDTD fallo con codigo {r.returncode}. Ver {log}\n"
            f"STDERR: {r.stderr.strip()[:400]}"
        )
    return info


def construir_fuente_y_monitores(fdtd, cfg: dict, geom: dict,
                                 modo: str) -> None:
    """Fuente de modo en -x y par dft_/exp_ en +x.

    Un monitor de expansion NO graba campos por si mismo: expande los de un
    monitor DFT que hay que ligarle con setexpansion(). Sin esa llamada el job
    termina entero y sin datos, y no avisa.
    """
    x_src = -geom["L"] / 2 + 1.0e-6
    x_mon = +geom["L"] / 2 - 1.0e-6
    y_span = 2 * geom["y_half"] * 0.9
    z_min = -geom["z_bajo"] * 0.9
    z_max = geom["z_alto"] * 0.9

    # En FDTD 3D la fuente de modo es addmode(); addmodesource() es de
    # MODE/varFDTD y aqui lanzaria error.
    fdtd.addmode()
    fdtd.set("name", "fuente")
    fdtd.set("injection axis", "x-axis")
    fdtd.set("direction", "forward")
    fdtd.set("x", x_src)
    fdtd.set("y", 0.0); fdtd.set("y span", y_span)
    fdtd.set("z min", z_min); fdtd.set("z max", z_max)
    fdtd.set("mode selection", modo)

    fdtd.addpower()
    fdtd.set("name", "dft_salida")
    fdtd.set("monitor type", "2D X-normal")
    fdtd.set("x", x_mon)
    fdtd.set("y", 0.0); fdtd.set("y span", y_span)
    fdtd.set("z min", z_min); fdtd.set("z max", z_max)

    fdtd.addmodeexpansion()
    fdtd.set("name", "exp_salida")
    fdtd.set("monitor type", "2D X-normal")
    fdtd.set("x", x_mon)
    fdtd.set("y", 0.0); fdtd.set("y span", y_span)
    fdtd.set("z min", z_min); fdtd.set("z max", z_max)
    # La MISMA cadena que la fuente. Si difieren, el solapamiento da cero
    # exacto sin ningun error.
    fdtd.set("mode selection", modo)
    fdtd.setexpansion("salida", "dft_salida")

    # v261: los limites espectrales se fijan globalmente y los monitores los
    # heredan; ponerlos monitor a monitor da 'property is inactive'.
    fdtd.setglobalsource("wavelength start", cfg["LAMBDA_START_NM"] * 1e-9)
    fdtd.setglobalsource("wavelength stop", cfg["LAMBDA_STOP_NM"] * 1e-9)
    fdtd.setglobalmonitor("frequency points", int(cfg["N_FREQ_POINTS"]))


def escribir_npz(ruta: pathlib.Path, cfg: dict, lam: np.ndarray,
                 T: np.ndarray, meta: dict) -> None:
    """Resultados en NPZ + metadatos en JSON dentro del propio archivo.

    Equivalente funcional del HDF5 que se usa en local: `computed` hace de
    `flags/computed` y `metadata_json` de `metadata/`. Un lector local puede
    convertirlo a HDF5 sin perder nada.
    """
    np.savez_compressed(
        ruta,
        lambda_m=lam,
        T_forward=T,
        computed=np.array(True),
        metadata_json=np.array(
            json.dumps({**cfg, **meta}, default=str, ensure_ascii=False)
        ),
    )


def main() -> int:
    t0 = time.time()
    run_dir = directorio_de_trabajo()
    log(f"directorio de trabajo: {run_dir}")
    log(f"job SLURM: {os.environ.get('SLURM_JOB_ID', '(suelto)')}")
    # DISPLAY no es cosmetico: sin el, la sesion abre y guarda pero run() no
    # lanza el motor y vuelve en decimas de segundo, sin error (jobs 1886-1887).
    log(f"DISPLAY={os.environ.get('DISPLAY', '(sin definir)')} "
        f"ANSYSLMD_LICENSE_FILE={os.environ.get('ANSYSLMD_LICENSE_FILE', '(sin definir)')}")

    lumapi, ruta_lumapi = cargar_lumapi()

    veredicto: dict = {
        "fecha": datetime.datetime.now().isoformat(timespec="seconds"),
        "job_id": os.environ.get("SLURM_JOB_ID", ""),
        "nodo": os.uname().nodename,
        "ruta_lumapi": ruta_lumapi,
        "pasos": {},
    }

    fdtd = None
    try:
        log("abriendo sesion FDTD headless (puede tardar: NO es un cuelgue)...")
        t_ses = time.time()
        fdtd = lumapi.FDTD(hide=True)
        log(f"sesion abierta en {time.time() - t_ses:.1f} s")
        veredicto["pasos"]["sesion_lumapi"] = "OK"

        try:
            version = str(fdtd.getv("__version__")) if False else ""
        except Exception:  # noqa: BLE001
            version = ""
        # La version fiable viene del propio path de instalacion.
        veredicto["version_detectada"] = ruta_lumapi

        log("construyendo geometria...")
        geom = construir_guia(fdtd, CONFIG)
        construir_region(fdtd, CONFIG, geom)
        veredicto["pasos"]["geometria"] = "OK"

        # ── El sondeo que justifica todo esto ──────────────────────────────
        log("sondeando cadenas de 'mode selection' aceptadas por esta version...")
        fdtd.addmode()
        fdtd.set("name", "sonda_modo")
        fdtd.set("injection axis", "x-axis")
        fdtd.set("x", 0.0)
        fdtd.set("y", 0.0); fdtd.set("y span", 2 * geom["y_half"] * 0.9)
        fdtd.set("z min", -geom["z_bajo"] * 0.9)
        fdtd.set("z max", geom["z_alto"] * 0.9)
        tabla = probar_mode_selection(fdtd, "sonda_modo")
        for cadena, estado in tabla.items():
            log(f"    {cadena!r:26} -> {estado}")
        veredicto["mode_selection"] = tabla
        fdtd.select("sonda_modo")
        fdtd.delete()

        aceptadas = [c for c, e in tabla.items() if e == "ACEPTADA"]
        if not aceptadas:
            raise RuntimeError(
                "Ninguna cadena de 'mode selection' fue aceptada. "
                "La API de esta version difiere mas de lo previsto."
            )
        # Preferencia: la TE explicita si existe (es la que usa el codigo del
        # repositorio); si no, la generica.
        modo = ("fundamental TE mode" if "fundamental TE mode" in aceptadas
                else aceptadas[0])
        log(f"se usara mode selection = {modo!r}")
        veredicto["mode_selection_elegida"] = modo

        log("montando fuente y monitores...")
        construir_fuente_y_monitores(fdtd, CONFIG, geom, modo)
        veredicto["pasos"]["monitores"] = "OK"

        fsp = run_dir / "smoke.fsp"
        fdtd.save(str(fsp))
        log(f"proyecto guardado: {fsp}")

        log("configurando el recurso de computo del solver...")
        recursos = configurar_recursos(fdtd, CONFIG)
        log(f"    {recursos}")
        veredicto["recursos"] = recursos
        if not recursos["configurado"]:
            log("    ⚠ no se pudo configurar el recurso: run() puede no simular")

        # ── El motor, por subprocess. NO por fdtd.run(). Ver correr_motor(). ──
        hilos = int(os.environ.get(CONFIG["CPU_THREADS_ENV"], "") or
                    os.environ.get("SLURM_CPUS_PER_TASK", "") or 1)
        log(f"lanzando el motor FDTD por subprocess con {hilos} hilos...")
        info_motor = correr_motor(fsp, run_dir / "engine.log", hilos)
        dt_run = info_motor["segundos"]
        log(f"    motor: {info_motor['motor']}")
        log(f"    exit={info_motor['returncode']} en {dt_run} s")
        veredicto["motor"] = info_motor
        veredicto["segundos_run"] = dt_run
        veredicto["pasos"]["run"] = "OK"

        if dt_run < 1.0:
            log("    ⚠ el motor volvio sospechosamente rapido")

        # El .fsp ya contiene los resultados: hay que releerlo en la sesion.
        log("recargando el proyecto con los resultados...")
        fdtd.load(str(fsp))

        # Antes de pedir el resultado, listar los que el monitor ofrece de
        # verdad. Si la expansion no quedo ligada, aqui se ve.
        try:
            disponibles = str(fdtd.getresult("exp_salida"))
            log(f"resultados que ofrece exp_salida: {disponibles!r}")
            veredicto["resultados_exp_salida"] = disponibles
        except Exception as exc:  # noqa: BLE001
            log(f"no se pudo listar resultados de exp_salida: {exc}")

        log("leyendo el monitor de expansion...")
        r = fdtd.getresult("exp_salida", "expansion for salida")
        lam = np.real(np.array(r["lambda"])).flatten()
        T = np.real(np.array(r["T_forward"])).flatten()

        t_medio = float(np.nanmean(T))
        veredicto["T_forward_medio"] = round(t_medio, 6)
        veredicto["T_forward_min"] = round(float(np.nanmin(T)), 6)
        veredicto["T_forward_max"] = round(float(np.nanmax(T)), 6)
        veredicto["n_puntos"] = int(T.size)
        log(f"T_forward: medio={t_medio:.4f} min={T.min():.4f} max={T.max():.4f} "
            f"sobre {T.size} puntos")

        npz = run_dir / "smoke_v261_fdtd3d.npz"
        escribir_npz(npz, CONFIG, lam, T,
                     {"ruta_lumapi": ruta_lumapi,
                      "mode_selection": modo,
                      "segundos_run": dt_run})
        log(f"NPZ escrito: {npz} ({npz.stat().st_size} bytes)")
        veredicto["pasos"]["npz"] = "OK"

        # ── Criterio de exito, explicito ──────────────────────────────────
        if not np.isfinite(t_medio):
            raise RuntimeError("T_forward no es finito: el monitor no midio nada.")
        if t_medio == 0.0:
            raise RuntimeError(
                "T_forward = 0.0000 exacto: configuracion, no fisica. "
                "Sospechar de setexpansion() o de 'mode selection' desalineada."
            )
        if t_medio < CONFIG["T_MINIMO_ACEPTABLE"]:
            raise RuntimeError(
                f"T_forward medio {t_medio:.4f} < {CONFIG['T_MINIMO_ACEPTABLE']}: "
                "una guia recta deberia transmitir casi todo."
            )

        veredicto["exito"] = True
        veredicto["segundos_total"] = round(time.time() - t0, 2)

    except Exception as exc:  # noqa: BLE001
        veredicto["exito"] = False
        veredicto["error"] = f"{type(exc).__name__}: {exc}"
        log(f"FALLO: {veredicto['error']}")
        raise
    finally:
        # Cerrar SIEMPRE: una sesion viva retiene la plaza de licencia.
        if fdtd is not None:
            try:
                fdtd.close()
                log("sesion cerrada")
            except Exception:  # noqa: BLE001
                pass
        (run_dir / "resumen_smoke.json").write_text(
            json.dumps(veredicto, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        log(f"resumen escrito: {run_dir / 'resumen_smoke.json'}")

    log(f"TOTAL {veredicto['segundos_total']} s")
    print("SMOKE_V261_FDTD3D_OK", flush=True)  # marcador que busca el .slurm
    return 0


if __name__ == "__main__":
    sys.exit(main())
