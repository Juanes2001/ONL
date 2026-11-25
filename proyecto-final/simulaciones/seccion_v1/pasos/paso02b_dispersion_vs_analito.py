"""
paso02b_dispersion_vs_analito.py — dispersión completa β(λ) frente al índice del analito.

Para qué (plan de acción 2026-11-19, arquitectura B): si el analito es el cladding de la guía
donde se genera el supercontinuo, el espectro de salida cambia con n_analito a través de
β(ω), γ(ω) y la pérdida del agua (Γ_clad). paso02 dio la dispersión completa SOLO con
n = 1.33, y con 1.34–1.37 únicamente n_eff en 1550 nm. Aquí se barre λ completo para cada n,
en los anchos finalistas que eligió paso02 (Hito 1):
    W = 1.0 µm  → mayor γ (1.40 W⁻¹m⁻¹) y mayor Γ_clad (0.19): el más sensible al analito;
    W = 1.5 µm  → compromiso (D = −374 ps/(nm·km));
    W = 2.2 µm  → dispersión normal más plana (D ≈ −344 ps/(nm·km) en 1.05–2.15 µm).
TE0 es el modo de trabajo (TM0 es 3–4× más normal); el TM0 sale en el mismo solve y se guarda.

Salidas por (W, n_analito, pol): n_eff(λ), A_eff(λ), γ(λ), q_clad(λ) (tabla para la GNLSE con
β(ω) completo y pérdida α(ω) = Γ_abs·α_agua), β2…β4 y D en 1550 nm, y las derivadas
∂β2/∂n_analito y ∂D/∂n_analito en 1550 nm (ajuste lineal sobre los 5 n).

Coste: 3 W × 5 n × 25 λ = 375 solves (~9.6 s/solve medido en paso02 → ~1 h). Reanudable con
`python3 main.py --solo paso02b_dispersion_vs_analito --reanudar`.
"""
from __future__ import annotations

import time

import numpy as np

import _ruta  # noqa: F401
from comun import almacen, dispersion, entorno, graficas, seccion
from comun import plataforma as P

PASO = "paso02b_dispersion_vs_analito"
POLS = ("te", "tm")
CAMPOS = [f"{c}_{pol}" for pol in POLS
          for c in ("neff", "neffi", "aeff_um2", "gamma", "q_nucleo", "q_clad", "pot_clad")]

CONFIG = {
    "H_UM": P.ALTURA_NUCLEO_UM,
    "W_UM": [1.0, 1.5, 2.2],
    "N_ANALITO": [1.33, 1.34, 1.35, 1.36, 1.37],
    # Mismo eje λ que paso02 (25 puntos cada 50 nm, incluye 1.55 exacto) para comparar.
    "LAMBDA_UM": [round(1.0 + 0.05 * k, 3) for k in range(25)],
    # Malla y dominio idénticos a paso02 (validados por paso00): la diferencia entre n se
    # mide con el mismo error de discretización, que así se cancela en ∂β2/∂n.
    "N_MODOS": 16,
    "Y_MARGEN_UM": 3.0, "Z_ABAJO_UM": 3.0, "Z_ARRIBA_UM": 3.0,
    "MALLA_Y": 120, "MALLA_Z": 100,
    "MALLA_FINA_NM": 10.0, "MALLA_FINA_PAD_UM": 0.30,
    "MATERIALES_DISPERSIVOS": True, "ANCLAR_A_TESIS": True, "ANALITO_DISPERSIVO": True,
    "OCULTAR_GUI": True,
}
RAPIDO = {"W_UM": [1.5], "N_ANALITO": [1.33, 1.37],
          "LAMBDA_UM": [round(1.2 + 0.1 * k, 2) for k in range(9)],
          "MALLA_Y": 70, "MALLA_Z": 60, "MALLA_FINA_NM": 20.0}


def _ruta(dirc, na):
    return dirc / f"seccion_H400nm_analito_n{na:.3f}.h5"


