---
name: lumerical-arranque-simulaciones
description: Arrancar y ejecutar simulaciones de Lumerical en este repositorio — abrir la sesión de lumapi, elegir intérprete, directorio de trabajo del motor, correr en background y vigilar el progreso. Úsala SIEMPRE que haya que correr un paso, un barrido o un estudio que toque MODE, FDTD o INTERCONNECT, y también al crear un entorno de simulación nuevo para que arranque sin fricción.
---

# Arrancar simulaciones de Lumerical en este repositorio

Esta skill existe por una razón concreta: **se ha perdido tiempo varias veces
haciendo comprobaciones de entorno en vez de correr la simulación**. La regla de
oro es una sola.

## Regla nº 1 — No hay pre-vuelo. Se corre y ya.

Cuando el usuario pide correr una simulación, **se corre**. No se antepone nada:

- ❌ No sondear la instalación, ni el servidor de licencias, ni puertos, ni
  servicios, ni `License.ini`, ni `tasklist`.
- ❌ No escribir un "smoke test" previo para ver si Lumerical abre.
- ❌ No preguntar si hay licencia disponible.
- ✅ Llamar al punto de entrada del entorno y lanzar el paso.

`lumapi` es el único intermediario. Ha funcionado y hay estudios completos
corridos con él en este repositorio (`plataforma_v2`, `cascada_v2`, con
resultados de FDE, FDTD 3D e INTERCONNECT en disco). Si algo del arranque falla,
**el propio traceback lo dirá**, y ese sí es el momento de mirarlo.

**Excepción en ONL (Juanes, 2026-10-04):** antes de lanzar, se comprueba el turno y
la RAM con la skill `recursos-simulaciones` (`python3 scripts/ram_lumerical.py ...`,
~5 s). No abre Lumerical ni sondea la licencia. **ONL solo corre si el Lumerical
local está libre de la tesis** (y en el cluster, solo sin jobs de la tesis). Si
dice OCUPADO o NO CABE, no se lanza.

## Regla nº 2 — Abrir una sesión es LENTO. No la mates.

Una sesión puede tardar minutos en abrir. **Que tarde no es una prueba de que
esté colgada.** Nunca hay que matar un proceso de Lumerical porque «lleva
mucho»; matarlo destruye la evidencia y, si estaba cargando, tira el trabajo.

Cómo se hace bien:

1. Lanzar el paso **en background** (`run_in_background`), nunca con un
   `timeout` corto que lo decapite.
2. Vigilar el **progreso real**, no el reloj: líneas nuevas en stdout, el `.fsp`
   apareciendo en el directorio de trabajo, puntos escritos en el HDF5
   (`flags/computed`).
3. Solo si NO hay ningún progreso durante mucho tiempo, informar al usuario de
   lo que se observa y **preguntarle**. La decisión de abortar es suya.

## Cómo se abre una sesión

Siempre por el módulo `comun/entorno.py` del estudio. No se reimplementa a mano.

```python
from comun import entorno
app = entorno.abrir_fdtd(ocultar_gui=True)     # o abrir_mode(...)
try:
    ...
finally:
    app.close()                                 # SIEMPRE en finally
```

En un script autocontenido para el cluster, donde no se puede importar del
repositorio, se vendoriza `importar_lumapi()` tal cual. Lo único que no se puede
simplificar:

```python
# Windows: hacen falta LOS DOS directorios de DLL.
# Sin bin/ falla al cargar el solver; sin api/python falla interopapi.dll
# con FileNotFoundError.
for d in (rf"{raiz}\bin", rf"{raiz}\api\python"):
    os.add_dll_directory(d)
sys.path.insert(0, rf"{raiz}\api\python")
import lumapi
```

## Las cuatro trampas del entorno que sí hay que respetar

Ninguna se descubre con un diagnóstico previo; todas están ya resueltas en el
código. Se copian, no se re-investigan.

1. **El motor de FDTD no arranca sobre la UNC de WSL.** Si el `.fsp` vive en
   `\\wsl.localhost\...`, `run()` se cuelga sin error. Todo script que llame a
   `run()` hace `cd()` a un directorio nativo de Windows y guarda ahí el `.fsp`
   antes de correr → `entorno.dir_trabajo_motor()`. MODE/FDE no lo necesita:
   resuelve en proceso.
2. **HDF5 no bloquea archivos sobre esa UNC.** `HDF5_USE_FILE_LOCKING=FALSE`
   hay que exportarlo **antes** de importar `h5py`. Ya lo hace `comun/almacen.py`
   en su cabecera.
3. **Las variables de entorno de Linux no llegan al Python de Windows** salvo
   que estén en `WSLENV`. La configuración se pasa **por argumentos de línea de
   comandos**, no por entorno. Por eso `entorno.py` lee `argv` antes que `os.environ`.
4. **El intérprete no es el mismo que el orquestador.** `main.py` corre bajo el
   Python de **Linux**; los pasos se lanzan con el Python de **Windows**, que es
   el único que ve `lumapi`. La ruta se autodetecta (`_python_ejecutor()`), nunca
   se escribe en el código. Invocar `main.py` con el Python de Windows revienta
   con `UnicodeEncodeError` de cp1252.

## Una sola plaza de licencia

Las simulaciones corren **en serie**, nunca en paralelo. Y un proceso de
Lumerical que quedó vivo retiene la plaza, así que:

- Cerrar siempre en `finally:`.
- `close()` puede dejar el proceso huérfano. En barridos largos conviene barrer
  huérfanos entre puntos, o la RAM se agota en una noche.

## Al crear un entorno de simulación nuevo

