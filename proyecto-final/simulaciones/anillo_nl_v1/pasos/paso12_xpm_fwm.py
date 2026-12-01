"""
paso12_xpm_fwm.py — XPM y FWM estimulada dentro del anillo: tres modos acoplados (bomba, señal, idler).

Teoría: proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf §5 (XPM) y §6 (FWM).
Normalización de paso11 (τ = κt/2, Ψ_x = sqrt(2g/κ) a_x, ζ_x = 2(ω_res,x − ω_x)/κ, f² = P/P_th), mismo g
para los tres modos. Cada modo en el marco de su láser; idler en ω_i = 2ω_p − ω_s:

  dΨp/dτ = −(1+iζp)Ψp + i(|Ψp|² + 2|Ψs|² + 2|Ψi|²)Ψp + 2i Ψs Ψi Ψp* + fp
  dΨs/dτ = −(1+iζs)Ψs + i(|Ψs|² + 2|Ψp|² + 2|Ψi|²)Ψs + i Ψp² Ψi*      + fs
  dΨi/dτ = −(1+iζi)Ψi + i(|Ψi|² + 2|Ψp|² + 2|Ψs|²)Ψi + i Ψp² Ψs*

con ζi = d_μ + 2ζp − ζs, d_μ = 2(ω_μ + ω_−μ − 2ω_0)/κ ≈ 2D₂μ²/κ. La bomba es DINÁMICA (con SPM, XPM y
agotamiento); señal e idler llevan todos sus términos Kerr.

Bomba en lo alto de su resonancia caliente (ζp = ρ, fp² = ρ ⇒ Ψp = sqrt(ρ)) y señal en su resonancia
caliente (ζs = 2ρ). Entonces el desajuste efectivo del idler es u ≡ 2Δ/κ = d_μ − 2ρ (ec. Delta del PDF).

Validaciones:
 V0. Los coeficientes Kerr (factores 2 de la XPM, 1 y 2 de la FWM) se comprueban proyectando |A|²A
     por FFT, con A = Ψp + Ψs e^{−it} + Ψi e^{+it} (independiente de la cuenta a mano del PDF).
 V1. η_FWM del RK4 frente a 4η²ρ²/(1+(2Δ/κ)²) con ρ ≪ 1 (error < 2 %).
 V2. η_FWM del RK4 frente a la solución lineal exacta (señal e idler lineales, bomba fija):
         η = 4η²ρ² / [(1−ρ²)² + u²]
     (derivación en este archivo, función eta_lineal), con ρ = 0.3 y 0.7 (error < 0.5 %).
 V3. XPM: el pico de una sonda débil está en ζs = 2ρ mientras la bomba se corre ρ (cociente 2, ±1 %).
 V4. Tasa de crecimiento paramétrico sin entrada de señal: −1 + Re sqrt(ρ² − (Δ/κ)²) en unidades de
     κ/2 (umbral ρ² > 1 + (Δ/κ)²), con un d_μ > 0 de prueba (anómalo) y uno < 0 (normal). Error < 0.02.
Resultados físicos (dispersión de paso10, TE0, Q_L supuesto, η = 0.5):
 - ancho de banda de FWM frente a W (SiO₂ y agua) y radio, a baja potencia y con el corrimiento Kerr;
 - η_FWM en la resonancia vecina (μ = 1) frente al radio: el compromiso radio–umbral–dispersión;
 - espectro de conversión del anillo SiO₂ W 1.5 µm, R 100 µm (RK4 en μ enteros + curva lineal exacta).
Límites: un solo g (mismo solape y polarización), sin efecto termo-óptico, guía recta (sin FDE curvo).

Derivación de eta_lineal (estado estacionario, Ψp = sqrt(ρ) real, εs = ζs − 2ρ, εi = ζi − 2ρ):
  0 = −(1+iεs)Ψs + iρΨi* + fs ,   0 = −(1+iεi)Ψi + iρΨs*  ⇒  Ψi* = −iρΨs/(1 − iεi)
  ⇒ Ψs = fs / [1 + iεs − ρ²/(1 − iεi)],   |Ψi|² = ρ²|Ψs|²/(1 + εi²)
  η = κ_ex1|a_i|²/|s_s|² = 4η²|Ψi|²/fs²  →  con εs = 0, εi = u:  η = 4η²ρ²/[(1 − ρ²)² + u²].
"""
from __future__ import annotations

