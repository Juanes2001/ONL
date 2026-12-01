"""
paso10_dispersion_anillo.py — dispersión del ANILLO a partir de las tablas FDE de la guía recta.

Para qué: la eficiencia de los fenómenos no lineales dentro del anillo (FWM, OPO) depende de cuán
equiespaciadas están sus resonancias. Este paso calcula las resonancias ω_μ del anillo y su
expansión ω_μ = ω0 + D1 μ + D2 μ²/2 + D3 μ³/6 + …, con D_int(μ) = ω_μ − ω0 − D1 μ.

Método (teoría: proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf §2):
  * Entrada: n_eff(λ) de paso02 de seccion_v1 (FDE de la guía RECTA, H = 400 nm, 8 anchos,
    1.0–2.2 µm, cladding SiO2 o agua, TE0/TM0). Se lee su HDF5; no se abre Lumerical.
  * β(ω) = n_eff(ω) ω/c con spline cúbico en ω. Condición de resonancia β(ω_μ) L = 2π (m0 + μ),
    L = 2πR, m0 el orden más cercano a 1550 nm; cada ω_μ se resuelve con brentq.
  * D_k = k!·c_k del ajuste polinómico de (ω_μ − ω0) en μ dentro de ±VENTANA_THZ.
  * Control cruzado: D2 = −(c/n_g) D1² β2 con β2 de comun/dispersion.betas_en (teoría §2).
Supuesto (declarado): se desprecia la curvatura del modo (la corrige un FDE curvo, pendiente; con
R ≥ 18 µm y núcleo de SiN el cambio de n_eff es pequeño pero puede mover D2 algunos %).

Derivados por Q_L: κ = ω0/Q_L, semi-ancho de banda de FWM μ_3dB = sqrt(κ/(2|D2|)) y su versión en
nm, Δλ_3dB = μ_3dB·FSR (no depende de R, teoría §6).

Validación: la guía de 0.8 µm en agua con R = 18.2372 µm debe dar un FSR cercano al del FDTD 3D del
anillo de la tesis (10.264 nm en 1553.66 nm, guía de 0.85 µm): tolerancia 1 %. Y D2 por
resonancias frente a D2 por β2 en TE0: tolerancia 2 % (los casos que no la cumplen se marcan
confiable = False; son TM0 de guías anchas con cruces de modos).
"""
from __future__ import annotations

import json
import math
import os

os.environ.setdefault("HDF5_USE_FILE_LOCKING", "FALSE")

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq

import _ruta  # noqa: F401
from comun import almacen, dispersion, entorno, graficas
from comun import plataforma as P

PASO = "paso10_dispersion_anillo"
C = P.SPEED_OF_LIGHT
RAIZ_SECCION = _ruta.RAIZ.parent / "seccion_v1" / "resultados" / "paso02_dispersion_h400"

CONFIG = {
    "CLADDINGS": ["sio2", "analito"],
    "POLS": ["te", "tm"],
    "R_UM": [18.2372, 50.0, 100.0, 200.0],
    "Q_L": [1.0e4, 1.0e5, 1.87e5],      # 1.87e5 = Q_int 3.74e5 (tesis, SiO2) en acoplo crítico
    "LAMBDA0_NM": P.LAMBDA0_NM,
    "VENTANA_THZ": 15.0,                # ventana del ajuste polinómico de ω_μ
    "GRADO": 5,
    "VALIDACION": {"W_UM": 0.8, "CLAD": "analito", "R_UM": 18.2372,
                   "FSR_REF_NM": 10.264, "LAMBDA_REF_NM": 1553.66, "TOL_FSR": 0.01, "TOL_D2": 0.02},
}
RAPIDO = {"R_UM": [100.0], "POLS": ["te"]}


def leer_tabla(clad):
    firma = json.loads((RAIZ_SECCION / "_actual.json").read_text())["actual"]
    return almacen.leer_resultados(RAIZ_SECCION / firma / f"seccion_H400nm_{clad}.h5")


