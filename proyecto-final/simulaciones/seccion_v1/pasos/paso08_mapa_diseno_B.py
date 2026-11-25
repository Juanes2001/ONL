"""
paso08_mapa_diseno_B.py — semana 2 del plan: mapa de diseño de la arquitectura B (analito como
cladding de la guía del SC) y primera prueba de robustez frente a la energía del pulso.

Qué añade a paso07:
  1. Bordes del espectro INTERPOLADOS entre muestras (cruce lineal del nivel en dB), con rejilla
     espectral más fina (2^14 puntos en 16 ps → 62.5 GHz ≈ 0.5 nm a 1550 nm). En paso07 la rejilla
     de ~1 nm cuantizaba los bordes y alguna pendiente salía 0.0.
  2. Mapa (L, E): z de 1 a 10 mm y E de 30 pJ a 2 nJ, en los 3 anchos finalistas (TE0).
  3. Robustez frente a la energía: en n = 1.35 se corre además E·(1 ± 5 %). Para cada métrica M:
       S_n  = ∂M/∂n                 (sensibilidad al analito, por RIU)
       S_E  = ∂M/∂(ln E)            (sensibilidad a la energía relativa)
       Δn_eq(5 %) = |S_E·0.05 / S_n|  (cambio de índice que imita una fluctuación de 5 % de energía)
     Cuanto menor Δn_eq, más robusta la métrica. Se prueban bordes a −20 y −30 dB, centroide,
     ancho RMS, transmisión y COCIENTES de bandas (azul/rojo), que deberían cancelar parte de la
     dependencia con la energía.
  4. Medida DIFERENCIAL con un canal de referencia de agua pura (n = 1.33) alimentado por el mismo
     pulso: M_diff = M(n) − M(1.33). La fluctuación de energía afecta a los dos canales casi igual,
     así que su efecto sobre M_diff es de segundo orden: ∂M_diff/∂lnE ≈ ∂²M/∂lnE∂n · Δn. Se mide
     corriendo E·(1 ± 5 %) en n = 1.33 y en n = 1.37 (primer hallazgo de la corrida rápida del
     2026-11-23: los bordes solos dan Δn_eq ≈ 0.03 RIU, es decir, no son robustos).

Física de entrada idéntica a paso07 (β(ω; n), γ(n), α(ω; n) del FDE de paso02b); con y sin la
absorción del agua (control). Bomba sech² de 100 fs a 1550 nm, f_R = 0, τ_sh = 1/ω0.
"""
from __future__ import annotations

import time

import numpy as np

import _ruta  # noqa: F401
import paso07_sc_vs_analito as p07
from comun import almacen, entorno, gnlse_v2, graficas
from comun import plataforma as P

PASO = "paso08_mapa_diseno_B"

CONFIG = {
    "W_UM": [1.0, 1.5, 2.2],
    "POL": "te",
    "ENERGIAS_PJ": [30.0, 100.0, 300.0, 600.0, 1000.0, 2000.0],
    "PERTURBACION_E": 0.05,          # ±5 % de energía, evaluada en N_REF
    "N_REF": 1.35,
    "T_FWHM_FS": 100.0,
    "LAMBDA0_NM": P.LAMBDA0_NM,
    "Z_MM": [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0],
    "ALFA_BASE_DBCM": 1.0,
    "ALFA_FUERA_TABLA_1_M": 1.0e4,
    "N_PUNTOS": 2 ** 14, "VENTANA_PS": 16.0, "N_PASOS": 3000,
    "NIVELES_DB": [-20.0, -30.0],
    # Bandas para cocientes azul/rojo (nm): a ambos lados de la bomba.
    "BANDA_AZUL_NM": [1300, 1450], "BANDA_ROJA_NM": [1650, 1800],
    "ABSORCION_AGUA": [True, False],
}
RAPIDO = {"W_UM": [1.5], "ENERGIAS_PJ": [300.0, 1000.0], "N_PUNTOS": 2 ** 13,
          "VENTANA_PS": 8.0, "N_PASOS": 1200}