import math

import numpy as np

import _ruta  # noqa: F401
from comun import almacen, entorno, graficas
from comun import plataforma as P

PASO = "paso12_xpm_fwm"
C = P.SPEED_OF_LIGHT

CONFIG = {
    "DTAU": 0.01, "TAU_EST": 80.0,              # RK4 hasta el estado estacionario (τ = κt/2)
    "FS": 1e-4,                                 # amplitud normalizada de la señal (débil)
    "V1_RHO": 0.05, "V2_RHO": [0.3, 0.7],
    "U": [-6.0, 6.0, 25],                       # barrido de u = 2Δ/κ
    "TOL_V1": 0.02, "TOL_V2": 0.005, "TOL_V3": 0.01, "TOL_V4": 0.02,
    "V3_RHO": [0.3, 0.6, 1.0], "V3_DMU": 200.0,  # idler lejos (d_μ grande) para aislar la XPM
    "V4_DMU": [2.0, -2.0], "V4_RHO": [0.3, 0.9, 1.1, 1.5, 2.0, 3.0], "V4_TAU": 45.0,
    # Física
    "Q_L": 1.87e5, "ETA": 0.5,                  # Q_int de la tesis en acoplo crítico (supuesto)
    "RHO_KERR": 0.5,                            # carga para el ancho de banda con corrimiento Kerr
    "P_REF_MW": 30.0,                           # potencia de bomba para η(μ=1) frente a R
    "ESPECTRO": {"clave": "sio2_te_W1500_R100", "P_MW": [10.0, 50.0, 150.0], "MU_MAX": 15},
    "W_COMPROMISO": [1.0, 1.5, 2.2],
}
RAPIDO = {"TAU_EST": 40.0, "U": [-6.0, 6.0, 9]}


# ───────────────────────────── modelo ─────────────────────────────
def rhs(psi, prm):
    p, s, i = psi
    ap, as_, ai = np.abs(p) ** 2, np.abs(s) ** 2, np.abs(i) ** 2
    dp = -(1 + 1j * prm["zp"]) * p + 1j * (ap + 2 * as_ + 2 * ai) * p + 2j * s * i * np.conj(p) + prm["fp"]
    ds = -(1 + 1j * prm["zs"]) * s + 1j * (as_ + 2 * ap + 2 * ai) * s + 1j * p * p * np.conj(i) + prm["fs"]
    di = -(1 + 1j * prm["zi"]) * i + 1j * (ai + 2 * ap + 2 * as_) * i + 1j * p * p * np.conj(s)
    return np.array([dp, ds, di])


def kerr_por_fft(p, s, i, n=64):
    """Proyección de |A|²A sobre e^{0}, e^{−it}, e^{+it}: coeficientes Kerr sin cuentas a mano."""
    t = 2 * np.pi * np.arange(n) / n
    A = p + s * np.exp(-1j * t) + i * np.exp(1j * t)
    NL = np.abs(A) ** 2 * A
    return [np.mean(NL * np.exp(1j * w * t)) for w in (0, 1, -1)]


def integrar(psi0, prm, tau, h, registrar=None):
    """RK4 de paso fijo, vectorizado sobre los casos (última dimensión)."""
    psi = psi0.copy()
    n = int(round(tau / h))
    reg = []
    for k in range(n):
        k1 = rhs(psi, prm); k2 = rhs(psi + h / 2 * k1, prm)
        k3 = rhs(psi + h / 2 * k2, prm); k4 = rhs(psi + h * k3, prm)
        psi = psi + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        if registrar is not None and (k + 1) % registrar == 0:
            reg.append(((k + 1) * h, psi.copy()))
    return psi, reg