class Guia:
    """β(ω) de una guía a partir de su tabla n_eff(λ)."""

    def __init__(self, lam_um, neff):
        ok = np.isfinite(neff) & (neff > 1.0)
        w = 2 * np.pi * C / (lam_um[ok] * 1e-6)
        o = np.argsort(w)
        self.w, self.n = w[o], neff[ok][o]
        self.sp = CubicSpline(self.w, self.n)
        self.lam_um_ok = lam_um[ok]

    def beta(self, w):
        return self.sp(w) * w / C

    def ng(self, w):
        return self.sp(w) + w * self.sp(w, 1)


def resonancias(g: Guia, R_m, lam0_m):
    L = 2 * np.pi * R_m
    m_de = lambda w: g.beta(w) * L / (2 * np.pi)
    w0g = 2 * np.pi * C / lam0_m
    m0 = int(round(float(m_de(w0g))))
    wmin, wmax = g.w[0] * 1.0005, g.w[-1] * 0.9995
    mmin, mmax = math.ceil(float(m_de(wmin))), math.floor(float(m_de(wmax)))
    ms = np.arange(mmin, mmax + 1)
    ws = np.array([brentq(lambda w, m=m: m_de(w) - m, wmin, wmax, xtol=1e-3) for m in ms])
    return ms - m0, ws


def expansion(mu, w, ventana_hz, grado):
    i0 = int(np.where(mu == 0)[0][0])
    w0 = w[i0]
    sel = np.abs(w - w0) <= 2 * np.pi * ventana_hz
    if sel.sum() < grado + 2:           # anillos pequeños: pocas resonancias en la ventana
        grado = max(3, sel.sum() - 2)
    c = np.polyfit(mu[sel], w[sel] - w0, grado)[::-1]
    D = {k: float(math.factorial(k) * c[k]) for k in range(1, len(c))}
    Dint = w - w0 - D[1] * mu
    return w0, D, Dint, int(sel.sum())


def calcular(cfg):
    lam0 = cfg["LAMBDA0_NM"] * 1e-9
    casos = {}
    for clad in cfg["CLADDINGS"]:
        d = leer_tabla(clad)
        lam_um, Ws = d["eje_lambda_um"], d["eje_W_um"]
        nl = len(lam_um)
        il0 = int(np.argmin(np.abs(lam_um - 1.55)))
        for pol in cfg["POLS"]:
            for iw, W in enumerate(Ws):
                sl = slice(iw * nl, (iw + 1) * nl)
                neff = d[f"neff_{pol}"][sl]
                g = Guia(lam_um, neff)
                if g.lam_um_ok.min() > 1.3 or g.lam_um_ok.max() < 1.8:
                    continue                     # sin guiado en la banda: no sirve
                b = dispersion.betas_en(lam_um * 1e-6, neff, lam0)
                gamma = float(d[f"gamma_{pol}"][iw * nl + il0])
                for R in cfg["R_UM"]:
                    mu, w = resonancias(g, R * 1e-6, lam0)
                    w0, D, Dint, npts = expansion(mu, w, cfg["VENTANA_THZ"] * 1e12, cfg["GRADO"])
                    ng0 = float(g.ng(w0))
                    D2b = -(C / ng0) * D[1] ** 2 * b["beta2"] if b else float("nan")
                    lam_res0 = 2 * np.pi * C / w0
                    fsr_nm = lam_res0 ** 2 * D[1] / (2 * np.pi * C) * 1e9
                    fila = {"clad": clad, "pol": pol, "W_um": float(W), "R_um": R,
                            "lambda0_nm": lam_res0 * 1e9, "FSR_GHz": D[1] / 2 / np.pi / 1e9, "FSR_nm": fsr_nm,
                            "ng": ng0, "gamma": gamma, "beta2_ps2_km": b["beta2"] * 1e27 if b else None,
                            "D2_2pi_MHz": D[2] / 2 / np.pi / 1e6, "D3_2pi_kHz": D.get(3, np.nan) / 2 / np.pi / 1e3,
                            "D4_2pi_Hz": D.get(4, np.nan) / 2 / np.pi,
                            "D2_por_beta2_2pi_MHz": D2b / 2 / np.pi / 1e6,
                            "dif_rel_D2": abs(D[2] - D2b) / abs(D2b), "n_puntos_ajuste": npts,
                            "confiable": bool(abs(D[2] - D2b) / abs(D2b) <= cfg["VALIDACION"]["TOL_D2"]),
                            "mu": mu.tolist(), "lambda_mu_nm": (2 * np.pi * C / w * 1e9).tolist(),
                            "Dint_2pi_GHz": (Dint / 2 / np.pi / 1e9).tolist(), "fwm": {}}
                    for Q in cfg["Q_L"]:
                        k = w0 / Q
                        mu3 = math.sqrt(k / (2 * abs(D[2])))
                        fila["fwm"][f"{Q:.3g}"] = {"kappa_2pi_GHz": k / 2 / np.pi / 1e9, "mu_3dB": mu3,
                                                   "dlambda_3dB_nm": mu3 * fsr_nm,
                                                   "finesse": D[1] / k}
                    casos[f"{clad}_{pol}_W{W*1e3:.0f}_R{R:g}"] = fila
    return casos


