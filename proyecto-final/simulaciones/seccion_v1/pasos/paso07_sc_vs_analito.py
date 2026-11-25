"""
paso07_sc_vs_analito.py — arquitectura B: supercontinuo con el ANALITO como cladding de la guía.

Pregunta (plan de acción 2026-11-19): ¿cuánto cambia el espectro de salida de un SC generado en
la guía de Si₃N₄ de 400 nm cuando el índice del analito (cladding superior) pasa de 1.33 a 1.37?

Física que entra por n_analito (todo del FDE de paso02b, sin ajustes):
  * β(ω; n): dispersión COMPLETA desde la tabla n_eff(λ) (gnlse_v2.operador_desde_neff);
  * γ(n) en 1550 nm (A_eff y n₂ ponderado por región, del FDE);
  * pérdida α(ω; n) = α_base + Γ_abs(λ; n)·α_agua(λ), con Γ_abs = n_g·q_clad
    (factor de confinamiento de absorción, igual que perdidas_v1 de la tesis) y α_agua de
    Segelstein (comun/materiales.py). Fuera de 1.0–2.2 µm (rango de la tabla FDE) se pone una
    pérdida grande: el operador fuera de la tabla es una extrapolación y no debe usarse.

Modelo: GNLSE (gnlse_v2, RK4IP validada contra Rebolledo-Salgado 2022 y Dudley 2006),
choque τ_sh = 1/ω0, f_R = 0 (SiN; fichas del grupo 01). Bomba sech² de 100 fs a 1550 nm.

Métricas por caso (W, n, E) y longitud z: bordes del espectro a −20 dB, centroide, ancho RMS,
potencia en bandas fijas (lectura "power-only", compatible con la cascada de la tesis) y
transmisión total. Sensibilidades: pendiente lineal frente a n → nm/RIU y dB/RIU.
"""
from __future__ import annotations

import math

import numpy as np

import _ruta  # noqa: F401
from comun import almacen, entorno, gnlse_v2, graficas, materiales
from comun import plataforma as P

PASO = "paso07_sc_vs_analito"
C = P.SPEED_OF_LIGHT

CONFIG = {
    "W_UM": [1.0, 1.5, 2.2],
    "POL": "te",
    "ENERGIAS_PJ": [100.0, 300.0, 1000.0],
    "T_FWHM_FS": 100.0,
    "LAMBDA0_NM": P.LAMBDA0_NM,
    # El OWB ocurre en ~2 mm (guía y Ren 2024); con agua la pérdida es ~5–10 dB/cm, así que
    # se miran 2, 5 y 10 mm.
    "Z_MM": [2.0, 5.0, 10.0],
    # Pérdida de la guía recta sin agua (rugosidad); la del agua se suma con Γ_abs·α_agua.
    "ALFA_BASE_DBCM": 1.0,
    "ALFA_FUERA_TABLA_1_M": 1.0e4,
    "N_PUNTOS": 2 ** 13, "VENTANA_PS": 8.0, "N_PASOS": 3000,
    # Bandas de lectura "power-only" (nm): flancos azul y rojo del SC y la bomba.
    "BANDAS_NM": [[1250, 1350], [1400, 1450], [1650, 1700], [1800, 1900]],
    # Control (ficha de protocolos, A7: cambiar UNA sola cosa): con y sin la absorción del agua,
    # para separar la sensibilidad que viene de β(ω; n) y γ(n) de la que viene de Γ_abs(n)·α_agua.
    "ABSORCION_AGUA": [True, False],
}
RAPIDO = {"W_UM": [1.5], "ENERGIAS_PJ": [300.0], "N_PASOS": 1200, "N_PUNTOS": 2 ** 12}


