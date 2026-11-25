"""
primeros_numeros.py — primeros cálculos del proyecto final (SiN no lineal), ANTES del FDE.

Qué calcula, en este orden:
  1. γ = 2π n₂ / (λ A_eff) con el n₂ de la literatura y un A_eff supuesto.
  2. Escalas del pulso (L_D, L_NL, N, longitud de rompimiento de onda) para β₂ normal
     de +200, +500 y +800 ps²/km (la banda que el estado del arte estima para 400 nm) y
     energías de 30, 100 y 300 pJ con un sech² de 100 fs a 1550 nm.
  3. Umbral paramétrico del anillo (LLE) en función de Q_L, all-pass y add-drop.
  4. Una GNLSE ilustrativa (RK4IP de seccion_v1/comun/no_lineal.py) en dispersión
     normal: SPM + rompimiento de onda en 2 cm de guía.

⚠ TODOS los parámetros de guía (β₂, A_eff, pérdidas) son SUPUESTOS de orden de
magnitud tomados de los informes de estado del arte. Los reemplaza el paso02 (FDE).
No son resultados de la guía de 400 nm.

Correr (Python de Windows o de Linux con numpy/matplotlib):
    cd proyecto-final/guia-estado-del-arte/codigo && python primeros_numeros.py
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "simulaciones" / "seccion_v1"))
from comun import no_lineal as NL          # noqa: E402  (gnlse, escalas, umbral)
from comun import graficas as G            # noqa: E402

FIG = AQUI.parent / "figuras"
C = 299_792_458.0

# ─── Parámetros de partida (fuente entre paréntesis) ────────────────────────
LAM0 = 1550e-9            # bombeo en banda C
N2_SIN = 2.4e-19          # m²/W (Ikeda 2008; Gao 2022 da 2.2e-19)
AEFF_UM2 = 1.0            # supuesto; sale del FDE
NG = 2.1                  # supuesto (la tesis mide 2.04 en el strip con agua)
R_UM = 100.0              # radio del anillo de referencia del informe
T_FWHM = 100e-15          # pulso sech² de 100 fs (Mbonde 2023, Porcel 2017)
BETA2_LISTA = [200e-27, 500e-27, 800e-27]     # s²/m (= ps²/km × 1e-27)
ENERGIAS = [30e-12, 100e-12, 300e-12]          # J
ALFA_DBCM = 0.5           # guía con óxido (informe de propiedades)


def gamma_de(n2, aeff_um2, lam):
    return 2 * math.pi * n2 / (lam * aeff_um2 * 1e-12)


def L_wb(LD, N):
    """Rompimiento de onda (normal), pulso gaussiano: z_WB = L_D/sqrt(4e^{-3/2}N² − 1).
    Finot et al., JOSA B 25, 1938 (2008); verificar la constante en Agrawal §4.2."""
    arg = 4 * math.exp(-1.5) * N ** 2 - 1
    return LD / math.sqrt(arg) if arg > 0 else float("inf")


def tabla_escalas(gamma):
    print("\n2) Escalas del pulso (sech², 100 fs, γ = %.2f W⁻¹m⁻¹)" % gamma)
    print(" β2[ps²/km]  E[pJ]   P0[W]   L_D[mm]  L_NL[mm]    N   L_WB[mm]")
    filas = []
    for b2 in BETA2_LISTA:
        for E in ENERGIAS:
            s = NL.escalas_pulso(b2, gamma, T_FWHM, E, ALFA_DBCM)
            lwb = L_wb(s["L_D_mm"], s["N"])
            filas.append((b2 * 1e27, E * 1e12, s["P0_W"], s["L_D_mm"], s["L_NL_mm"], s["N"], lwb))
            print(f" {b2*1e27:9.0f} {E*1e12:6.0f} {s['P0_W']:7.0f} {s['L_D_mm']:8.2f}"
                  f" {s['L_NL_mm']:8.3f} {s['N']:5.2f} {lwb:8.2f}")
    return filas


def tabla_umbral(gamma):
    print("\n3) Umbral paramétrico del anillo (R = 100 µm, A_eff = 1 µm², n_g = 2.1)")
    print("   Q_L      all-pass crítico [W]   add-drop simétrico η=1/3 [W]")
    QL = np.logspace(3.3, 6.5, 70)
    ap, ad = [], []
    for q in QL:
        # all-pass crítico: Q_int = Q_c = 2 Q_L → η = 1/2
        ap.append(NL.umbral_opo_W(NG, AEFF_UM2, gamma, LAM0, R_UM, 2 * q, 2 * q)["P_th_W"])
        # add-drop con κ0 = κ_ex1 = κ_ex2 → Q_int = Q_c1 = Q_c2 = 3 Q_L, η = 1/3
        ad.append(NL.umbral_opo_W(NG, AEFF_UM2, gamma, LAM0, R_UM, 3 * q, 3 * q, 3 * q)["P_th_W"])
    for q in (1e4, 1e5, 1e6):
        a = NL.umbral_opo_W(NG, AEFF_UM2, gamma, LAM0, R_UM, 2 * q, 2 * q)["P_th_W"]
        d = NL.umbral_opo_W(NG, AEFF_UM2, gamma, LAM0, R_UM, 3 * q, 3 * q, 3 * q)["P_th_W"]
        print(f"   {q:8.0e}   {a:12.3g}             {d:12.3g}")
    G.aplicar_estilo()
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    ax.loglog(QL, ap, color=G.AZUL, label="all-pass, acoplo crítico")
    ax.loglog(QL, ad, color=G.BERMELLON, label=r"add-drop simétrico ($\eta=1/3$)")
    ax.axvspan(2.6e3, 1.9e4, color=G.CIELO, alpha=0.25, label="anillos de SiN en agua (1550 nm)")
    ax.axhline(1.0, color="k", ls=":", lw=0.8)
    ax.text(1.15e4, 1.25, "1 W (EDFA de laboratorio)", fontsize=8)
    ax.set_xlabel(r"Factor de calidad cargado $Q_L$")
    ax.set_ylabel(r"Umbral paramétrico $P_{\rm th}$ [W]")
    ax.legend(fontsize=7.5, loc="lower left")
    G.guardar_fig(fig, "umbral_vs_Q", FIG)


def gnlse_ilustrativa(gamma):
    print("\n4) GNLSE ilustrativa: β2 = +500 ps²/km, β3 = 0, γ = %.2f, L = 2 cm, 0.5 dB/cm" % gamma)
    import matplotlib.pyplot as plt
    G.aplicar_estilo()
    n, ventana, L = 2 ** 13, 12e-12, 0.02
    f0 = C / LAM0
    betas = {2: 500e-27}
    alfa_p = NL.dbcm_a_alpha_p(ALFA_DBCM)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.6))
    colores = [G.CIELO, G.AZUL, G.BERMELLON]
    salida_300 = None
    for E, col in zip(ENERGIAS, colores):
        T, A0 = NL.pulso_sech(n, ventana, T_FWHM, E)
        r = NL.gnlse(A0, T[1] - T[0], betas, gamma, LAM0, L, alfa_p, n_pasos=3000, n_guardar=120)
        f = np.fft.fftshift(r["omega"]) / (2 * np.pi)
        S = np.abs(np.fft.fftshift(r["At_zw"][-1])) ** 2
        lam_nm = C / (f0 + f) * 1e9
        SdB = 10 * np.log10(S / S.max() + 1e-30)
        lo, hi = NL.ancho_espectral(lam_nm, SdB, -30)
        print(f"   E = {E*1e12:5.0f} pJ: ancho a −30 dB = {lo:7.1f} – {hi:7.1f} nm"
              f"  ({hi-lo:6.1f} nm)")
        a1.plot(lam_nm, SdB, color=col, lw=1.1, label=f"{E*1e12:.0f} pJ")
        if E == ENERGIAS[-1]:
            salida_300 = (r, f, lam_nm)
    a1.set_xlim(1300, 1850)
    a1.set_ylim(-60, 3)
    a1.set_xlabel("Longitud de onda [nm]")
    a1.set_ylabel("Densidad espectral [dB, norm.]")
    a1.set_title("Espectro a la salida (2 cm)")
    a1.legend(title="Energía del pulso")
    r, f, lam_nm = salida_300
    Sz = np.abs(np.fft.fftshift(r["At_zw"], axes=1)) ** 2
    Sz = 10 * np.log10(Sz / Sz.max() + 1e-30)
    orden = np.argsort(lam_nm)
    m = a2.pcolormesh(lam_nm[orden], r["z_m"] * 1e3, Sz[:, orden], vmin=-40, vmax=0,
                      cmap="magma", shading="auto")
    a2.set_xlim(1300, 1850)
    a2.set_xlabel("Longitud de onda [nm]")
    a2.set_ylabel("Propagación z [mm]")
    a2.set_title("Evolución espectral, 300 pJ")
    fig.colorbar(m, ax=a2, label="dB")
    fig.tight_layout()
    G.guardar_fig(fig, "gnlse_ilustrativa_normal", FIG)


def main():
    g = gamma_de(N2_SIN, AEFF_UM2, LAM0)
    print(f"1) γ = 2π n₂/(λ A_eff) = {g:.3f} W⁻¹m⁻¹  (n₂ = {N2_SIN:.1e} m²/W, A_eff = {AEFF_UM2} µm²)")
    print(f"   τ_sh = 1/ω0 = {LAM0/(2*math.pi*C)*1e15:.3f} fs")
    tabla_escalas(g)
    tabla_umbral(g)
    gnlse_ilustrativa(g)


if __name__ == "__main__":
    main()
