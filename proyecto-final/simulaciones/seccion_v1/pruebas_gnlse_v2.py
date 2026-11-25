"""
pruebas_gnlse_v2.py — valida comun/gnlse_v2.py contra dos casos publicados.

Caso 1. Dudley, Genty y Coen, RMP 78, 1135 (2006), Fig. 3 (régimen anómalo, con Raman).
  PCF de sílice; sech de 50 fs FWHM y 10 kW a 835 nm; L = 15 cm; γ = 0.11 W⁻¹m⁻¹;
  β₂…β₁₀ de la Tabla I; f_R = 0.18; τ_shock = 0.56 fs.
  Referencia: el espectro de salida va de ≈ 550 a 1100 nm a −20 dB
  (ficha 2006-dudley-revision-gnlse-coherencia.md).

Caso 2. Rebolledo-Salgado et al., Opt. Express 30, 8641 (2022) (régimen normal, ANDi, en Si₃N₄).
  2700 × 690 nm; β₂ = 44 ps²/km medido; γ = 0.7 W⁻¹m⁻¹; 2.09 dB/m; L = 20 cm; ≈ 50 fs a 1560 nm.
  Referencia: OWB desde ≈ 24 pJ; a 328 pJ, 1010–2020 nm con variaciones dentro de 20 dB.
  El artículo no tabula β(ω): se prueba con β₂ solo y con el perfil parabólico de su Fig. 1b
  (mínimo de β₂ ≈ 30 ps²/km hacia 1450 nm, 44 ps²/km en 1560 nm y ≈ 200–240 ps²/km en 2000 nm):
  β₂(Δω) = 30 + b(Δω − Δω_m)² → β₂ = 44 ps²/km, β₃ = −0.305 ps³/km, β₄ = +3.33e-3 ps⁴/km.
  (Un β₃ solo, sin β₄, cruza dispersión cero hacia 1470 nm y produce una fisión espuria.)

Criterio: el caso 1 debe reproducir los bordes a −20 dB con un error < 10 %. El caso 2 es
semicuantitativo, porque falta el perfil exacto de β(ω).
Convergencia: cada caso se repite con el doble de pasos y se compara el espectro.

Correr con el Python de Windows (numpy/scipy/matplotlib):
  cd proyecto-final/simulaciones/seccion_v1 && <PY> -X utf8 pruebas_gnlse_v2.py
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import numpy as np

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from comun import gnlse_v2 as G2          # noqa: E402
from comun import graficas as GR          # noqa: E402

FIG = AQUI / "figuras" / "validacion_gnlse_v2"
C = 299_792_458.0
PSK_KM = lambda v, k: v * (1e-12) ** k * 1e-3     # ps^k/km → s^k/m


def correr(caso, n_pasos):
    T = (np.arange(caso["n"]) - caso["n"] // 2) * (caso["ventana"] / caso["n"])
    omega = 2 * np.pi * np.fft.fftfreq(caso["n"], T[1] - T[0])
    D = G2.operador_desde_betas(omega, caso["betas"])
    A0 = G2.pulso(T, caso["t_fwhm"], caso["P0"], caso.get("forma", "sech"))
    r = G2.gnlse(A0, T, caso["lam0"], caso["L"], D, caso["alpha"], caso["gamma"],
                 tau_sh=caso.get("tau_sh"), f_R=caso.get("f_R", 0.0),
                 n_pasos=n_pasos, n_guardar=60)
    lam, S = G2.espectro_lambda(r["At_zw"][-1], r["omega"], caso["lam0"])
    return r, lam, S


def caso_dudley():
    betas_ps = {2: -11.830, 3: 8.1038e-2, 4: -9.5205e-5, 5: 2.0737e-7, 6: -5.3943e-10,
                7: 1.3486e-12, 8: -2.5495e-15, 9: 3.0524e-18, 10: -1.7140e-21}
    return {"nombre": "Dudley 2006 Fig. 3", "lam0": 835e-9, "t_fwhm": 50e-15, "P0": 10e3,
            "L": 0.15, "gamma": 0.11, "alpha": 0.0, "f_R": 0.18, "tau_sh": 0.56e-15,
            "betas": {k: PSK_KM(v, k) for k, v in betas_ps.items()},
            "n": 2 ** 13, "ventana": 12.5e-12, "pasos": 10000, "ref": (550.0, 1100.0)}


def caso_rebolledo(E_pJ, con_b3):
    t_fwhm = 50e-15
    T0 = t_fwhm / 1.7627
    betas = {2: PSK_KM(44.0, 2)}
    if con_b3:
        betas[3] = PSK_KM(-0.305, 3)
        betas[4] = PSK_KM(3.33e-3, 4)
    return {"nombre": f"Rebolledo-Salgado 2022, {E_pJ:.0f} pJ" + (" (parábola Fig. 1b)" if con_b3 else ""),
            "lam0": 1560e-9, "t_fwhm": t_fwhm, "P0": E_pJ * 1e-12 / (2 * T0),
            "L": 0.20, "gamma": 0.7, "alpha": 2.09 * math.log(10) / 10, "f_R": 0.0,
            "betas": betas, "n": 2 ** 13, "ventana": 20e-12, "pasos": 4000,
            "ref": (1010.0, 2020.0) if E_pJ >= 300 else None}


def main():
    import matplotlib.pyplot as plt
    GR.aplicar_estilo()
    res = {}

    # ── Caso 1: Dudley ──
    c = caso_dudley()
    t = time.time()
    r, lam, S = correr(c, c["pasos"])
    _, lam2, S2 = correr(c, 2 * c["pasos"])
    lo, hi = G2.ancho(lam, S, -20)
    dif = float(np.max(np.abs(S - S2)[S > -40]))
    err = max(abs(lo - c["ref"][0]) / c["ref"][0], abs(hi - c["ref"][1]) / c["ref"][1])
    res["dudley"] = {"borde_-20dB_nm": [lo, hi], "ref_nm": c["ref"], "error_rel": err,
                     "convergencia_max_dB(S>-40)": dif, "t_s": time.time() - t}
    print(f"Dudley: −20 dB = {lo:.0f}–{hi:.0f} nm (ref. {c['ref'][0]:.0f}–{c['ref'][1]:.0f}); "
          f"error {err*100:.1f} %; Δ convergencia {dif:.2f} dB")
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    ax[0].plot(lam, S, color=GR.AZUL, lw=1)
    ax[0].axhline(-20, color="k", ls=":", lw=0.8)
    for x in c["ref"]:
        ax[0].axvline(x, color=GR.BERMELLON, ls="--", lw=0.8)
    ax[0].set(xlim=(400, 1400), ylim=(-60, 3), xlabel="Longitud de onda [nm]",
              ylabel="Densidad espectral [dB, norm.]", title="Dudley 2006, Fig. 3: salida a 15 cm")
    Sz = np.abs(np.fft.fftshift(r["At_zw"], axes=1)) ** 2
    f = np.fft.fftshift(r["omega"]) / (2 * np.pi)
    lz = C / (C / c["lam0"] + f) * 1e9
    ok = (C / c["lam0"] + f) > 0
    o = np.argsort(lz[ok])
    Sz = 10 * np.log10(Sz / Sz.max() + 1e-30)[:, ok][:, o]
    m = ax[1].pcolormesh(lz[ok][o], r["z_m"] * 100, Sz, vmin=-40, vmax=0, cmap="magma", shading="auto")
    ax[1].set(xlim=(400, 1400), xlabel="Longitud de onda [nm]", ylabel="z [cm]",
              title="Evolución espectral")
    fig.colorbar(m, ax=ax[1], label="dB")
    fig.tight_layout()
    GR.guardar_fig(fig, "dudley2006_fig3", FIG)

    # ── Caso 2: Rebolledo-Salgado ──
    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    res["rebolledo"] = {}
    for k, con_b3 in enumerate((False, True)):
        for E, col in zip((24, 100, 328), (GR.CIELO, GR.AZUL, GR.BERMELLON)):
            c = caso_rebolledo(E, con_b3)
            t = time.time()
            r, lam, S = correr(c, c["pasos"])
            entry = {"P0_W": c["P0"], "borde_-20dB_nm": list(G2.ancho(lam, S, -20)),
                     "borde_-30dB_nm": list(G2.ancho(lam, S, -30)), "t_s": time.time() - t}
            if E == 328:
                _, lam2, S2 = correr(c, 2 * c["pasos"])
                entry["convergencia_max_dB(S>-40)"] = float(np.max(np.abs(S - S2)[S > -40]))
            res["rebolledo"][c["nombre"]] = entry
            print(f"{c['nombre']}: −20 dB = {entry['borde_-20dB_nm'][0]:.0f}–"
                  f"{entry['borde_-20dB_nm'][1]:.0f} nm (P0 = {c['P0']:.0f} W)")
            ax[k].plot(lam, S, color=col, lw=1, label=f"{E} pJ")
        ax[k].axvline(1010, color="k", ls="--", lw=0.7)
        ax[k].axvline(2020, color="k", ls="--", lw=0.7)
        ax[k].set(xlim=(900, 2300), ylim=(-50, 3), xlabel="Longitud de onda [nm]",
                  ylabel="Densidad espectral [dB, norm.]",
                  title="Rebolledo-Salgado 2022: " + ("perfil parabólico (β₂–β₄)" if con_b3 else "solo β₂"))
        ax[k].legend(fontsize=8)
    fig.tight_layout()
    GR.guardar_fig(fig, "rebolledo2022_andi", FIG)

    FIG.mkdir(parents=True, exist_ok=True)
    (FIG / "resultados_validacion.json").write_text(json.dumps(res, indent=2, ensure_ascii=False),
                                                     encoding="utf-8")
    print("OK: figuras y JSON en", FIG)


if __name__ == "__main__":
    main()
