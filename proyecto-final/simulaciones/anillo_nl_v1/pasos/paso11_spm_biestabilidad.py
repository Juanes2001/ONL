"""
paso11_spm_biestabilidad.py — SPM dentro del anillo: resonancia inclinada, biestabilidad e histéresis.

Teoría: proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf §3–4.
Ecuación de un modo, normalizada (τ = κt/2, Ψ = sqrt(2g/κ) a, ζ = 2(ω0 − ω_p)/κ, f² = P_in/P_th):
    dΨ/dτ = −(1 + iζ)Ψ + i|Ψ|²Ψ + f
Estado estacionario: ρ[1 + (ζ − ρ)²] = f², ρ = |Ψ|².  P_th = κ² n_g² L / (8 η γ c²).
Estabilidad (solo frente a perturbaciones del MISMO modo): inestable si 1 + (ζ − ρ)(ζ − 3ρ) < 0.
Salida por el through: T = |1 − 2ηΨ/f|².

Qué se hace:
 1. Analítico: raíces de la cúbica y rama inestable; f² crítico de la biestabilidad (8/(3√3)).
 2. Integración temporal (RK4, paso fijo) con barrido LENTO del láser hacia el rojo y de vuelta:
    la resonancia sube por la rama alta y cae en el pliegue; al volver salta en el otro pliegue
    (histéresis). Validación: los saltos deben caer en los pliegues de la cúbica (tolerancia en ζ).
 3. Traducción a un anillo real: n_g y γ del contrato de paso10; tabla de umbrales P_th y potencia
    mínima de biestabilidad (1.54 P_th) para el anillo sensor en agua y anillos con SiO₂.
Límites declarados: sin efecto termo-óptico (en CW suele dominar); un solo modo (la inestabilidad
hacia otros modos —MI, FWM— la tratará la LLE).
"""
from __future__ import annotations

import math

import numpy as np

import _ruta  # noqa: F401
from comun import almacen, entorno, graficas
from comun import plataforma as P

PASO = "paso11_spm_biestabilidad"
C = P.SPEED_OF_LIGHT

CONFIG = {
    "F2": [0.5, 1.0, 1.54, 3.0, 6.0],          # f² = P_in/P_th para las curvas
    "ZETA_MIN": -2.0, "ZETA_MAX": 10.0,
    "TAU_BARRIDO": 4000.0, "DTAU": 0.02,       # barrido de ζ: dζ/dτ = 0.003 (adiabático: ≪ 1)
    "TOL_PLIEGUE": 0.08,                       # tolerancia en ζ entre salto simulado y pliegue analítico
    # Anillo de ejemplo para las unidades físicas (paso10: TE0, SiO2, W = 1.5 µm, R = 100 µm)
    "ANILLO_EJEMPLO": {"clave": "sio2_te_W1500_R100", "Q_INT": 3.74e5, "ETA": 0.5},
    "P_IN_MW": [10.0, 100.0, 200.0, 400.0, 800.0],
    # Tabla de umbrales: (etiqueta, clave de paso10, Q_L, η)
    "TABLA": [
        ["Sensor de la tesis, agua, W 0.8 (≈0.85), R 18.24, add-drop", "analito_te_W800_R18.2372", 9536.0, 0.487],
        ["SiO₂, W 1.0, R 18.24, crítico", "sio2_te_W1000_R18.2372", 1.87e5, 0.5],
        ["SiO₂, W 1.5, R 18.24, crítico", "sio2_te_W1500_R18.2372", 1.87e5, 0.5],
        ["SiO₂, W 1.5, R 50, crítico", "sio2_te_W1500_R50", 1.87e5, 0.5],
        ["SiO₂, W 1.5, R 100, crítico", "sio2_te_W1500_R100", 1.87e5, 0.5],
        ["SiO₂, W 2.2, R 100, crítico", "sio2_te_W2200_R100", 1.87e5, 0.5],
        ["SiO₂, W 1.5, R 200, crítico", "sio2_te_W1500_R200", 1.87e5, 0.5],
    ],
}
RAPIDO = {"TAU_BARRIDO": 800.0, "F2": [1.0, 3.0]}

F2_CRIT = 8 / (3 * math.sqrt(3))


def raices(zeta, f2):
    """Raíces reales positivas de ρ³ − 2ζρ² + (ζ²+1)ρ − f² = 0, con su estabilidad."""
    out = []
    for z in zeta:
        r = np.roots([1.0, -2 * z, z * z + 1, -f2])
        r = np.sort(r[np.abs(r.imag) < 1e-9].real)
        out.append([(float(x), bool(1 + (z - x) * (z - 3 * x) >= 0)) for x in r if x > 0])
    return out