def caso(tabla, cfg, E_pJ, con_agua=True):
    lam0 = cfg["LAMBDA0_NM"] * 1e-9
    n = cfg["N_PUNTOS"]
    T = (np.arange(n) - n // 2) * (cfg["VENTANA_PS"] * 1e-12 / n)
    omega = 2 * np.pi * np.fft.fftfreq(n, T[1] - T[0])
    lam_tab = np.array(tabla["lambda_um"]) * 1e-6
    neff = np.array(tabla["neff"])
    ok = np.isfinite(neff)
    D, betas = gnlse_v2.operador_desde_neff(omega, lam0, lam_tab[ok], neff[ok])
    # Pérdida α(ω) [1/m, potencia]
    w0 = 2 * np.pi * C / lam0
    w_abs = w0 + omega
    lam_w = np.where(w_abs > 0, 2 * np.pi * C / np.where(w_abs > 0, w_abs, 1), np.inf)
    dentro = (lam_w >= lam_tab[ok].min()) & (lam_w <= lam_tab[ok].max())
    q = np.interp(lam_w * 1e6, np.array(tabla["lambda_um"])[ok], np.array(tabla["q_clad"])[ok])
    ng = tabla.get("ng_1550", 2.05)
    a_agua = np.zeros_like(omega)
    a_agua[dentro] = materiales.alpha_agua_dbcm(lam_w[dentro] * 1e6) * math.log(10) / 10 * 100
    alpha = np.full_like(omega, cfg["ALFA_BASE_DBCM"] * math.log(10) / 10 * 100, dtype=float)
    if con_agua:
        alpha += ng * q * a_agua
    alpha[~dentro] = cfg["ALFA_FUERA_TABLA_1_M"]
    t_fwhm = cfg["T_FWHM_FS"] * 1e-15
    T0 = t_fwhm / 1.7627
    P0 = E_pJ * 1e-12 / (2 * T0)
    A0 = gnlse_v2.pulso(T, t_fwhm, P0)
    L = max(cfg["Z_MM"]) * 1e-3
    r = gnlse_v2.gnlse(A0, T, lam0, L, D, alpha, tabla["gamma_1550"], f_R=0.0,
                       n_pasos=cfg["N_PASOS"], n_guardar=int(max(cfg["Z_MM"]) * 10))
    return r, P0, betas


def metricas(r, cfg, E_in):
    lam0 = cfg["LAMBDA0_NM"] * 1e-9
    out = {}
    for zmm in cfg["Z_MM"]:
        k = int(np.argmin(np.abs(r["z_m"] - zmm * 1e-3)))
        At = r["At_zw"][k]
        lam, SdB = gnlse_v2.espectro_lambda(At, r["omega"], lam0)
        S = 10 ** (SdB / 10)
        lo, hi = gnlse_v2.ancho(lam, SdB, -20.0)
        # densidad por nm para centroide/RMS (S está por unidad de frecuencia: jacobiano c/λ²)
        Sl = S / lam ** 2
        msk = SdB > -40
        cen = float(np.sum(lam[msk] * Sl[msk]) / np.sum(Sl[msk]))
        rms = float(np.sqrt(np.sum((lam[msk] - cen) ** 2 * Sl[msk]) / np.sum(Sl[msk])))
        energia = float(np.sum(np.abs(At) ** 2))
        bandas = {}
        for b in cfg["BANDAS_NM"]:
            m = (lam >= b[0]) & (lam <= b[1])
            bandas[f"{b[0]}-{b[1]}"] = float(10 * np.log10(np.sum(Sl[m]) / np.sum(Sl) + 1e-30))
        out[f"z{zmm:g}mm"] = {"borde_azul_nm": lo, "borde_rojo_nm": hi, "centroide_nm": cen,
                              "rms_nm": rms, "transmision": energia / E_in,
                              "bandas_dB_rel": bandas,
                              "lambda_nm": lam[::8].tolist(), "S_dB": SdB[::8].tolist()}
    return out


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.preparar_paso(PASO, cfg)
    c02b = almacen.leer_contrato("paso02b_dispersion_vs_analito")
    tablas = c02b["tablas"]
    ns = sorted({f["n_analito"] for f in tablas.values()})
    res = {}
    for agua in cfg["ABSORCION_AGUA"]:
     suf = "" if agua else "_sinagua"
     for W in cfg["W_UM"]:
        for E in cfg["ENERGIAS_PJ"]:
            for na in ns:
                clave = f"{cfg['POL']}_W{W*1e3:.0f}_n{na:.3f}"
                t = tablas[clave]
                r, P0, betas = caso(t, cfg, E, con_agua=agua)
                E_in = float(np.sum(np.abs(np.fft.ifft(gnlse_v2.pulso(
                    (np.arange(cfg["N_PUNTOS"]) - cfg["N_PUNTOS"] // 2) * (cfg["VENTANA_PS"] * 1e-12 / cfg["N_PUNTOS"]),
                    cfg["T_FWHM_FS"] * 1e-15, P0))) ** 2))
                m = metricas(r, cfg, E_in)
                res[f"{clave}_E{E:g}{suf}"] = {"W_um": W, "absorcion_agua": agua, "n_analito": na, "E_pJ": E, "P0_W": P0,
                                         "beta2_ps2_km": betas["beta2"] * 1e27,
                                         "gamma": t["gamma_1550"], **m}
                z = m[f"z{cfg['Z_MM'][1]:g}mm"]
                print(f"[{PASO}] {'agua ' if agua else 'SIN  '} W={W:.1f} E={E:5.0f} pJ n={na:.3f}: −20 dB {z['borde_azul_nm']:.1f}–"
                      f"{z['borde_rojo_nm']:.1f} nm, T={z['transmision']:.2f} (z={cfg['Z_MM'][1]:g} mm)",
                      flush=True)
    # Sensibilidades (pendiente lineal frente a n)
    sens = {}
    for agua in cfg["ABSORCION_AGUA"]:
     suf = "" if agua else "_sinagua"
     for W in cfg["W_UM"]:
        for E in cfg["ENERGIAS_PJ"]:
            filas = [res[f"{cfg['POL']}_W{W*1e3:.0f}_n{na:.3f}_E{E:g}{suf}"] for na in ns]
            for zmm in cfg["Z_MM"]:
                kz = f"z{zmm:g}mm"
                d = {}
                for met in ("borde_azul_nm", "borde_rojo_nm", "centroide_nm", "rms_nm"):
                    y = np.array([f[kz][met] for f in filas])
                    d[f"d_{met}_dn"] = float(np.polyfit(ns, y, 1)[0])
                y = np.array([10 * np.log10(f[kz]["transmision"]) for f in filas])
                d["d_transmision_dB_dn"] = float(np.polyfit(ns, y, 1)[0])
                for b in filas[0][kz]["bandas_dB_rel"]:
                    y = np.array([f[kz]["bandas_dB_rel"][b] for f in filas])
                    d[f"d_banda_{b}_dB_dn"] = float(np.polyfit(ns, y, 1)[0])
                sens[f"W{W*1e3:.0f}_E{E:g}_{kz}{suf}"] = d
    for k, d in sens.items():
        print(f"  {k:30s} borde azul {d['d_borde_azul_nm_dn']:8.1f} nm/RIU | rojo {d['d_borde_rojo_nm_dn']:8.1f} nm/RIU "
              f"| T {d['d_transmision_dB_dn']:7.2f} dB/RIU", flush=True)
    figuras(res, ns, cfg)
    almacen.escribir_contrato(PASO, {"casos": res, "sensibilidades": sens, "n_analito": ns}, cfg)
    return 0


def figuras(res, ns, cfg):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    cmap = plt.get_cmap("viridis")
    zmm = cfg["Z_MM"][1]
    for W in cfg["W_UM"]:
        fig, axs = plt.subplots(1, len(cfg["ENERGIAS_PJ"]), figsize=(4.4 * len(cfg["ENERGIAS_PJ"]), 3.6),
                                sharey=True, squeeze=False)
        for ax, E in zip(axs[0], cfg["ENERGIAS_PJ"]):
            for j, na in enumerate(ns):
                f = res[f"{cfg['POL']}_W{W*1e3:.0f}_n{na:.3f}_E{E:g}"][f"z{zmm:g}mm"]
                ax.plot(f["lambda_nm"], f["S_dB"], color=cmap(j / max(1, len(ns) - 1)), lw=1,
                        label=f"n = {na:.2f}")
            ax.set(xlim=(1000, 2200), ylim=(-50, 3), xlabel="Longitud de onda (nm)",
                   title=f"TE0 W = {W:.1f} µm · {E:g} pJ · z = {zmm:g} mm")
        axs[0][0].set_ylabel("Densidad espectral (dB, norm.)")
        axs[0][-1].legend(fontsize=7, title="n analito")
        graficas.guardar_fig(fig, f"sc_vs_n_W{W*1e3:.0f}", dfig)


if __name__ == "__main__":
    raise SystemExit(main())
