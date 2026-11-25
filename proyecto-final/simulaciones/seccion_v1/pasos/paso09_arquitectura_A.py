"""
paso09_arquitectura_A.py — arquitectura A del plan: el SC se genera en una guía con ÓXIDO y lo
filtra el anillo add-drop SENSOR de la tesis (cladding de agua = analito).

Modelo (analítico, régimen lineal en el anillo: el SC llega con ~mW medios, muy por debajo del
umbral paramétrico de ~10² W que se calculó para este anillo):
  * Generador: GNLSE (gnlse_v2) con la tabla FDE de paso02, TE0, W = 1.5 µm, cladding SiO₂,
    sin agua; pérdida base 1 dB/cm. Espectro de entrada S_in(λ) a z = 5 mm.
  * Anillo: transferencia add-drop con acoplos de potencia κ1², κ2², con κ de CAMPO de la tesis
    (0.21–0.23 y 0.16–0.18; ver la nota en CONFIG)
        T_drop = κ1² κ2² a / (1 − 2 t1 t2 a cos φ + (t1 t2 a)²),
        T_thr  = (t1² − 2 t1 t2 a cos φ + t2² a²) / (1 − 2 t1 t2 a cos φ + (t1 t2 a)²),
    φ = 2π n_eff(λ; n) L / λ, a = exp(−α L / 2), t = √(1 − κ²), L = 2πR.
  * n_eff(λ; n) = n_eff(λ; 1.33) [FDE paso02, TE0, W = 0.8 µm, analito] + (∂n_eff/∂n)(1550)·(n − 1.33)
    [sensado de paso02, 5 puntos]. Se desprecia la variación con λ de ∂n_eff/∂n (supuesto).
  * α(λ) = n_g(λ)·q_clad(λ)·α_agua(λ) + α_extra; α_extra = 7.8 dB/cm de curvas y acopladores
    (tesis: 7.0–8.7 dB/cm, FDTD 3D del anillo strip en agua, job 3247).
  * R = 18.35 µm: da el FSR de la tesis (10.264 nm con n_g = 2.0389 en 1553.66 nm).
Validación: FSR, FWHM y Q_L en ~1553 nm frente al FDTD 3D de la tesis (10.264 nm, 163 pm, 9536).

Lecturas que se calculan:
  1. S(λ): corrimiento de cada resonancia del drop a lo ancho del SC [nm/RIU].
  2. Lectura power-only en el flanco de una resonancia: d(10 log T_drop)/dn en el punto de máxima
     pendiente [dB/RIU], junto con la densidad espectral relativa del SC en esa λ (proxy de SNR).
  La lectura ratiométrica drop/through en la misma λ no depende del espectro de la fuente: es
  inmune por construcción a las fluctuaciones de energía del pulso (a diferencia de la arquitectura B).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.interpolate import CubicSpline

import _ruta  # noqa: F401
import paso07_sc_vs_analito as p07
from comun import almacen, dispersion, entorno, gnlse_v2, graficas, materiales
from comun import plataforma as P

PASO = "paso09_arquitectura_A"
C = P.SPEED_OF_LIGHT

CONFIG = {
    # Generador
    "W_GEN_UM": 1.5, "ENERGIAS_PJ": [300.0, 1000.0], "T_FWHM_FS": 100.0,
    "LAMBDA0_NM": P.LAMBDA0_NM, "Z_MM": [5.0], "ALFA_BASE_DBCM": 1.0,
    "ALFA_FUERA_TABLA_1_M": 1.0e4, "N_PUNTOS": 2 ** 14, "VENTANA_PS": 16.0, "N_PASOS": 3000,
    # Anillo sensor (tesis)
    # κ de la tesis (0.21–0.23 y 0.16–0.18) son coeficientes de CAMPO: solo así la finesse
    # FSR/FWHM ≈ 63 del FDTD 3D cuadra con la pérdida medida (con κ de potencia saldría ~13).
    "W_ANILLO_UM": 0.8, "R_UM": 18.35, "KAPPA1_2": 0.22 ** 2, "KAPPA2_2": 0.17 ** 2,
    "ALFA_EXTRA_DBCM": 7.8,
    "N_ANALITO": [1.33, 1.34, 1.35, 1.36, 1.37],
    "DN_PEQUENO": 1e-3,
    # Rejilla del anillo: FWHM ~160 pm → paso de 2 pm
    "LAMBDA_MIN_NM": 1150.0, "LAMBDA_MAX_NM": 1950.0, "PASO_PM": 2.0,
    "LAMBDAS_LECTURA_NM": [1250, 1350, 1450, 1550, 1650, 1750, 1850],
}
RAPIDO = {"ENERGIAS_PJ": [1000.0], "N_PUNTOS": 2 ** 13, "VENTANA_PS": 8.0, "N_PASOS": 1200,
          "PASO_PM": 5.0}


def tabla_fde(clad, W, pol="te"):
    """Tabla (λ, n_eff, q_clad, γ, n_g) de paso02 para (cladding, W) desde su HDF5."""
    d = almacen.leer_resultados(almacen.dir_cache("paso02_dispersion_h400") / f"seccion_H400nm_{clad}.h5")
    Ws = d["eje_W_um"]
    iw = int(np.argmin(np.abs(Ws - W)))
    lam_um = d["eje_lambda_um"]
    nl = len(lam_um)
    sl = slice(iw * nl, (iw + 1) * nl)
    neff = d[f"neff_{pol}"][sl]
    il0 = int(np.argmin(np.abs(lam_um - 1.55)))
    b = dispersion.betas_en(lam_um * 1e-6, neff, 1550e-9)
    return {"lambda_um": lam_um.tolist(), "neff": neff.tolist(), "q_clad": d[f"q_clad_{pol}"][sl].tolist(),
            "gamma_1550": float(d[f"gamma_{pol}"][iw * nl + il0]), "ng_1550": b["ng"],
            "W_um": float(Ws[iw])}


def dneff_dn(W, pol="te"):
    d = almacen.leer_resultados(almacen.dir_cache("paso02_dispersion_h400") / "seccion_H400nm_analito_sensado.h5")
    Ws, ns = d["eje_W_um"], d["eje_n_analito"]
    iw = int(np.argmin(np.abs(Ws - W)))
    y = d[f"neff_{pol}"][iw * len(ns):(iw + 1) * len(ns)]
    return float(np.polyfit(ns, y, 1)[0])


class Anillo:
    def __init__(self, tabla, cfg):
        lam = np.array(tabla["lambda_um"]) * 1e-6
        ne = np.array(tabla["neff"])
        ok = np.isfinite(ne)
        self.sp = CubicSpline(lam[ok], ne[ok])
        self.q = CubicSpline(lam[ok], np.array(tabla["q_clad"])[ok])
        self.L = 2 * math.pi * cfg["R_UM"] * 1e-6
        self.t1 = math.sqrt(1 - cfg["KAPPA1_2"])
        self.t2 = math.sqrt(1 - cfg["KAPPA2_2"])
        self.k12 = cfg["KAPPA1_2"] * cfg["KAPPA2_2"]
        self.a_extra = cfg["ALFA_EXTRA_DBCM"] * math.log(10) / 10 * 100
        self.dn = dneff_dn(tabla["W_um"])

    def transferencias(self, lam_m, n_an):
        neff = self.sp(lam_m) + self.dn * (n_an - 1.33)
        ng = self.sp(lam_m) - lam_m * self.sp(lam_m, 1)
        alfa = ng * self.q(lam_m) * materiales.alpha_agua_dbcm(lam_m * 1e6) * math.log(10) / 10 * 100 + self.a_extra
        a = np.exp(-alfa * self.L / 2)
        phi = 2 * math.pi * neff * self.L / lam_m
        den = 1 - 2 * self.t1 * self.t2 * a * np.cos(phi) + (self.t1 * self.t2 * a) ** 2
        Td = self.k12 * a / den
        Tt = (self.t1 ** 2 - 2 * self.t1 * self.t2 * a * np.cos(phi) + (self.t2 * a) ** 2) / den
        return Td, Tt, ng, alfa


def picos(lam, Td):
    """Índices de máximos locales del drop (resonancias)."""
    i = np.where((Td[1:-1] > Td[:-2]) & (Td[1:-1] >= Td[2:]))[0] + 1
    return i[Td[i] > 0.2 * Td.max()]


def lambda_pico_fino(lam, Td, i):
    """Vértice de la parábola por los 3 puntos alrededor del pico (sub-muestra)."""
    y0, y1, y2 = Td[i - 1], Td[i], Td[i + 1]
    d = (y0 - y2) / (2 * (y0 - 2 * y1 + y2))
    return lam[i] + d * (lam[1] - lam[0])


def validar(anillo, cfg):
    lam = np.arange(1538e-9, 1570e-9, 0.5e-12)
    Td, Tt, ng, alfa = anillo.transferencias(lam, 1.33)
    ip = picos(lam, Td)
    lp = np.array([lambda_pico_fino(lam, Td, i) for i in ip])
    k = int(np.argmin(np.abs(lp - 1553.66e-9)))
    fsr = float(np.mean(np.diff(lp))) if len(lp) > 1 else np.nan
    i = ip[k]
    mitad = Td[i] / 2
    izq = i
    while izq > 0 and Td[izq] > mitad:
        izq -= 1
    der = i
    while der < len(Td) - 1 and Td[der] > mitad:
        der += 1
    # cruces interpolados
    x_izq = lam[izq] + (mitad - Td[izq]) * (lam[izq + 1] - lam[izq]) / (Td[izq + 1] - Td[izq])
    x_der = lam[der - 1] + (mitad - Td[der - 1]) * (lam[der] - lam[der - 1]) / (Td[der] - Td[der - 1])
    fwhm = float(x_der - x_izq)
    j = int(np.argmin(np.abs(lam - lp[k])))
    return {"lambda_res_nm": float(lp[k] * 1e9), "FSR_nm": fsr * 1e9, "FWHM_pm": fwhm * 1e12,
            "Q_L": float(lp[k] / fwhm), "n_g": float(ng[j]),
            "alfa_total_dB_cm": float(alfa[j] / (math.log(10) / 10 * 100)),
            "T_drop_pico": float(Td[i]),
            "tesis": {"FSR_nm": 10.264, "FWHM_pm": 163.0, "Q_L": 9536, "n_g": 2.0389}}


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.preparar_paso(PASO, cfg)
    t_anillo = tabla_fde("analito", cfg["W_ANILLO_UM"])
    anillo = Anillo(t_anillo, cfg)
    val = validar(anillo, cfg)
    print(f"[{PASO}] VALIDACION anillo (n=1.33, ~1553 nm): FSR {val['FSR_nm']:.3f} nm (tesis 10.264) | "
          f"FWHM {val['FWHM_pm']:.0f} pm (163) | Q_L {val['Q_L']:.0f} (9536) | n_g {val['n_g']:.4f} (2.0389) | "
          f"alfa {val['alfa_total_dB_cm']:.1f} dB/cm | dneff/dn {anillo.dn:.4f}", flush=True)

    # Espectro del SC generado en óxido
    t_gen = tabla_fde("sio2", cfg["W_GEN_UM"])
    lam = np.arange(cfg["LAMBDA_MIN_NM"], cfg["LAMBDA_MAX_NM"], cfg["PASO_PM"] * 1e-3) * 1e-9
    sc = {}
    for E in cfg["ENERGIAS_PJ"]:
        r, P0, _ = p07.caso(t_gen, cfg, E, con_agua=False)
        lam_sc, SdB = gnlse_v2.espectro_lambda(r["At_zw"][-1], r["omega"], cfg["LAMBDA0_NM"] * 1e-9)
        Sl = 10 ** (SdB / 10) / lam_sc ** 2
        Sl /= Sl.max()
        sc[E] = np.interp(lam * 1e9, lam_sc, Sl, left=0, right=0)
        lo, hi = gnlse_v2.ancho(lam_sc, SdB, -20)
        print(f"[{PASO}] SC generador (SiO2, W={cfg['W_GEN_UM']} um, {E:g} pJ, 5 mm): −20 dB {lo:.0f}–{hi:.0f} nm",
              flush=True)

    # 1) S(λ): corrimiento de resonancias con Δn pequeño
    Td0, Tt0, _, _ = anillo.transferencias(lam, 1.33)
    Td1, _, _, _ = anillo.transferencias(lam, 1.33 + cfg["DN_PEQUENO"])
    ip0, ip1 = picos(lam, Td0), picos(lam, Td1)
    l0 = np.array([lambda_pico_fino(lam, Td0, i) for i in ip0])
    l1 = np.array([lambda_pico_fino(lam, Td1, i) for i in ip1])
    S = []
    for x in l0:
        j = int(np.argmin(np.abs(l1 - x)))
        if abs(l1[j] - x) < 2e-9:
            S.append((x * 1e9, (l1[j] - x) * 1e9 / cfg["DN_PEQUENO"]))
    S = np.array(S)

    # 2) lectura en el flanco: máxima pendiente de 10log T_drop frente a n, cerca de cada λ de lectura
    lect = []
    for lt in cfg["LAMBDAS_LECTURA_NM"]:
        m = np.abs(lam * 1e9 - lt) < 6
        if not m.any():
            continue
        dTd = 10 * np.log10(Td1[m] + 1e-30) - 10 * np.log10(Td0[m] + 1e-30)
        k = int(np.argmax(np.abs(dTd)))
        lect.append({"lambda_nm": float(lam[m][k] * 1e9),
                     "dB_por_RIU": float(dTd[k] / cfg["DN_PEQUENO"]),
                     "S_nm_RIU": float(np.interp(lt, S[:, 0], S[:, 1])) if len(S) else np.nan,
                     **{f"densidad_SC_dB_E{E:g}": float(10 * np.log10(sc[E][m][k] + 1e-30)) for E in sc}})
    for f in lect:
        print(f"[{PASO}] lectura {f['lambda_nm']:7.1f} nm: S = {f['S_nm_RIU']:6.1f} nm/RIU, flanco "
              f"{f['dB_por_RIU']:8.1f} dB/RIU, SC {', '.join(f'{v:.0f} dB' for k, v in f.items() if k.startswith('densidad'))}",
              flush=True)

    figuras(lam, sc, anillo, cfg, S)
    almacen.escribir_contrato(PASO, {"validacion_anillo": val, "dneff_dn": anillo.dn,
                                     "S_lambda": S.tolist(), "lecturas_flanco": lect}, cfg)
    return 0


def figuras(lam, sc, anillo, cfg, S):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    E = max(sc)
    fig, axs = plt.subplots(2, 2, figsize=(11, 7))
    axs[0, 0].plot(lam * 1e9, 10 * np.log10(sc[E] + 1e-30), color=graficas.AZUL, lw=1)
    axs[0, 0].set(xlabel="Longitud de onda (nm)", ylabel="Densidad espectral (dB, norm.)", ylim=(-50, 3),
                  title=f"SC generado en SiO₂ (W = {cfg['W_GEN_UM']} µm, {E:g} pJ, 5 mm)")
    cmap = plt.get_cmap("viridis")
    for j, na in enumerate(cfg["N_ANALITO"]):
        Td, _, _, _ = anillo.transferencias(lam, na)
        out = 10 * np.log10(sc[E] * Td + 1e-30)
        axs[0, 1].plot(lam * 1e9, out, color=cmap(j / (len(cfg["N_ANALITO"]) - 1)), lw=0.6, label=f"n = {na:.2f}")
        m = np.abs(lam * 1e9 - 1553) < 4
        axs[1, 0].plot(lam[m] * 1e9, Td[m], color=cmap(j / (len(cfg["N_ANALITO"]) - 1)), lw=1, label=f"n = {na:.2f}")
    axs[0, 1].set(xlabel="Longitud de onda (nm)", ylabel="Salida drop (dB, norm.)", ylim=(-60, 3),
                  title="SC filtrado por el anillo sensor (puerto drop)")
    axs[0, 1].legend(fontsize=7)
    axs[1, 0].set(xlabel="Longitud de onda (nm)", ylabel="T_drop", title="Zoom: resonancia cerca de 1553 nm")
    if len(S):
        axs[1, 1].plot(S[:, 0], S[:, 1], "o", ms=2, color=graficas.BERMELLON)
    axs[1, 1].set(xlabel="Longitud de onda de la resonancia (nm)", ylabel="S (nm/RIU)",
                  title="Sensibilidad de cada resonancia a lo ancho del SC")
    fig.tight_layout()
    graficas.guardar_fig(fig, "arquitectura_A", dfig)


if __name__ == "__main__":
    raise SystemExit(main())