def validar(casos, cfg):
    v = cfg["VALIDACION"]
    f = casos[f"{v['CLAD']}_te_W{v['W_UM']*1e3:.0f}_R{v['R_UM']:g}"]
    # FSR en la resonancia más cercana a 1553.66 nm (FSR local por diferencia de vecinas)
    lam = np.array(f["lambda_mu_nm"])
    # FSR local (diferencia de vecinas) interpolado a la λ de referencia: la resonancia más cercana
    # puede caer a varios nm y el FSR escala como λ² (≈0.5 % por cada 4 nm).
    o = np.argsort(lam)
    ls = lam[o]
    fsr_v = np.diff(ls)
    l_med = 0.5 * (ls[1:] + ls[:-1])
    fsr_loc = float(np.interp(v["LAMBDA_REF_NM"], l_med, fsr_v))
    i = int(np.argmin(np.abs(lam - v["LAMBDA_REF_NM"])))
    err_fsr = (fsr_loc - v["FSR_REF_NM"]) / v["FSR_REF_NM"]
    # La tolerancia se aplica al modo de trabajo (TE0). El TM0 de guías anchas tiene saltos por
    # cruces con otros modos (ya señalado en seccion_v1/ESTADO.md §1-bis): se marca, no se valida.
    peor_D2 = max(c["dif_rel_D2"] for c in casos.values() if c["R_um"] >= 50 and c["pol"] == "te")
    dudosos = sorted(k for k, c in casos.items() if not c["confiable"])
    ok = abs(err_fsr) <= v["TOL_FSR"] and peor_D2 <= v["TOL_D2"]
    print(f"[{PASO}] validación: FSR(W0.8, agua, R18.24) = {fsr_loc:.3f} nm en {v['LAMBDA_REF_NM']:.2f} nm "
          f"(tesis 10.264 nm con W0.85, FDTD 3D): {err_fsr*100:+.2f} % | "
          f"peor |D2 resonancias − D2 β2| (TE0, R ≥ 50 µm) = {peor_D2*100:.2f} % → "
          f"{'VALIDACION OK' if ok else 'VALIDACION FALLA'}", flush=True)
    print(f"[{PASO}] casos no confiables (|ΔD2| > 2 %, no usar): {len(dudosos)}: {', '.join(dudosos)}", flush=True)
    return {"FSR_nm": fsr_loc, "lambda_nm": v["LAMBDA_REF_NM"], "err_rel_FSR": err_fsr,
            "peor_dif_D2_TE_R50": peor_D2, "casos_no_confiables": dudosos, "ok": ok}