def pliegues(f2):
    """ζ de los dos pliegues (extremos locales de ζ(ρ) en la rama ζ = ρ + sqrt(f²/ρ − 1))."""
    if f2 <= F2_CRIT:
        return None
    rho = np.linspace(1e-3, f2, 400001)
    z = rho + np.sqrt(np.clip(f2 / rho - 1, 0, None))
    dz = np.diff(z)
    i = np.where(np.sign(dz[1:]) != np.sign(dz[:-1]))[0] + 1
    zs = sorted(float(z[k]) for k in i)
    return (zs[0], zs[-1]) if len(zs) >= 2 else None


def integrar(f2_list, cfg, sentido):
    """RK4 vectorizado sobre los f²; ζ se barre linealmente en el tiempo."""
    f = np.sqrt(np.array(f2_list, dtype=float))
    n = int(cfg["TAU_BARRIDO"] / cfg["DTAU"])
    z0, z1 = (cfg["ZETA_MIN"], cfg["ZETA_MAX"]) if sentido > 0 else (cfg["ZETA_MAX"], cfg["ZETA_MIN"])
    h = cfg["DTAU"]
    # arranque en el estado estacionario del extremo (rama única: lejos de resonancia)
    psi = np.array([min(raices([z0], x * x)[0], key=lambda t: t[0])[0] for x in f], dtype=complex)
    psi = np.array([f[i] / (1 + 1j * z0 - 1j * psi[i].real) for i in range(len(f))])
    for _ in range(30):   # refinamiento de punto fijo del estado inicial
        psi = f / (1 + 1j * z0 - 1j * np.abs(psi) ** 2)
    rhs = lambda p, z: -(1 + 1j * z) * p + 1j * np.abs(p) ** 2 * p + f
    guardar = max(1, n // 4000)
    Z, R, PS = [], [], []
    for k in range(n + 1):
        z = z0 + (z1 - z0) * k / n
        if k % guardar == 0:
            Z.append(z); R.append(np.abs(psi) ** 2); PS.append(psi.copy())
        if k == n:
            break
        zm = z0 + (z1 - z0) * (k + 0.5) / n
        zn = z0 + (z1 - z0) * (k + 1) / n
        k1 = rhs(psi, z); k2 = rhs(psi + h / 2 * k1, zm); k3 = rhs(psi + h / 2 * k2, zm); k4 = rhs(psi + h * k3, zn)
        psi = psi + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.array(Z), np.array(R), np.array(PS)


def salto(Z, Rcol):
    """ζ donde la carga cambia más bruscamente (el salto de rama)."""
    d = np.abs(np.diff(Rcol))
    i = int(np.argmax(d))
    return float(0.5 * (Z[i] + Z[i + 1])), float(d[i])


def anillo_fisico(fila10, Q_L, eta):
    lam = fila10["lambda0_nm"] * 1e-9
    w0 = 2 * math.pi * C / lam
    L = 2 * math.pi * fila10["R_um"] * 1e-6
    k = w0 / Q_L
    ng, gam = fila10["ng"], fila10["gamma"]
    Pth = k ** 2 * ng ** 2 * L / (8 * eta * gam * C ** 2)
    return {"lambda0_nm": lam * 1e9, "kappa_2pi_GHz": k / 2 / math.pi / 1e9, "Q_L": Q_L, "eta": eta,
            "ng": ng, "gamma": gam, "L_um": L * 1e6, "P_th_mW": Pth * 1e3,
            "P_biest_min_mW": F2_CRIT * Pth * 1e3,
            "FWHM_pm": lam ** 2 * k / (2 * math.pi * C) * 1e12,
            "realce_Pc_Pin": 2 * eta * (fila10["FSR_GHz"] * 1e9 * 2 * math.pi / k) / math.pi}


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.abrir_paso(PASO, cfg)
    c10 = almacen.leer_contrato("paso10_dispersion_anillo")["casos"]

    # 1) analítico
    zeta = np.linspace(cfg["ZETA_MIN"], cfg["ZETA_MAX"], 1201)
    ramas = {f"{f2:g}": raices(zeta, f2) for f2 in cfg["F2"]}
    # f² crítico numérico: menor f² para el que el discriminante de la cúbica es > 0 en algún ζ
    # (tres raíces reales). Bisección en f² sobre una rejilla fina de ζ.
    from scipy.optimize import minimize_scalar

    def disc(z, f2):
        bb, cc, dd = -2 * z, z * z + 1, -f2
        return 18 * bb * cc * dd - 4 * bb ** 3 * dd + bb ** 2 * cc ** 2 - 4 * cc ** 3 - 27 * dd ** 2

    def tres_raices(f2):   # máximo continuo del discriminante en ζ (la ventana se cierra como (f²−f²c)^(3/2))
        r = minimize_scalar(lambda z: -disc(z, f2), bounds=(1.0, 3.0), method="bounded",
                            options={"xatol": 1e-12})
        return bool(-r.fun > 0)
    lo, hi = 1.0, 2.0
    for _ in range(50):
        mid = 0.5 * (lo + hi)
        lo, hi = (lo, mid) if tres_raices(mid) else (mid, hi)
    f2c_num = 0.5 * (lo + hi)
    print(f"[{PASO}] f² crítico: numérico {f2c_num:.4f} | analítico 8/(3√3) = {F2_CRIT:.4f}", flush=True)

    # 2) integración temporal, ida (hacia el rojo: ζ creciente) y vuelta
    Zi, Ri, _ = integrar(cfg["F2"], cfg, +1)
    Zv, Rv, _ = integrar(cfg["F2"], cfg, -1)
    val = {"f2c_num": f2c_num, "f2c_teo": F2_CRIT, "casos": {}}
    ok = abs(f2c_num - F2_CRIT) < 1e-4
    for j, f2 in enumerate(cfg["F2"]):
        pl = pliegues(f2)
        zi, di = salto(Zi, Ri[:, j]); zv, dv = salto(Zv, Rv[:, j])
        caso = {"pliegues": pl, "salto_ida": zi, "salto_vuelta": zv, "tamano_ida": di}
        if pl:   # biestable: la ida salta en el pliegue alto, la vuelta en el bajo
            e1, e2 = zi - pl[1], zv - pl[0]
            caso.update({"error_ida": e1, "error_vuelta": e2})
            ok_c = abs(e1) <= cfg["TOL_PLIEGUE"] and abs(e2) <= cfg["TOL_PLIEGUE"]
            print(f"[{PASO}] f² = {f2:4.2f}: pliegues ζ = {pl[0]:.3f} / {pl[1]:.3f} | saltos simulados "
                  f"vuelta {zv:.3f} / ida {zi:.3f} | errores {e2:+.3f} / {e1:+.3f} → {'OK' if ok_c else 'FALLA'}", flush=True)
            ok &= ok_c
        else:   # sin biestabilidad: ida y vuelta deben coincidir (sin histéresis)
            hist = float(np.max(np.abs(np.interp(Zi, Zv[::-1], Rv[::-1, j]) - Ri[:, j])))
            caso["histeresis_max_rho"] = hist
            print(f"[{PASO}] f² = {f2:4.2f}: monoestable; diferencia ida/vuelta máx. Δρ = {hist:.3e}", flush=True)
            ok &= hist < 0.05
        val["casos"][f"{f2:g}"] = caso
    val["ok"] = bool(ok)
    print(f"[{PASO}] {'VALIDACION OK' if ok else 'VALIDACION FALLA'}", flush=True)

    # 3) unidades físicas
    tabla = []
    for etq, clave, Q, eta in cfg["TABLA"]:
        if clave not in c10:
            continue
        fila = anillo_fisico(c10[clave], Q, eta)
        fila["anillo"] = etq
        tabla.append(fila)
        print(f"  {etq:58s} Q_L {Q:9.3g}  FWHM {fila['FWHM_pm']:7.2f} pm  realce {fila['realce_Pc_Pin']:7.1f}  "
              f"P_th {fila['P_th_mW']:10.1f} mW  biestable desde {fila['P_biest_min_mW']:10.1f} mW", flush=True)
    ej = cfg["ANILLO_EJEMPLO"]
    fis = anillo_fisico(c10[ej["clave"]], ej["Q_INT"] / 2, ej["ETA"])   # acoplo crítico: Q_L = Q_int/2
    f2_fis = [p / fis["P_th_mW"] for p in cfg["P_IN_MW"]]
    cfg_f = dict(cfg); cfg_f["ZETA_MAX"] = max(cfg["ZETA_MAX"], 1.2 * max(f2_fis) + 3)
    Zfi, Rfi, Pfi = integrar(f2_fis, cfg_f, +1)
    Zfv, Rfv, Pfv = integrar(f2_fis, cfg_f, -1)

    figuras(cfg, zeta, ramas, Zi, Ri, Zv, Rv, fis, f2_fis, (Zfi, Pfi, Zfv, Pfv), tabla)
    almacen.escribir_contrato(PASO, {"validacion": val, "tabla_umbrales": tabla, "anillo_ejemplo": fis,
                                     "f2_ejemplo": f2_fis}, cfg)
    return 0 if ok else 1


def figuras(cfg, zeta, ramas, Zi, Ri, Zv, Rv, fis, f2_fis, fisio, tabla):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    cols = ["#666666", "#257de0", "#00b894", "#f2a600", "#e24d8b", "#7f3fbf"]

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.3), sharey=True)
    for j, f2 in enumerate(cfg["F2"]):
        col = cols[j % len(cols)]
        est = [(z, r) for z, rs in zip(zeta, ramas[f"{f2:g}"]) for r, s in rs if s]
        ine = [(z, r) for z, rs in zip(zeta, ramas[f"{f2:g}"]) for r, s in rs if not s]
        ax[0].plot(*zip(*est), ".", ms=1.5, color=col, label=f"f² = {f2:g}")
        if ine:
            ax[0].plot(*zip(*ine), ".", ms=1.0, color=col, alpha=0.25)
        ax[1].plot(Zi, Ri[:, j], "-", color=col, lw=1.6, label=f"f² = {f2:g}, ida (→ rojo)")
        ax[1].plot(Zv, Rv[:, j], "--", color=col, lw=1.2)
    ax[0].set_title("Analítico: cúbica de Kerr (tenue = rama inestable)", fontsize=10, loc="left")
    ax[1].set_title("Integración temporal: barrido lento del láser\n(línea: hacia el rojo; trazos: de vuelta)",
                    fontsize=10, loc="left")
    for a in ax:
        a.set_xlabel("Desintonía normalizada ζ = 2(ω₀ − ω_p)/κ"); a.set_xlim(cfg["ZETA_MIN"], cfg["ZETA_MAX"])
    ax[0].set_ylabel("Carga intracavidad ρ = 2g|a|²/κ")
    ax[0].legend(fontsize=8, frameon=False, markerscale=6)
    graficas.guardar_fig(fig, "biestabilidad_normalizada", dfig)

    Zfi, Pfi, Zfv, Pfv = fisio
    lam, k = fis["lambda0_nm"] * 1e-9, fis["kappa_2pi_GHz"] * 2 * math.pi * 1e9
    a_pm = lambda z: np.asarray(z) * k * lam ** 2 / (4 * math.pi * C) * 1e12   # λ_p − λ0 (pm)
    eta = fis["eta"]
    fig, ax = plt.subplots(figsize=(8, 4.3))
    for j, (p, f2) in enumerate(zip(cfg["P_IN_MW"], f2_fis)):
        f = math.sqrt(f2); col = cols[(j + 1) % len(cols)]
        Ti = np.abs(1 - 2 * eta * Pfi[:, j] / f) ** 2; Tv = np.abs(1 - 2 * eta * Pfv[:, j] / f) ** 2
        ax.plot(a_pm(Zfi), Ti, "-", color=col, lw=1.6, label=f"{p:g} mW (f² = {f2:.2f})")
        ax.plot(a_pm(Zfv), Tv, "--", color=col, lw=1.0)
    ax.set_xlabel("Longitud de onda del láser respecto de la resonancia fría, λ_p − λ₀ (pm)")
    ax.set_ylabel("Transmisión por el through")
    ax.set_title(f"Anillo de SiO₂, TE₀, W = 1.5 µm, R = 100 µm, Q_L = {fis['Q_L']:.3g} (crítico): "
                 f"P_th = {fis['P_th_mW']:.0f} mW\nlínea: barrido hacia el rojo; trazos: de vuelta (solo Kerr, sin efecto térmico)",
                 fontsize=9.5, loc="left")
    ax.set_xlim(a_pm(-2), a_pm(1.1 * max(f2_fis) + 2)); ax.set_ylim(-0.02, 1.05)
    ax.legend(fontsize=8, frameon=False, loc="lower left")
    graficas.guardar_fig(fig, "through_vs_lambda_anillo_sio2_R100", dfig)


if __name__ == "__main__":
    raise SystemExit(main())