Se copia el arranque de un entorno que ya corre (`plataforma_v2`), no se escribe
desde cero: `comun/entorno.py`, `comun/almacen.py`, `main.py` y el patrón
`pasos/pasoNN_*.py` con `_ruta.py`. Así el entorno nuevo hereda las cuatro
trampas ya resueltas y arranca a la primera.

Y todo paso llama `almacen.preparar_paso(PASO, cfg)` al empezar (CLAUDE.md §7);
si el paso elige motor, **después** de resolverlo.

## Local o cluster: decidirlo antes de escribir una línea

| | **LOCAL** (esta máquina) | **CLUSTER** (wegener) |
|---|---|---|
| Lumerical | v202 en Windows | v261 (2026R1) en Docker |
| Se lanza con | `lumapi` directo, Python de Windows (vía `main.py` con el Python de Linux) | `sbatch` → Docker → `python3` de Lumerical |
| Paquetes | numpy, scipy, **h5py**, matplotlib | numpy, scipy, matplotlib · **sin h5py ni pandas** |
| Salida | HDF5 con `flags/computed` | NPZ + JSON + `checkpoint.csv` |
| Código en | `proyecto-final/simulaciones/<estudio>/` | `proyecto-final/cluster/<estudio>/` |
| Para qué | FDE/MODE, varFDTD, GNLSE de una corrida, figuras | FDTD 3D caro, ensambles y barridos paralelos |

Si cabe en local (sesión ~1 GB con la RAM que dé `ram_lumerical.py`, < 6 h), se hace aquí. Lo
demás → skill `cluster-wegener-ordenes`. **Los dos protocolos no se mezclan.**

## El cuelgue de apertura (MODE y FDTD) y qué hacer en ONL

Es el fallo local más frecuente: la tesis lo registró una decena de veces entre septiembre y
octubre de 2026, y ONL lo tuvo en su primer `paso00` (2026-11-19). **Firma** (las tres a la vez):

- `mode-solutions.exe` (o `fdtd-solutions.exe`) **vivo con el tiempo de CPU congelado** en ~3 s
  (MODE; ~7 s en FDTD) entre dos miradas separadas ≥ 30 s;
- memoria pequeña (**< ~100 MB**; una sesión de FDE trabajando ronda 0.6–1 GB);
- el log se quedó en `abriendo sesion MODE` y **no aparece ningún archivo nuevo** del paso (ni
  `.fsp` ni HDF5 nuevos).

Cómo mirarlo, sin tocar nada:
```bash
/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe -NoProfile -Command \
  "Get-Process | Where-Object {\$_.ProcessName -match 'mode|fdtd|ansys|python'} | \
   Select-Object Id,ProcessName,CPU,@{n='MB';e={[int](\$_.WorkingSet64/1MB)}},StartTime | Format-Table -AutoSize"
```
Repetir a los ≥ 30 s: si `CPU` no se mueve y `MB` sigue pequeño, es el cuelgue, no una carga lenta.

Qué hacer (en ONL la autorización de matar sin preguntar **no se hereda** de la tesis):
1. **Guardar la evidencia**: `tasklist.exe /V /FO CSV` filtrado, `tail -50` del log y listado de
   `resultados/<paso>/`, en el scratchpad.
2. **Informar a Juanes con cifras** (hora de inicio, CPU, MB) y pedir permiso para cerrar ese intento.
   Solo se cierran procesos **de ONL** (lanzados por este `main.py`), nunca de la tesis.
3. Si el auto-modo bloquea el `taskkill`, **no se rodea**: Juanes lo ejecuta desde el prompt con
   `! taskkill.exe /PID <pid_mode> /F` y `! taskkill.exe /PID <pid_python> /F`.
4. Relanzar el mismo comando (con `--reanudar` si era un barrido). En la tesis la sesión abría en
   segundos tras el relanzamiento (13 s el 2026-10-04).
5. **Máximo 2 reinicios por trabajo.** Al tercer cuelgue se para y se avisa: un cuelgue que se repite
   no es mala suerte (mirar entonces si hay otra sesión de Lumerical reteniendo la plaza).

## Colas largas (varios pasos o varias horas)

- Un paso suelto: `run_in_background`, sin `setsid`.
- Una cola de horas: `nohup setsid` y un vigía `until grep FIN <log>`; **en serie**, con ~45 s entre
  sesiones (una plaza de licencia); cada paso se salta si su resultado ya existe; un log por paso y
  un `cola_<tanda>.log` con `[fecha] inicio/fin (rc N)`.
- Una cola que podría sobrevivir a un apagado del equipo se lanza **solo con la luz verde de Juanes**.
- Si algo va a tardar más de ~5 min: avisar y vigilar con la skill `vigilancia-procesos-largos`.

## Anatomía de un estudio local y convenciones

`main.py` lanza cada paso en un **subproceso** (intérprete limpio, su propia sesión, un fallo no
tumba a los demás). Comandos: `--listar`, `--perfil rapido`, `--solo <paso>`, `--desde/--hasta`,
`--continuar`, `--escenario <nombre>`, `--reanudar`. Resultados en `resultados/<paso>/<firma>/` con
`salida.json` (contrato) + HDF5; misma firma = misma carpeta (se borra y regenera; por eso existe
`--reanudar`). A Lumerical todo en SI; `SPEED_OF_LIGHT = 299_792_458.0`; HDF5 preasignado con NaN y
`flush()` tras cada punto; figuras PNG + PDF; `.fsp/.lms/.mat` nunca al repo.
Referencia completa: `notas/Ficha_protocolos_simulacion_Lumerical_local_y_cluster.md` (Parte A).