def casos_fwm(rho, dmu, fs):
    """Bomba en su resonancia caliente, señal en la suya: devuelve parámetros y estado inicial."""
    rho = np.asarray(rho, float); dmu = np.asarray(dmu, float)
    zp, zs = rho, 2 * rho
    prm = {"zp": zp, "zs": zs, "zi": dmu + 2 * zp - zs, "fp": np.sqrt(rho), "fs": fs * np.ones_like(rho)}
    psi0 = np.array([np.sqrt(rho) + 0j, 0 * rho + 0j, 0 * rho + 0j])
    return prm, psi0


def eta_debil(rho, u, eta):
    return 4 * eta ** 2 * rho ** 2 / (1 + u ** 2)


def eta_lineal(rho, u, eta):
    return 4 * eta ** 2 * rho ** 2 / ((1 - rho ** 2) ** 2 + u ** 2)


def mu3db_kerr(rho):
    """|d2|μ² en la mitad del máximo de eta_lineal con u = −(|d2|μ² + 2ρ) (dispersión normal)."""
    return np.sqrt(2 * (1 + rho ** 2) ** 2 - (1 - rho ** 2) ** 2) - 2 * rho


def fisico(fila, Q_L, eta):
    lam = fila["lambda0_nm"] * 1e-9
    w0 = 2 * math.pi * C / lam
    k = w0 / Q_L
    L = 2 * math.pi * fila["R_um"] * 1e-6
    Pth = k ** 2 * fila["ng"] ** 2 * L / (8 * eta * fila["gamma"] * C ** 2)
    d2 = 2 * fila["D2_2pi_MHz"] * 2 * math.pi * 1e6 / k
    return {"kappa": k, "P_th_mW": Pth * 1e3, "d2": d2, "lam": lam}


def dmu_exacto(fila, kappa, mus):
    """d_μ = 2(ω_μ + ω_−μ − 2ω_0)/κ con las resonancias de paso10 (incluye D4, D6...)."""
    mu = np.asarray(fila["mu"]); Di = np.asarray(fila["Dint_2pi_GHz"]) * 2 * math.pi * 1e9
    D = dict(zip(mu.tolist(), Di))
    return np.array([2 * (D[m] + D[-m] - 2 * D[0]) / kappa for m in mus])