def borde_interp(lam, SdB, nivel, lado):
    """λ del cruce más externo del nivel (dB), interpolado linealmente entre muestras."""
    idx = np.where(SdB >= nivel)[0]
    if idx.size == 0:
        return np.nan
    if lado == "azul":
        i = idx.min()
        if i == 0:
            return float(lam[0])
        x0, x1, y0, y1 = lam[i - 1], lam[i], SdB[i - 1], SdB[i]
    else:
        i = idx.max()
        if i == len(lam) - 1:
            return float(lam[-1])
        x0, x1, y0, y1 = lam[i], lam[i + 1], SdB[i], SdB[i + 1]
    return float(x0 + (nivel - y0) * (x1 - x0) / (y1 - y0))


def metricas_z(r, cfg, E_in):
    lam0 = cfg["LAMBDA0_NM"] * 1e-9
    out = {}
    for zmm in cfg["Z_MM"]:
        k = int(np.argmin(np.abs(r["z_m"] - zmm * 1e-3)))
        At = r["At_zw"][k]
        lam, SdB = gnlse_v2.espectro_lambda(At, r["omega"], lam0)
        Sl = 10 ** (SdB / 10) / lam ** 2             # densidad por nm (jacobiano c/λ²)
        m = {}
        for niv in cfg["NIVELES_DB"]:
            m[f"azul{niv:g}"] = borde_interp(lam, SdB, niv, "azul")
            m[f"rojo{niv:g}"] = borde_interp(lam, SdB, niv, "rojo")
            m[f"ancho{niv:g}"] = m[f"rojo{niv:g}"] - m[f"azul{niv:g}"]
        msk = SdB > -40
        cen = float(np.sum(lam[msk] * Sl[msk]) / np.sum(Sl[msk]))
        m["centroide"] = cen
        m["rms"] = float(np.sqrt(np.sum((lam[msk] - cen) ** 2 * Sl[msk]) / np.sum(Sl[msk])))
        m["transm_dB"] = float(10 * np.log10(np.sum(np.abs(At) ** 2) / E_in))
        ba, br = cfg["BANDA_AZUL_NM"], cfg["BANDA_ROJA_NM"]
        pa = np.sum(Sl[(lam >= ba[0]) & (lam <= ba[1])])
        pr = np.sum(Sl[(lam >= br[0]) & (lam <= br[1])])
        m["cociente_az_rojo_dB"] = float(10 * np.log10((pa + 1e-300) / (pr + 1e-300)))
        out[f"z{zmm:g}"] = m
    return out


