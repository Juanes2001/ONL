"""
gnlse_v2.py — GNLSE con dispersión completa β(ω), pérdida α(ω), choque y Raman (RK4IP).

Diferencias con no_lineal.gnlse (que queda intacta para paso06):
  * La dispersión entra como un ARREGLO D(ω) = β(ω) − β0 − β1·ω, por ejemplo construido
    desde la tabla n_eff(λ) del FDE con `operador_desde_neff`, en lugar de Taylor hasta β4.
    Es lo que recomienda Dudley, Genty y Coen, RMP 78, 1135 (2006), sec. IV.A, y lo que
    hacen Wang 2026 y Rebolledo-Salgado 2022 (fichas en proyecto-final/lecturas/).
  * La pérdida α(ω) también es un arreglo (de potencia, 1/m): permite la absorción del agua.
  * Choque con τ_sh arbitrario (por defecto 1/ω0; Dudley ec. 3 da la corrección por A_eff(ω)).
  * Respuesta Raman R(T) = (1 − f_R)δ(T) + f_R·h_R(T), con h_R de Blow y Wood (1989).
    En SiN el caso base es f_R = 0 (fichas del grupo 01); el Raman se usa en la validación
    contra Dudley (sílice, f_R = 0.18).

Ecuación (Dudley 2006, ec. 2; convención de Agrawal, e^{−iωT}):
  ∂A/∂z = −α/2·A + i·F⁻¹[D(ω)Ã] + iγ(1 + iτ_sh ∂_T)[A·((1−f_R)|A|² + f_R·h_R ⊛ |A|²)]

Convención de Fourier (la misma de no_lineal.py): Ã = ifft(A), A = fft(Ã), con
ω = 2π·fftfreq(n, dt) medida desde ω0. Así ∂_T → −iω, el operador lineal es
i·D(ω) − α(ω)/2 y el factor de choque es (1 + τ_sh·ω).

Integrador: RK4IP de Hult, JLT 25, 3770 (2007), ecs. 12a–f, con paso fijo. Hult no trae control
de error (ficha 2007-hult-rk4ip.md), así que la convergencia se comprueba repitiendo con el doble
de pasos (`ver pruebas_gnlse_v2.py`).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.interpolate import CubicSpline

C = 299_792_458.0


# ── Dispersión ──────────────────────────────────────────────────────────────
def operador_desde_betas(omega, betas: dict):
    """D(ω) = Σ_{k≥2} β_k ω^k / k!  (β_k en unidades SI, s^k/m)."""
    D = np.zeros_like(omega, dtype=float)
    for k, bk in betas.items():
        if k >= 2 and bk:
            D += bk * omega ** k / math.factorial(k)
    return D


def operador_desde_neff(omega, lam0_m, lam_tab_m, neff_tab, grado_extrap=4):
    """D(ω) = β(ω) − β0 − β1·ω desde una tabla n_eff(λ) del FDE.

    Dentro del rango de la tabla: spline cúbico de β(ω) = n_eff·ω/c. Fuera: polinomio de
    grado `grado_extrap` ajustado a la tabla (solo para que el operador no explote; la
    ventana espectral debe elegirse para que ahí casi no haya energía).
    Devuelve D(ω) y un dict con β0, β1 y los β_k (2…grado) en ω0, para reportar.
    """
    w0 = 2 * np.pi * C / lam0_m
    w_tab = 2 * np.pi * C / np.asarray(lam_tab_m)
    orden = np.argsort(w_tab)
    w_tab = w_tab[orden]
    beta_tab = np.asarray(neff_tab)[orden] * w_tab / C
    sp = CubicSpline(w_tab, beta_tab)
    b0 = float(sp(w0))
    b1 = float(sp(w0, 1))
    w_abs = w0 + omega
    dentro = (w_abs >= w_tab[0]) & (w_abs <= w_tab[-1])
    beta = np.empty_like(omega, dtype=float)
    beta[dentro] = sp(w_abs[dentro])
    # Extrapolación polinómica en Δω
    coef = np.polyfit(w_tab - w0, beta_tab, grado_extrap)
    beta[~dentro] = np.polyval(coef, omega[~dentro])
    D = beta - b0 - b1 * omega
    betas = {k: float(sp(w0, k)) for k in range(2, 4)}
    return D, {"beta0": b0, "beta1": b1, **{f"beta{k}": v for k, v in betas.items()}}


# ── Raman ───────────────────────────────────────────────────────────────────
def h_raman_blow_wood(T, tau1=12.2e-15, tau2=32e-15):
    """h_R(T) de Blow y Wood (1989), normalizada a ∫h dT = 1, con h = 0 para T < 0."""
    h = np.where(T >= 0,
                 (tau1 ** 2 + tau2 ** 2) / (tau1 * tau2 ** 2)
                 * np.exp(-np.clip(T, 0, None) / tau2) * np.sin(np.clip(T, 0, None) / tau1),
                 0.0)
    dt = T[1] - T[0]
    return h / (h.sum() * dt)


# ── Integrador ──────────────────────────────────────────────────────────────
def gnlse(A0, T, lam0_m, L_m, D_omega, alpha_omega, gamma, tau_sh=None, f_R=0.0,
          h_R=None, n_pasos=4000, n_guardar=100):
    """Integra la GNLSE desde A0(T) [√W] a lo largo de L_m [m].

    D_omega, alpha_omega: arreglos en el orden de fftfreq (o escalares para α).
    h_R: arreglo en la rejilla T (centrada) si f_R > 0.
    Devuelve dict con z [m], A(z,T), Ã(z,ω) y ω.
    """
    n = len(A0)
    dt = T[1] - T[0]
    omega = 2 * np.pi * np.fft.fftfreq(n, dt)
    w0 = 2 * np.pi * C / lam0_m
    if tau_sh is None:
        tau_sh = 1.0 / w0
    alpha_omega = np.broadcast_to(alpha_omega, omega.shape)
    Lop = 1j * D_omega - alpha_omega / 2
    W = 1 + tau_sh * omega
    h = L_m / n_pasos
    eL = np.exp(Lop * h / 2)

    usar_raman = f_R > 0
    if usar_raman:
        if h_R is None:
            h_R = h_raman_blow_wood(T)
        # t = 0 en el índice 0 para la convolución circular
        HR = np.fft.fft(np.fft.ifftshift(h_R)) * dt

    def N(At):
        A = np.fft.fft(At)
        I = np.abs(A) ** 2
        if usar_raman:
            conv = np.fft.ifft(HR * np.fft.fft(I)).real
            P = (1 - f_R) * I + f_R * conv
        else:
            P = I
        return 1j * gamma * W * np.fft.ifft(A * P)

    At = np.fft.ifft(A0.astype(complex))
    cada = max(1, n_pasos // n_guardar)
    zs, Az, Atz = [0.0], [A0.astype(complex)], [At.copy()]
    for paso in range(1, n_pasos + 1):
        AI = eL * At
        k1 = eL * (h * N(At))
        k2 = h * N(AI + k1 / 2)
        k3 = h * N(AI + k2 / 2)
        k4 = h * N(eL * (AI + k3))
        At = eL * (AI + k1 / 6 + k2 / 3 + k3 / 3) + k4 / 6
        if paso % cada == 0 or paso == n_pasos:
            zs.append(paso * h)
            Atz.append(At.copy())
            Az.append(np.fft.fft(At))
    return {"z_m": np.array(zs), "A_zt": np.array(Az), "At_zw": np.array(Atz),
            "omega": omega}


# ── Utilidades ──────────────────────────────────────────────────────────────
def pulso(T, t_fwhm_s, P0, forma="sech"):
    if forma == "sech":
        t0 = t_fwhm_s / 1.7627
        return np.sqrt(P0) / np.cosh(T / t0)
    t0 = t_fwhm_s / (2 * math.sqrt(math.log(2)))      # gaussiano en intensidad
    return np.sqrt(P0) * np.exp(-T ** 2 / (2 * t0 ** 2))


def espectro_lambda(At_w, omega, lam0_m):
    """(λ [nm] ordenado, S en dB normalizado) desde Ã(ω) en orden fftfreq."""
    f0 = C / lam0_m
    f = np.fft.fftshift(omega) / (2 * np.pi)
    S = np.abs(np.fft.fftshift(At_w)) ** 2
    lam = C / (f0 + f) * 1e9
    ok = (f0 + f) > 0
    lam, S = lam[ok], S[ok]
    orden = np.argsort(lam)
    S = S[orden]
    return lam[orden], 10 * np.log10(S / S.max() + 1e-30)


def ancho(lam_nm, S_db, nivel_db=-20.0):
    idx = np.where(S_db >= nivel_db)[0]
    if idx.size == 0:
        return (np.nan, np.nan)
    return float(lam_nm[idx.min()]), float(lam_nm[idx.max()])