def barrer(cfg):
    dirc = almacen.dir_cache(PASO)
    H = cfg["H_UM"]
    W_list, lam_list = list(cfg["W_UM"]), list(cfg["LAMBDA_UM"])
    nl = len(lam_list)
    app = None
    t0 = time.time()
    try:
        for na in cfg["N_ANALITO"]:
            ruta = _ruta(dirc, na)
            almacen.init_h5(ruta, {**cfg, "N_ACTUAL": na}, {"W_um": W_list, "lambda_um": lam_list},
                            CAMPOS, len(W_list) * nl)
            for iw, W in enumerate(W_list):
                guess = None
                for il, lam in enumerate(lam_list):
                    i = iw * nl + il
                    if almacen.ya_calculado(ruta, i):
                        continue
                    if app is None:
                        print(f"[{PASO}] abriendo sesion MODE (puede tardar; no es un cuelgue)",
                              flush=True)
                        app = entorno.abrir_mode(ocultar_gui=cfg.get("OCULTAR_GUI", True))
                    n_idx, n2c = seccion.indices_caso(lam, "analito", cfg, n_analito=na)
                    r = seccion.resolver(app, cfg, W, H, lam, n_idx, n2c, neff_guess=guess)
                    almacen.escribir_punto(ruta, i, {k: r.get(k, np.nan) for k in CAMPOS})
                    guess = {p: r[f"neff_{p}"] for p in POLS if np.isfinite(r[f"neff_{p}"])} or None
                    print(f"[{PASO}] n={na:.3f} W={W:.2f} lam={lam:.3f} "
                          f"TE {r['neff_te']:.6f} TM {r['neff_tm']:.6f} "
                          f"gTE {r['gamma_te']:.3f}  ({time.time()-t0:.0f} s)", flush=True)
    finally:
        if app is not None:
            try:
                app.close()
            except Exception:  # noqa: BLE001
                pass


def procesar(cfg):
    dirc = almacen.dir_cache(PASO)
    lam0_m = P.LAMBDA0_NM * 1e-9
    tablas, resumen = {}, {}
    for na in cfg["N_ANALITO"]:
        d = almacen.leer_resultados(_ruta(dirc, na))
        W_list = d["eje_W_um"]
        lam_m = d["eje_lambda_um"] * 1e-6
        nl = len(lam_m)
        il0 = int(np.argmin(np.abs(lam_m - lam0_m)))
        for pol in POLS:
            for iw, W in enumerate(W_list):
                sl = slice(iw * nl, (iw + 1) * nl)
                neff = d[f"neff_{pol}"][sl]
                clave = f"{pol}_W{W*1e3:.0f}_n{na:.3f}"
                b = dispersion.betas_en(lam_m, neff, lam0_m)
                lam_b, b2_b, ng_b = dispersion.beta2_banda(lam_m, neff)
                fila = {"pol": pol, "W_um": float(W), "n_analito": float(na),
                        "lambda_um": (lam_m * 1e6).tolist(), "neff": neff.tolist(),
                        "aeff_um2": d[f"aeff_um2_{pol}"][sl].tolist(),
                        "gamma": d[f"gamma_{pol}"][sl].tolist(),
                        "q_clad": d[f"q_clad_{pol}"][sl].tolist(),
                        "lambda_banda_nm": (lam_b * 1e9).tolist(),
                        "D_banda_ps_nm_km": dispersion.D_ps_nm_km(lam_b, b2_b).tolist(),
                        "ng_banda": ng_b.tolist(),
                        "neff_1550": float(neff[il0]),
                        "gamma_1550": float(d[f"gamma_{pol}"][iw * nl + il0]),
                        "q_clad_1550": float(d[f"q_clad_{pol}"][iw * nl + il0])}
                if b:
                    fila.update({"ng_1550": b["ng"], "beta2_ps2_km_1550": b["beta2"] * 1e27,
                                 "beta3_ps3_km_1550": b["beta3"] * 1e39,
                                 "beta4_ps4_km_1550": b["beta4"] * 1e51,
                                 "D_ps_nm_km_1550": float(dispersion.D_ps_nm_km(lam0_m, b["beta2"])),
                                 "Gamma_abs_clad_1550": b["ng"] * fila["q_clad_1550"]})
                tablas[clave] = fila
    # Derivadas frente a n_analito en 1550 nm (ajuste lineal sobre los n disponibles).
    for pol in POLS:
        for W in cfg["W_UM"]:
            filas = [tablas[f"{pol}_W{W*1e3:.0f}_n{na:.3f}"] for na in cfg["N_ANALITO"]]
            filas = [f for f in filas if "beta2_ps2_km_1550" in f]
            if len(filas) < 2:
                continue
            ns = np.array([f["n_analito"] for f in filas])
            res = {"W_um": W, "pol": pol, "n": ns.tolist()}
            for k in ("beta2_ps2_km_1550", "D_ps_nm_km_1550", "gamma_1550", "neff_1550",
                      "Gamma_abs_clad_1550", "ng_1550"):
                y = np.array([f[k] for f in filas])
                res[k] = y.tolist()
                res[f"d_{k}_dn"] = float(np.polyfit(ns, y, 1)[0])
            res["S_bulk_nm_RIU"] = float(P.LAMBDA0_NM * res["d_neff_1550_dn"] / np.mean(res["ng_1550"]))
            resumen[f"{pol}_W{W*1e3:.0f}"] = res
    return tablas, resumen