# ───────────────────────────── main ─────────────────────────────
def main():
    cfg = entorno.aplicar_perfil(CONFIG, RAPIDO)
    almacen.abrir_paso(PASO, cfg)
    c10 = almacen.leer_contrato("paso10_dispersion_anillo")["casos"]
    h, eta, fs = cfg["DTAU"], cfg["ETA"], cfg["FS"]
    val, ok = {}, True

    # V0 — coeficientes Kerr por FFT
    rng = np.random.default_rng(1)
    err0 = 0.0
    for _ in range(5):
        p, s, i = rng.normal(size=3) + 1j * rng.normal(size=3)
        cp, cs, ci = kerr_por_fft(p, s, i)
        ap, as_, ai = abs(p) ** 2, abs(s) ** 2, abs(i) ** 2
        tp = (ap + 2 * as_ + 2 * ai) * p + 2 * s * i * np.conj(p)
        ts = (as_ + 2 * ap + 2 * ai) * s + p * p * np.conj(i)
        ti = (ai + 2 * ap + 2 * as_) * i + p * p * np.conj(s)
        err0 = max(err0, abs(cp - tp), abs(cs - ts), abs(ci - ti))
    ok0 = err0 < 1e-10
    val["V0_kerr_fft_err_max"] = err0
    print(f"[{PASO}] V0 coeficientes Kerr por FFT: error máx. {err0:.2e} → {'OK' if ok0 else 'FALLA'}", flush=True)
    ok &= ok0

    # V1 + V2 — eficiencia de FWM
    u = np.linspace(*cfg["U"][:2], int(cfg["U"][2]))
    rhos = [cfg["V1_RHO"]] + list(cfg["V2_RHO"])
    R_, U_ = np.meshgrid(rhos, u, indexing="ij")
    prm, psi0 = casos_fwm(R_.ravel(), (U_ + 2 * R_).ravel(), fs)
    psi, _ = integrar(psi0, prm, cfg["TAU_EST"] - 5, h)
    psi_a = psi.copy()
    psi, _ = integrar(psi, prm, 5.0, h)
    conv = float(np.max(np.abs(np.abs(psi[2]) ** 2 / np.abs(psi_a[2]) ** 2 - 1)))
    eta_rk = (4 * eta ** 2 * np.abs(psi[2]) ** 2 / fs ** 2).reshape(R_.shape)
    e_deb = eta_debil(R_, U_, eta); e_lin = eta_lineal(R_, U_, eta)
    err1 = float(np.max(np.abs(eta_rk[0] / e_deb[0] - 1)))
    err2 = float(np.max(np.abs(eta_rk[1:] / e_lin[1:] - 1)))
    err_deb_altos = [float(np.max(np.abs(eta_rk[j] / e_deb[j] - 1))) for j in range(1, len(rhos))]
    ok1, ok2 = err1 < cfg["TOL_V1"], err2 < cfg["TOL_V2"]
    val.update({"V1_rho": cfg["V1_RHO"], "V1_err_rel_max": err1, "V2_rho": cfg["V2_RHO"], "V2_err_rel_max": err2,
                "err_formula_debil_en_rho_V2": err_deb_altos, "convergencia_estacionaria_rel": conv})
    print(f"[{PASO}] V1 η_FWM RK4 vs 4η²ρ²/(1+u²), ρ = {cfg['V1_RHO']}: error máx. {100*err1:.3f} % → {'OK' if ok1 else 'FALLA'}", flush=True)
    print(f"[{PASO}] V2 η_FWM RK4 vs lineal exacta, ρ = {cfg['V2_RHO']}: error máx. {100*err2:.4f} % → {'OK' if ok2 else 'FALLA'}"
          f"  (la fórmula débil se equivoca {', '.join(f'{100*e:.0f} %' for e in err_deb_altos)}; convergencia {conv:.1e})", flush=True)
    ok &= ok1 and ok2

    # V3 — XPM: sonda débil barrida, idler lejos
    zgrid = np.linspace(-1.0, 4.0, 1001)
    v3 = []
    ok3 = True
    for rho in cfg["V3_RHO"]:
        n = zgrid.size
        prm3 = {"zp": rho * np.ones(n), "zs": zgrid, "zi": cfg["V3_DMU"] + 2 * rho - zgrid,
                "fp": math.sqrt(rho) * np.ones(n), "fs": fs * np.ones(n)}
        psi0 = np.array([math.sqrt(rho) * np.ones(n) + 0j, np.zeros(n, complex), np.zeros(n, complex)])
        psi3, _ = integrar(psi0, prm3, 30.0, 0.005)   # |ζi|·h ≈ 1 < 2.8 (estabilidad del RK4)
        S = np.abs(psi3[1]) ** 2
        k = int(np.argmax(S)); a, b, c = np.polyfit(zgrid[k - 3:k + 4], S[k - 3:k + 4], 2)
        z_pico = -b / (2 * a)
        corr_p = float(np.mean(np.abs(psi3[0]) ** 2))         # corrimiento de la bomba (en ζ): ρ medido
        cociente = z_pico / corr_p
        okc = abs(cociente - 2) < 2 * cfg["TOL_V3"]
        v3.append({"rho": rho, "pico_sonda_zeta": z_pico, "corrimiento_bomba_zeta": corr_p, "cociente": cociente})
        print(f"[{PASO}] V3 XPM ρ = {rho:.1f}: pico de la sonda en ζ = {z_pico:.4f}, bomba corrida {corr_p:.4f} → "
              f"cociente {cociente:.4f} → {'OK' if okc else 'FALLA'}", flush=True)
        ok3 &= okc
    val["V3_xpm"] = v3
    ok &= ok3

    # V4 — tasa de crecimiento paramétrico (sin entrada de señal)
    D_, Rh_ = np.meshgrid(cfg["V4_DMU"], cfg["V4_RHO"], indexing="ij")
    prm4, psi0 = casos_fwm(Rh_.ravel(), D_.ravel(), 0.0)
    psi0[1] = 1e-9 * (1 + 0.3j); psi0[2] = 1e-9 * (0.5 - 1j)
    _, reg = integrar(psi0, prm4, cfg["V4_TAU"], h, registrar=10)
    T = np.array([r[0] for r in reg]); Nrm = np.array([np.abs(r[1][1]) ** 2 + np.abs(r[1][2]) ** 2 for r in reg])
    lam_rk, lam_teo, v4 = [], [], []
    ok4 = True
    for j in range(D_.size):
        rho, dmu = Rh_.ravel()[j], D_.ravel()[j]
        dk = (dmu - 2 * rho) / 2                          # Δ/κ
        teo = -1 + np.sqrt(complex(rho ** 2 - dk ** 2)).real
        sel = (T > 3) & (Nrm[:, j] < 1e-6)
        pend = float(np.polyfit(T[sel], 0.5 * np.log(Nrm[sel, j]), 1)[0])
        okj = abs(pend - teo) < cfg["TOL_V4"]
        ok4 &= okj
        v4.append({"d_mu": dmu, "rho": rho, "Delta_sobre_kappa": dk, "tasa_rk4": pend, "tasa_teo": teo,
                   "umbral_superado": bool(rho ** 2 > 1 + dk ** 2)})
        print(f"[{PASO}] V4 d_μ = {dmu:+.1f}, ρ = {rho:.1f}: Δ/κ = {dk:+.2f} | tasa RK4 {pend:+.4f}, teoría {teo:+.4f} "
              f"→ {'OK' if okj else 'FALLA'}{'  (sobre el umbral)' if rho**2 > 1 + dk**2 else ''}", flush=True)
    val["V4_parametrico"] = v4
    ok &= ok4
    val["ok"] = bool(ok)
    print(f"[{PASO}] {'VALIDACION OK' if ok else 'VALIDACION FALLA'}", flush=True)

    # ── Física: ancho de banda frente a dispersión y radio ──
    QL, rk = cfg["Q_L"], cfg["RHO_KERR"]
    fk = math.sqrt(mu3db_kerr(rk))
    tabla = []
    for clave, f in c10.items():
        if f["pol"] != "te" or not f.get("confiable", True):
            continue
        ph = fisico(f, QL, eta)
        mu0 = math.sqrt(1 / abs(ph["d2"]))                     # = sqrt(κ/2|D2|)
        dmu1 = dmu_exacto(f, ph["kappa"], [1])[0]
        rho_ref = cfg["P_REF_MW"] / ph["P_th_mW"]
        tabla.append({"clave": clave, "clad": f["clad"], "W_um": f["W_um"], "R_um": f["R_um"],
                      "FSR_nm": f["FSR_nm"], "D2_2pi_MHz": f["D2_2pi_MHz"], "d2": ph["d2"],
                      "P_th_mW": ph["P_th_mW"], "mu3dB_bajo": mu0, "mu3dB_kerr": mu0 * fk,
                      "dlambda3dB_bajo_nm": mu0 * f["FSR_nm"], "dlambda3dB_kerr_nm": mu0 * fk * f["FSR_nm"],
                      "n_pares_en_banda": int(math.floor(mu0)), "rho_Pref": rho_ref,
                      "eta_mu1_Pref_dB": 10 * math.log10(eta_lineal(rho_ref, dmu1 - 2 * rho_ref, eta)),
                      "xpm_sonda_pm_por_rho": ph["kappa"] * ph["lam"] ** 2 / (2 * math.pi * C) * 1e12})
    print(f"[{PASO}] ancho de banda con Kerr (ρ = {rk}): factor sqrt(|d2|μ²) = {fk:.4f} respecto de baja potencia", flush=True)
    for t in tabla:
        if t["R_um"] == 100.0 and t["W_um"] in (0.8, 1.0, 1.5, 2.2):
            print(f"  {t['clad']:8s} W {t['W_um']:.1f} R 100: D2/2π {t['D2_2pi_MHz']:7.1f} MHz  μ3dB {t['mu3dB_bajo']:.2f}  "
                  f"±{t['dlambda3dB_bajo_nm']:.2f} nm (Kerr ρ={rk}: ±{t['dlambda3dB_kerr_nm']:.2f})  "
                  f"P_th {t['P_th_mW']:.0f} mW  η(μ=1, {cfg['P_REF_MW']:g} mW) {t['eta_mu1_Pref_dB']:.1f} dB", flush=True)

    # Compromiso: η(μ=1) frente a R con el escalado D2 ∝ 1/R², P_th ∝ R (guía recta común a todos los R)
    Rcont = np.geomspace(10, 400, 300)
    comp = {}
    for W in cfg["W_COMPROMISO"]:
        f = c10[f"sio2_te_W{int(round(W*1000))}_R100"]
        ph = fisico(f, QL, eta)
        d2R = ph["d2"] * (100 / Rcont) ** 2; rhoR = cfg["P_REF_MW"] / (ph["P_th_mW"] * Rcont / 100)
        curvas = {}
        for m in (1, 3):
            e = eta_lineal(rhoR, d2R * m * m - 2 * rhoR, eta)
            curvas[m] = 10 * np.log10(e)
        kopt = int(np.argmax(curvas[1]))
        comp[f"{W:g}"] = {"R_um": Rcont, "eta_mu1_dB": curvas[1], "eta_mu3_dB": curvas[3],
                          "R_opt_mu1_um": float(Rcont[kopt]), "eta_opt_mu1_dB": float(curvas[1][kopt]),
                          "rho_en_R_opt": float(rhoR[kopt])}
        print(f"[{PASO}] compromiso SiO₂ W {W:g}, P_p = {cfg['P_REF_MW']:g} mW: η(μ=1) máximo {curvas[1][kopt]:.1f} dB "
              f"en R ≈ {Rcont[kopt]:.0f} µm (ρ = {rhoR[kopt]:.2f})", flush=True)

    # Espectro de conversión con RK4 en los μ enteros
    esp = cfg["ESPECTRO"]; f = c10[esp["clave"]]; ph = fisico(f, QL, eta)
    mus = np.arange(1, esp["MU_MAX"] + 1)
    dmus = dmu_exacto(f, ph["kappa"], mus)
    rho_e = np.array(esp["P_MW"]) / ph["P_th_mW"]
    Rm, Dm = np.meshgrid(rho_e, dmus, indexing="ij")
    prm, psi0 = casos_fwm(Rm.ravel(), Dm.ravel(), fs)
    psi, _ = integrar(psi0, prm, cfg["TAU_EST"], h)
    eta_esp = (4 * eta ** 2 * np.abs(psi[2]) ** 2 / fs ** 2).reshape(Rm.shape)
    e_lin_esp = eta_lineal(Rm, Dm - 2 * Rm, eta)
    err_esp = float(np.max(np.abs(eta_esp / e_lin_esp - 1)))
    lam_mu = dict(zip(f["mu"], f["lambda_mu_nm"]))
    espectro = {"clave": esp["clave"], "P_th_mW": ph["P_th_mW"], "rho": rho_e, "mu": mus,
                "lambda_s_nm": [lam_mu[int(m)] for m in mus], "lambda_i_nm": [lam_mu[-int(m)] for m in mus],
                "lambda_p_nm": lam_mu[0], "d_mu": dmus, "eta_rk4": eta_esp, "eta_lineal": e_lin_esp,
                "err_rel_max_rk4_vs_lineal": err_esp,
                "xpm_sonda_pm": [r * ph["kappa"] * ph["lam"] ** 2 / (2 * math.pi * C) * 1e12 for r in rho_e]}
    print(f"[{PASO}] espectro {esp['clave']} (P_th {ph['P_th_mW']:.0f} mW): RK4 vs lineal exacta, error máx. "
          f"{100*err_esp:.3f} %", flush=True)
    for P_, r, fila in zip(esp["P_MW"], rho_e, eta_esp):
        print(f"  P_p {P_:5.0f} mW (ρ {r:.3f}): η μ=1 {10*np.log10(fila[0]):6.1f} dB, μ=5 {10*np.log10(fila[4]):6.1f} dB, "
              f"μ=10 {10*np.log10(fila[9]):6.1f} dB", flush=True)

    figuras(cfg, u, rhos, eta_rk, v3, v4, tabla, comp, espectro, fk)
    almacen.escribir_contrato(PASO, {"validacion": val, "tabla_fwm": tabla, "factor_kerr_mu3dB": fk,
                                     "compromiso_radio": comp, "espectro": espectro}, cfg)
    return 0 if ok else 1