def correr(tabla, cfg, E, agua):
    r, P0, _ = p07.caso(tabla, cfg, E, con_agua=agua)
    n = cfg["N_PUNTOS"]
    T = (np.arange(n) - n // 2) * (cfg["VENTANA_PS"] * 1e-12 / n)
    E_in = float(np.sum(np.abs(np.fft.ifft(gnlse_v2.pulso(T, cfg["T_FWHM_FS"] * 1e-15, P0))) ** 2))
    return metricas_z(r, cfg, E_in)


def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.preparar_paso(PASO, cfg)
    tablas = almacen.leer_contrato("paso02b_dispersion_vs_analito")["tablas"]
    ns = sorted({f["n_analito"] for f in tablas.values()})
    nref = min(ns, key=lambda x: abs(x - cfg["N_REF"]))
    dE = cfg["PERTURBACION_E"]
    res, sens = {}, {}
    t0 = time.time()
    total = len(cfg["W_UM"]) * len(cfg["ENERGIAS_PJ"]) * (len(ns) + 6) * len(cfg["ABSORCION_AGUA"])
    n_lo, n_hi = ns[0], ns[-1]
    hechos = 0
    for agua in cfg["ABSORCION_AGUA"]:
        suf = "agua" if agua else "sinagua"
        for W in cfg["W_UM"]:
            for E in cfg["ENERGIAS_PJ"]:
                filas = {}
                for na in ns:
                    filas[na] = correr(tablas[f"{cfg['POL']}_W{W*1e3:.0f}_n{na:.3f}"], cfg, E, agua)
                    hechos += 1
                tref = tablas[f"{cfg['POL']}_W{W*1e3:.0f}_n{nref:.3f}"]
                mas = correr(tref, cfg, E * (1 + dE), agua)
                menos = correr(tref, cfg, E * (1 - dE), agua)
                t_lo = tablas[f"{cfg['POL']}_W{W*1e3:.0f}_n{n_lo:.3f}"]
                t_hi = tablas[f"{cfg['POL']}_W{W*1e3:.0f}_n{n_hi:.3f}"]
                lo_mas, lo_menos = correr(t_lo, cfg, E * (1 + dE), agua), correr(t_lo, cfg, E * (1 - dE), agua)
                hi_mas, hi_menos = correr(t_hi, cfg, E * (1 + dE), agua), correr(t_hi, cfg, E * (1 - dE), agua)
                hechos += 6
                clave = f"W{W*1e3:.0f}_E{E:g}_{suf}"
                res[clave] = {"por_n": {f"{na:.3f}": filas[na] for na in ns},
                              "E_mas": mas, "E_menos": menos}
                for kz in filas[ns[0]]:
                    for met in filas[ns[0]][kz]:
                        y = np.array([filas[na][kz][met] for na in ns])
                        if not np.all(np.isfinite(y)):
                            continue
                        S_n = float(np.polyfit(ns, y, 1)[0])
                        S_E = float((mas[kz][met] - menos[kz][met]) / (np.log(1 + dE) - np.log(1 - dE)))
                        dn_eq = abs(S_E * dE / S_n) if S_n != 0 else np.inf
                        # Diferencial con referencia de agua pura: M(n_hi) − M(n_lo) frente a E
                        dlnE = np.log(1 + dE) - np.log(1 - dE)
                        S_E_diff = ((hi_mas[kz][met] - lo_mas[kz][met]) - (hi_menos[kz][met] - lo_menos[kz][met])) / dlnE
                        S_n_diff = (filas[n_hi][kz][met] - filas[n_lo][kz][met]) / (n_hi - n_lo)
                        dn_eq_diff = abs(S_E_diff * dE / S_n_diff) if S_n_diff != 0 else np.inf
                        sens[f"{clave}_{kz}_{met}"] = {"W_um": W, "E_pJ": E, "agua": agua,
                                                       "z_mm": float(kz[1:]), "metrica": met,
                                                       "S_n": S_n, "S_lnE": S_E,
                                                       "dn_eq_5pct": float(dn_eq),
                                                       "S_lnE_diff": float(S_E_diff),
                                                       "dn_eq_5pct_diferencial": float(dn_eq_diff)}
                print(f"[{PASO}] {suf:7s} W={W:.1f} E={E:6.0f} pJ listo  ({hechos}/{total}, "
                      f"{time.time()-t0:.0f} s)", flush=True)
    # Ranking: las 15 combinaciones con menor Δn_eq (con agua, que es el caso real)
    filas = sorted([s for s in sens.values() if s["agua"] and np.isfinite(s["dn_eq_5pct"])],
                   key=lambda s: s["dn_eq_5pct"])
    print(f"[{PASO}] Mejores metricas (con agua), menor Δn equivalente a ±5 % de energia:", flush=True)
    for s in filas[:15]:
        print(f"  W={s['W_um']:.1f} E={s['E_pJ']:6.0f} pJ z={s['z_mm']:4.1f} mm  {s['metrica']:20s} "
              f"S_n={s['S_n']:9.2f}/RIU  S_lnE={s['S_lnE']:9.2f}  Δn_eq={s['dn_eq_5pct']:.2e}", flush=True)
    filas_d = sorted([s for s in sens.values() if s["agua"] and np.isfinite(s["dn_eq_5pct_diferencial"])],
                     key=lambda s: s["dn_eq_5pct_diferencial"])
    print(f"[{PASO}] Mejores metricas DIFERENCIALES (referencia de agua pura, con agua):", flush=True)
    for s in filas_d[:15]:
        print(f"  W={s['W_um']:.1f} E={s['E_pJ']:6.0f} pJ z={s['z_mm']:4.1f} mm  {s['metrica']:20s} "
              f"S_n={s['S_n']:9.2f}/RIU  Δn_eq={s['dn_eq_5pct']:.2e}  Δn_eq_dif={s['dn_eq_5pct_diferencial']:.2e}",
              flush=True)
    figuras(sens, cfg)
    almacen.escribir_contrato(PASO, {"resultados": res, "sensibilidades": sens,
                                     "ranking_agua": filas[:50], "ranking_diferencial": filas_d[:50],
                                     "n_analito": ns,
                                     "n_ref": nref}, cfg)
    return 0


def figuras(sens, cfg):
    """Mapas (E × z) por ancho: S_n, Δn_eq del canal solo y Δn_eq diferencial.
    Ejes categóricos (índices) para que se vean todas las energías (con eje log y celdas
    'nearest' se perdían las de < 1 nJ; corregido el 2026-11-23)."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import LogNorm
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    Es, Zs = cfg["ENERGIAS_PJ"], cfg["Z_MM"]
    for met, etiqueta, unidad in (("azul-20", "borde azul −20 dB", "nm/RIU"),
                                  ("ancho-20", "ancho −20 dB", "nm/RIU"),
                                  ("cociente_az_rojo_dB", "cociente azul/rojo", "dB/RIU")):
        fig, axs = plt.subplots(3, len(cfg["W_UM"]), figsize=(4.4 * len(cfg["W_UM"]), 10), squeeze=False)
        for j, W in enumerate(cfg["W_UM"]):
            M = {k: np.full((len(Es), len(Zs)), np.nan) for k in ("S_n", "dn_eq_5pct", "dn_eq_5pct_diferencial")}
            for a, E in enumerate(Es):
                for b, z in enumerate(Zs):
                    s = sens.get(f"W{W*1e3:.0f}_E{E:g}_agua_z{z:g}_{met}")
                    if s:
                        for k in M:
                            M[k][a, b] = s[k]
            for fila, (k, tit, cmap, log) in enumerate((
                    ("S_n", f"S_n ({unidad})", "viridis", False),
                    ("dn_eq_5pct", "Δn_eq canal solo (RIU)", "magma_r", True),
                    ("dn_eq_5pct_diferencial", "Δn_eq diferencial (RIU)", "magma_r", True))):
                ax = axs[fila][j]
                Z = M[k]
                norm = None
                if log:
                    ok = np.isfinite(Z) & (Z > 0)
                    if ok.any():
                        norm = LogNorm(vmin=np.nanmin(Z[ok]), vmax=np.nanmax(Z[ok]))
                im = ax.imshow(Z, origin="lower", aspect="auto", cmap=cmap, norm=norm)
                ax.set_xticks(range(len(Zs)), [f"{z:g}" for z in Zs])
                ax.set_yticks(range(len(Es)), [f"{E:g}" for E in Es])
                ax.set(xlabel="Longitud z (mm)", ylabel="Energía del pulso (pJ)",
                       title=f"W = {W:.1f} µm · {etiqueta}")
                fig.colorbar(im, ax=ax, label=tit)
        fig.tight_layout()
        graficas.guardar_fig(fig, f"mapa_{met.replace('-', 'm')}", dfig)


def solo_figuras():
    """Regenera las figuras desde el contrato, sin recalcular (python paso08_... --solo-figuras)."""
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    figuras(almacen.leer_contrato(PASO)["sensibilidades"], cfg)


if __name__ == "__main__":
    import sys
    if "--solo-figuras" in sys.argv:
        solo_figuras()
        raise SystemExit(0)
    raise SystemExit(main())