def figuras(casos, cfg):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    colores = {("sio2", "te"): "#257de0", ("analito", "te"): "#f47230",
               ("sio2", "tm"): "#00b894", ("analito", "tm"): "#ee7fac"}
    etiqueta = {"sio2": "SiO₂", "analito": "agua"}
    Rref = 100.0 if 100.0 in cfg["R_UM"] else cfg["R_UM"][0]
    Qref = "1e+05"
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for (clad, pol), col in colores.items():
        filas = sorted([c for c in casos.values() if c["clad"] == clad and c["pol"] == pol and c["R_um"] == Rref],
                       key=lambda c: c["W_um"])
        if not filas:
            continue
        W = [c["W_um"] for c in filas]
        lab = f"{pol.upper()}₀, {etiqueta[clad]}"
        ax[0].plot(W, [c["D2_2pi_MHz"] for c in filas], "-", color=col, lw=2, label=lab)
        ax[1].plot(W, [c["fwm"][Qref]["dlambda_3dB_nm"] for c in filas], "-", color=col, lw=2, label=lab)
        for c in filas:   # marcador hueco = caso no confiable (cruce de modos, |ΔD2| > 2 %)
            mfc = col if c["confiable"] else "white"
            ax[0].plot(c["W_um"], c["D2_2pi_MHz"], "o", color=col, mfc=mfc, ms=6)
            ax[1].plot(c["W_um"], c["fwm"][Qref]["dlambda_3dB_nm"], "o", color=col, mfc=mfc, ms=6)
    ax[0].axhline(0, color="0.5", lw=0.8)
    ax[0].set_xlabel("Ancho de la guía W (µm)"); ax[0].set_ylabel("D₂/2π (MHz)")
    ax[0].set_title(f"Dispersión del anillo, R = {Rref:g} µm (D₂ < 0: normal)", fontsize=10, loc="left")
    ax[1].set_xlabel("Ancho de la guía W (µm)"); ax[1].set_ylabel("Semi-ancho de banda de FWM Δλ₃dB (nm)")
    ax[1].set_title("Ancho de banda de FWM, Q_L = 10⁵ (no depende de R)", fontsize=10, loc="left")
    ax[1].legend(fontsize=8, frameon=False, title="hueco: no confiable (cruce de modos)", title_fontsize=7)
    graficas.guardar_fig(fig, "D2_y_ancho_fwm_vs_W", dfig)

    fig, ax = plt.subplots(figsize=(6.5, 4))
    for W, col in ((1.0, "#257de0"), (1.5, "#f47230"), (2.2, "#00b894")):
        c = casos.get(f"sio2_te_W{W*1e3:.0f}_R{Rref:g}")
        if not c:
            continue
        ax.plot(c["lambda_mu_nm"], c["Dint_2pi_GHz"], "o", ms=3, color=col, label=f"W = {W} µm")
    k = casos[f"sio2_te_W1500_R{Rref:g}"]["fwm"][Qref]["kappa_2pi_GHz"]
    ax.axhspan(-k / 2, k / 2, color="0.85", label="±κ/2 (Q_L = 10⁵)")
    ax.set_xlim(1350, 1800); ax.set_ylim(-30, 5)
    ax.set_xlabel("Longitud de onda de la resonancia (nm)"); ax.set_ylabel("D_int/2π (GHz)")
    ax.set_title(f"Desvío de las resonancias respecto de un peine perfecto\nTE₀, SiO₂, R = {Rref:g} µm",
                 fontsize=10, loc="left")
    ax.legend(fontsize=8, frameon=False)
    graficas.guardar_fig(fig, "Dint_vs_lambda_sio2_te", dfig)


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.abrir_paso(PASO, cfg)
    casos = calcular(cfg)
    val = validar(casos, cfg) if "te" in cfg["POLS"] and 18.2372 in cfg["R_UM"] else None
    print(f"[{PASO}] {len(casos)} casos (clad × pol × W × R)")
    for k in sorted(casos):
        c = casos[k]
        if c["R_um"] == 100.0 and c["pol"] == "te":
            q = c["fwm"]["1e+05"]
            print(f"  {k:24s} FSR {c['FSR_GHz']:7.1f} GHz  n_g {c['ng']:.4f}  β2 {c['beta2_ps2_km']:7.1f} ps²/km  "
                  f"D2/2π {c['D2_2pi_MHz']:8.2f} MHz (β2: {c['D2_por_beta2_2pi_MHz']:8.2f})  "
                  f"D3/2π {c['D3_2pi_kHz']:8.1f} kHz  μ3dB(1e5) {q['mu_3dB']:5.2f} → ±{q['dlambda_3dB_nm']:5.2f} nm",
                  flush=True)
    figuras(casos, cfg)
    almacen.escribir_contrato(PASO, {"casos": casos, "validacion": val}, cfg)
    return 0 if (val is None or val["ok"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