# ───────────────────────────── figuras ─────────────────────────────
def figuras(cfg, u, rhos, eta_rk, v3, v4, tabla, comp, espectro, fk):
    import matplotlib.pyplot as plt
    graficas.aplicar_estilo()
    dfig = almacen.dir_figuras_paso(PASO)
    cols = ["#257de0", "#00b894", "#e24d8b", "#f2a600", "#7f3fbf", "#666666"]
    eta = cfg["ETA"]

    # 1) Validación
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.3))
    uf = np.linspace(u[0], u[-1], 400)
    for j, r in enumerate(rhos):
        c = cols[j]
        ax[0].plot(uf, eta_lineal(r, uf, eta) / (4 * eta ** 2 * r ** 2), "-", color=c, lw=1.5, label=f"lineal exacta, ρ = {r:g}")
        ax[0].plot(uf, eta_debil(r, uf, eta) / (4 * eta ** 2 * r ** 2), ":", color=c, lw=1.2)
        ax[0].plot(u, eta_rk[j] / (4 * eta ** 2 * r ** 2), "o", color=c, ms=4, mfc="none")
    ax[0].set_yscale("log"); ax[0].set_xlabel("Desajuste del idler u = 2Δ/κ")
    ax[0].set_ylabel("η_FWM / (4η²ρ²)")
    ax[0].set_title("Eficiencia: RK4 (○), lineal exacta (—),\nseñal débil 1/(1+u²) (···)", fontsize=10, loc="left")
    ax[0].legend(fontsize=8, frameon=False)
    r3 = [d["rho"] for d in v3]
    ax[1].plot(r3, [d["corrimiento_bomba_zeta"] for d in v3], "s-", color=cols[0], label="bomba (SPM): ρ")
    ax[1].plot(r3, [d["pico_sonda_zeta"] for d in v3], "o-", color=cols[2], label="sonda (XPM)")
    ax[1].plot(r3, 2 * np.array(r3), "k:", lw=1, label="2ρ")
    ax[1].set_xlabel("Carga de la bomba ρ = 2g|a_p|²/κ"); ax[1].set_ylabel("Corrimiento de la resonancia (unidades de κ/2)")
    ax[1].set_title("XPM: la sonda se corre el doble que la bomba", fontsize=10, loc="left")
    ax[1].legend(fontsize=8, frameon=False)
    rr = np.linspace(0.3, 3.2, 300)
    for j, dmu in enumerate(cfg["V4_DMU"]):
        c = cols[j * 2]
        dk = (dmu - 2 * rr) / 2
        ax[2].plot(rr, -1 + np.sqrt((rr ** 2 - dk ** 2).astype(complex)).real, "-", color=c, lw=1.5,
                   label=f"teoría, d_μ = {dmu:+g} ({'anómala' if dmu > 0 else 'normal'})")
        pts = [d for d in v4 if d["d_mu"] == dmu]
        ax[2].plot([d["rho"] for d in pts], [d["tasa_rk4"] for d in pts], "o", color=c, mfc="none")
    ax[2].axhline(0, color="k", lw=0.8)
    ax[2].set_xlabel("Carga de la bomba ρ"); ax[2].set_ylabel("Tasa de crecimiento de señal+idler (unidades de κ/2)")
    ax[2].set_title("Umbral paramétrico ρ² > 1 + (Δ/κ)²: RK4 (○)", fontsize=10, loc="left")
    ax[2].legend(fontsize=8, frameon=False)
    graficas.guardar_fig(fig, "validacion_tres_modos", dfig)

    # 2) Figura central: ancho de banda frente a dispersión y radio
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
    marc = {18.2372: "o", 50.0: "s", 100.0: "^", 200.0: "D"}
    for clad, c, nom in (("sio2", cols[0], "SiO₂"), ("analito", cols[2], "agua")):
        filas = sorted([t for t in tabla if t["clad"] == clad], key=lambda t: t["W_um"])
        for R, m in marc.items():
            sub = [t for t in filas if t["R_um"] == R]
            ax[0].plot([t["W_um"] for t in sub], [t["dlambda3dB_bajo_nm"] for t in sub], m, color=c, mfc="none", ms=6,
                       label=f"{nom}, R = {R:.4g} µm")
        s100 = [t for t in filas if t["R_um"] == 100.0]
        ax[0].plot([t["W_um"] for t in s100], [t["dlambda3dB_bajo_nm"] for t in s100], "-", color=c, lw=1.2)
        ax[0].plot([t["W_um"] for t in s100], [t["dlambda3dB_kerr_nm"] for t in s100], "--", color=c, lw=1.2,
                   label=f"{nom}, con Kerr ρ = {cfg['RHO_KERR']:g}")
    ax[0].set_xlabel("Ancho de la guía W (µm)"); ax[0].set_ylabel("Semi-ancho de banda de FWM ±Δλ₃dB (nm)")
    ax[0].set_title(f"TE₀, Q_L = {cfg['Q_L']:.3g} (mismo Q en ambos claddings)\nel radio no cambia el ancho en nm (marcadores superpuestos)",
                    fontsize=9.5, loc="left")
    ax[0].legend(fontsize=7, frameon=False, ncol=2)
    for j, (W, d) in enumerate(comp.items()):
        c = cols[j]
        ax[1].plot(d["R_um"], d["eta_mu1_dB"], "-", color=c, lw=1.6, label=f"W = {W} µm, μ = 1")
        ax[1].plot(d["R_um"], d["eta_mu3_dB"], "--", color=c, lw=1.1, label=f"W = {W} µm, μ = 3")
        ax[1].plot(d["R_opt_mu1_um"], d["eta_opt_mu1_dB"], "*", color=c, ms=10)
        pts = [t for t in tabla if t["clad"] == "sio2" and abs(t["W_um"] - float(W)) < 1e-9]
        ax[1].plot([t["R_um"] for t in pts], [t["eta_mu1_Pref_dB"] for t in pts], "o", color=c, mfc="none")
    ax[1].set_xscale("log"); ax[1].set_xlabel("Radio del anillo R (µm)")
    ax[1].set_ylabel("Eficiencia de conversión η_FWM (dB)")
    ax[1].set_title(f"SiO₂, TE₀, P_p = {cfg['P_REF_MW']:g} mW, Q_L = {cfg['Q_L']:.3g}, η = {eta:g}: compromiso radio–umbral–dispersión\n"
                    "(línea: escalado D₂ ∝ 1/R², P_th ∝ R; ○: resonancias de paso10; estrella: óptimo)", fontsize=9.5, loc="left")
    ax[1].legend(fontsize=8, frameon=False)
    graficas.guardar_fig(fig, "ancho_banda_fwm_vs_dispersion_y_radio", dfig)

    # 3) Espectro de conversión
    fig, ax = plt.subplots(figsize=(8, 4.5))
    lp = espectro["lambda_p_nm"]
    for j, r in enumerate(espectro["rho"]):
        c = cols[j]
        ls = np.array(espectro["lambda_s_nm"])
        ax.plot(ls - lp, 10 * np.log10(espectro["eta_lineal"][j]), "-", color=c, lw=1.3)
        ax.plot(ls - lp, 10 * np.log10(espectro["eta_rk4"][j]), "o", color=c, mfc="none",
                label=f"P_p = {cfg['ESPECTRO']['P_MW'][j]:g} mW (ρ = {r:.3f})")
    ax.set_xlabel("Separación señal–bomba λ_s − λ_p (nm)"); ax.set_ylabel("Eficiencia de conversión η_FWM (dB)")
    ax.set_title(f"Anillo SiO₂, TE₀, W = 1.5 µm, R = 100 µm, Q_L = {cfg['Q_L']:.3g}, P_th = {espectro['P_th_mW']:.0f} mW\n"
                 "○: RK4 de tres modos en las resonancias; línea: solución lineal exacta", fontsize=9.5, loc="left")
    ax.legend(fontsize=8, frameon=False)
    graficas.guardar_fig(fig, "espectro_conversion_sio2_W1500_R100", dfig)


if __name__ == "__main__":
    raise SystemExit(main())