def figuras(tablas, resumen, cfg):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    cmap = plt.get_cmap("viridis")
    Ws = cfg["W_UM"]
    fig, axs = plt.subplots(1, len(Ws), figsize=(4.2 * len(Ws), 3.8), sharey=True, squeeze=False)
    for ax, W in zip(axs[0], Ws):
        for j, na in enumerate(cfg["N_ANALITO"]):
            f = tablas.get(f"te_W{W*1e3:.0f}_n{na:.3f}")
            if f:
                ax.plot(f["lambda_banda_nm"], f["D_banda_ps_nm_km"],
                        color=cmap(j / max(1, len(cfg["N_ANALITO"]) - 1)), label=f"n = {na:.2f}")
        ax.axhline(0, color="k", lw=0.7)
        ax.axvline(P.LAMBDA0_NM, color="0.5", ls="--", lw=0.7)
        ax.set_title(f"TE0 · W = {W:.1f} µm · H = 400 nm")
        ax.set_xlabel("Longitud de onda λ (nm)")
    axs[0][0].set_ylabel("D (ps nm$^{-1}$ km$^{-1}$)   [D > 0: anómala]")
    axs[0][-1].legend(fontsize=7, title="n analito")
    graficas.guardar_fig(fig, "D_vs_lambda_vs_n_analito_TE", dfig)


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.abrir_paso(PASO, cfg)
    n = len(cfg["W_UM"]) * len(cfg["N_ANALITO"]) * len(cfg["LAMBDA_UM"])
    print(f"[{PASO}] {n} solves (W x n_analito x lambda)", flush=True)
    barrer(cfg)
    tablas, resumen = procesar(cfg)
    for k, r in sorted(resumen.items()):
        print(f"  {k:10s} beta2(1550) = {r['beta2_ps2_km_1550'][0]:7.1f}…{r['beta2_ps2_km_1550'][-1]:7.1f} ps2/km "
              f"| dbeta2/dn = {r['d_beta2_ps2_km_1550_dn']:8.1f} ps2/km/RIU "
              f"| dD/dn = {r['d_D_ps_nm_km_1550_dn']:8.1f} ps/nm/km/RIU "
              f"| dgamma/dn = {r['d_gamma_1550_dn']:6.3f} /W/m/RIU | S = {r['S_bulk_nm_RIU']:.1f} nm/RIU",
              flush=True)
    figuras(tablas, resumen, cfg)
    almacen.escribir_contrato(PASO, {"tablas": tablas, "resumen": resumen}, cfg)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
