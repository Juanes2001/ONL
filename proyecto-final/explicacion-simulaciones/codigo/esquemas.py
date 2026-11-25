"""Esquemas ilustrativos para la explicación paso a paso de las simulaciones (semanas 1-2).

Genera en ../figuras/:
  flujo_simulacion   — cadena Lumerical FDE -> tablas -> GNLSE -> métricas -> robustez
  arquitecturas      — arquitectura A (SC en óxido + anillo sensor) y B (SC con el analito como cladding)
  spm_chirp          — fase no lineal y chirp de SPM para un pulso sech (por qué se ensancha el espectro)
  diferencial        — idea de canal de señal + canal de referencia (energía -> error de escala)
Ejecutar desde esta carpeta:  python esquemas.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle, Circle

OUT = Path(__file__).resolve().parent.parent / "figuras"
OUT.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.size": 10, "mathtext.fontset": "dejavuserif"})

AZ, NAR, VER, GRI = "#1f5fa8", "#d9822b", "#2a9d6f", "#555555"


def guardar(fig, nombre):
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"{nombre}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)


def caja(ax, x, y, w, h, texto, color, fs=9):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=color, ec="k", lw=0.8, alpha=0.9))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=fs)


def flecha(ax, x0, y0, x1, y1, txt=None, off=(0, 0.12)):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12, lw=1.1))
    if txt:
        ax.text((x0 + x1) / 2 + off[0], (y0 + y1) / 2 + off[1], txt, ha="center", fontsize=7.5,
                color=GRI)


def flujo():
    fig, ax = plt.subplots(figsize=(11, 4.2))
    ax.set_xlim(0, 11); ax.set_ylim(0, 4.2); ax.axis("off")
    c1, c2, c3 = "#dbe8f7", "#fbe6cf", "#d9f0e4"
    caja(ax, 0.1, 2.5, 2.1, 1.4, "Lumerical MODE (FDE)\npaso00, 02, 02b\nsección 400 nm × W\ncladding SiO$_2$ o analito", c1)
    caja(ax, 2.9, 2.5, 2.2, 1.4, "Tablas por (W, n, λ)\n$n_{eff}$, $A_{eff}$, $\\gamma$, $q_{clad}$\n(HDF5 + salida.json)", c1)
    caja(ax, 5.8, 2.5, 2.3, 1.4, "Operadores de la GNLSE\n$\\beta(\\omega)$ por spline\n$\\alpha(\\omega)=\\alpha_0+\\Gamma\\,\\alpha_{agua}$\n$\\gamma$, $\\tau_{sh}$", c2)
    caja(ax, 8.8, 2.5, 2.1, 1.4, "GNLSE (RK4IP)\ncomun/gnlse_v2.py\nvalidada: Dudley 2006,\nRebolledo 2022", c2)
    caja(ax, 8.8, 0.3, 2.1, 1.5, "Espectro $S(\\lambda; z, n, E)$\nbordes −20/−30 dB,\nancho, centroide,\ncociente azul/rojo", c3)
    caja(ax, 5.8, 0.3, 2.3, 1.5, "Sensibilidad\n$S_n=\\partial M/\\partial n$\n(paso07, paso08)", c3)
    caja(ax, 2.9, 0.3, 2.2, 1.5, "Robustez a la energía\n$S_{\\ln E}$, $\\Delta n_{eq}$\ncanal solo / diferencial\n(paso08)", c3)
    caja(ax, 0.1, 0.3, 2.1, 1.5, "Arquitectura A\nanillo add-drop\nsobre el SC\n(paso09)", "#eadcf2")
    flecha(ax, 2.2, 3.2, 2.9, 3.2)
    flecha(ax, 5.1, 3.2, 5.8, 3.2)
    flecha(ax, 8.1, 3.2, 8.8, 3.2)
    flecha(ax, 9.85, 2.5, 9.85, 1.8)
    flecha(ax, 8.8, 1.05, 8.1, 1.05)
    flecha(ax, 5.8, 1.05, 5.1, 1.05)
    flecha(ax, 2.9, 1.05, 2.2, 1.05)
    ax.text(1.15, 2.2, "Lumerical (Windows, v202)", ha="center", fontsize=7.5, color=AZ)
    ax.text(7.0, 2.2, "Python puro (sin Lumerical)", ha="center", fontsize=7.5, color=NAR)
    guardar(fig, "flujo_simulacion")


def guia(ax, x0, y0, L, h, color, etiqueta):
    ax.add_patch(Rectangle((x0, y0), L, h, fc=color, ec="k", lw=0.6))
    ax.text(x0 + L / 2, y0 + h + 0.12, etiqueta, ha="center", fontsize=8)


def pulso_dibujo(ax, x, y, ancho=0.25, alto=0.35, color="r"):
    t = np.linspace(-1, 1, 100)
    ax.plot(x + ancho * t, y + alto / np.cosh(3 * t) ** 2, color=color, lw=1.4)


def espectro_dibujo(ax, x, y, w=0.9, alto=0.4, color=AZ):
    t = np.linspace(-1, 1, 200)
    s = np.clip(1 - t ** 8, 0, None) * (1 + 0.15 * np.cos(14 * t))
    ax.plot(x + w / 2 * t, y + alto * s / s.max(), color=color, lw=1.2)


def arquitecturas():
    fig, axs = plt.subplots(2, 1, figsize=(10, 5.6))
    for ax in axs:
        ax.set_xlim(0, 10); ax.set_ylim(0, 2.6); ax.axis("off")
    # --- A ---
    ax = axs[0]
    ax.text(0, 2.45, "Arquitectura A: generar y sensar por separado", fontsize=11, weight="bold", color=AZ)
    pulso_dibujo(ax, 0.45, 1.05)
    ax.text(0.45, 0.75, "láser fs\n1550 nm", ha="center", fontsize=7.5)
    guia(ax, 0.9, 1.1, 3.6, 0.18, "#bcd3ee", "")
    ax.text(2.7, 0.85, "guía SiN con cladding SiO$_2$\n(W = 1.5 µm, 5 mm): genera el SC", ha="center", va="top", fontsize=8)
    espectro_dibujo(ax, 5.0, 1.45)
    ax.text(5.0, 1.95, "SC fijo", ha="center", fontsize=7.5)
    ax.add_patch(Rectangle((4.5, 1.1), 3.8, 0.18, fc="#bcd3ee", ec="k", lw=0.6))
    ax.add_patch(Circle((6.4, 0.62), 0.38, fc="none", ec="k", lw=5, alpha=0.25))
    ax.add_patch(Circle((6.4, 0.62), 0.6, fc="#d9f0e4", ec="none", alpha=0.6, zorder=0))
    ax.add_patch(Rectangle((4.5, 0.0), 3.8, 0.15, fc="#bcd3ee", ec="k", lw=0.6))
    ax.text(7.2, 0.62, "anillo add-drop\nen el analito\n(R = 18.35 µm)", fontsize=7.5, va="center")
    ax.text(8.45, 1.18, "through", fontsize=7.5, va="center")
    ax.text(8.45, 0.07, "drop", fontsize=7.5, va="center")
    t = np.linspace(-1, 1, 400)
    ax.plot(9.3 + 0.55 * t, 0.15 + 0.5 * np.clip(1 - t ** 8, 0, None) * (np.cos(18 * np.pi * t) ** 40), color=VER, lw=0.8)
    ax.text(9.3, 0.8, "peine de\nresonancias", ha="center", fontsize=7.5)
    # --- B ---
    ax = axs[1]
    ax.text(0, 2.45, "Arquitectura B: el analito ES el cladding de la guía que genera el SC", fontsize=11, weight="bold", color=NAR)
    pulso_dibujo(ax, 0.45, 1.05)
    ax.text(0.45, 0.75, "láser fs\n1 nJ", ha="center", fontsize=7.5)
    ax.add_patch(Rectangle((0.9, 0.85), 5.2, 0.7, fc="#d9f0e4", ec="none", alpha=0.7))
    guia(ax, 0.9, 1.1, 5.2, 0.18, "#fbd9b4", "")
    ax.text(3.5, 1.68, "analito n = 1.33 … 1.37 cubre la guía (W = 1.5 µm, z = 4–6 mm)", ha="center", fontsize=8)
    ax.text(3.5, 0.6, "n cambia $\\beta_2(\\omega)$, $\\gamma$ y la pérdida $\\Gamma\\alpha_{agua}$  →  cambia cómo crece el SC", ha="center", fontsize=8)
    for k, (col, w) in enumerate([("#3b0f70", 1.2), ("#f0c800", 1.0)]):
        espectro_dibujo(ax, 7.4, 1.0, w=w, alto=0.6, color=col)
    ax.text(7.4, 1.75, "n = 1.33 (ancho) vs 1.37 (angosto)", ha="center", fontsize=7.5)
    ax.annotate("", xy=(6.85, 0.95), xytext=(6.65, 0.95), arrowprops=dict(arrowstyle="<-", lw=0.8))
    ax.annotate("", xy=(7.95, 0.95), xytext=(8.15, 0.95), arrowprops=dict(arrowstyle="<-", lw=0.8))
    ax.text(9.0, 1.1, "se mide:\nancho a −20 dB\n(≈ −485 nm/RIU)", fontsize=7.5, va="center")
    guardar(fig, "arquitecturas")


def spm():
    T0 = 100e-15 / 1.763
    t = np.linspace(-4, 4, 2000) * T0
    U2 = 1 / np.cosh(t / T0) ** 2
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    axs[0].plot(t * 1e15, U2, color="k")
    axs[0].set_xlabel("Tiempo $T$ (fs)"); axs[0].set_ylabel("$|U(T)|^2$")
    axs[0].set_title("Pulso sech$^2$, 100 fs FWHM")
    for phi, col in [(2, "#9bbbe0"), (6, AZ), (12, "#0b2f5e")]:
        dw = -phi * np.gradient(U2, t)
        axs[1].plot(t * 1e15, dw / (2 * np.pi) * 1e-12, color=col, label=f"$\\phi_{{max}}$ = {phi} rad")
    axs[1].axhline(0, color="0.6", lw=0.6)
    axs[1].set_xlabel("Tiempo $T$ (fs)"); axs[1].set_ylabel("$\\delta\\omega/2\\pi$ (THz)")
    axs[1].set_title("Chirp de SPM: $\\delta\\omega=-\\partial\\phi_{NL}/\\partial T$")
    axs[1].text(-230, -22, "frente: rojo\n(ω baja)", fontsize=7.5)
    axs[1].text(120, 14, "cola: azul\n(ω sube)", fontsize=7.5)
    axs[1].legend(fontsize=7, loc="lower right")
    # Espectro SPM puro
    N = 2 ** 14
    tt = np.linspace(-40, 40, N) * T0
    U = 1 / np.cosh(tt / T0)
    f = np.fft.fftshift(np.fft.fftfreq(N, tt[1] - tt[0]))
    for phi, col in [(0, "0.6"), (6, AZ), (12, "#0b2f5e")]:
        S = np.abs(np.fft.fftshift(np.fft.fft(U * np.exp(1j * phi * U ** 2)))) ** 2
        axs[2].plot(f * 1e-12, 10 * np.log10(S / S.max() + 1e-12), color=col, label=f"$\\phi_{{max}}$ = {phi} rad")
    axs[2].set_xlim(-60, 60); axs[2].set_ylim(-40, 2)
    axs[2].set_xlabel("$\\nu-\\nu_0$ (THz)"); axs[2].set_ylabel("$S(\\nu)$ (dB)")
    axs[2].set_title("Espectro con SPM pura")
    axs[2].legend(fontsize=7, loc="lower center")
    for a in axs:
        a.grid(alpha=0.3)
    fig.tight_layout()
    guardar(fig, "spm_chirp")


def diferencial():
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    n = np.linspace(1.33, 1.37, 50)
    S, SlnE = -485.0, 15.0  # nm/RIU y nm por unidad de ln E (ilustrativo: 5 % de E ~ 0.03 RIU)
    for e, col, ls in [(-0.05, "#c0392b", "--"), (0, "k", "-"), (0.05, AZ, "--")]:
        M = 760 + S * (n - 1.33) + SlnE * 20 * e
        axs[0].plot(n, M, color=col, ls=ls, label=f"E·(1{e:+.0%})" if e else "E nominal")
    axs[0].set_xlabel("Índice del analito n (RIU)"); axs[0].set_ylabel("Ancho a −20 dB (nm, ilustr.)")
    axs[0].set_title("Canal solo: la energía desplaza la curva\n(±5 % E ≈ offset de 0.03 RIU)")
    axs[0].legend(fontsize=7); axs[0].grid(alpha=0.3)
    dn = n - 1.33
    for e, col, ls in [(-0.05, "#c0392b", "--"), (0, "k", "-"), (0.05, AZ, "--")]:
        axs[1].plot(dn, S * dn * (1 + e), color=col, ls=ls, label=f"E·(1{e:+.0%})" if e else "E nominal")
    axs[1].set_xlabel("$\\Delta n = n - n_{ref}$ (RIU)"); axs[1].set_ylabel("$M_{señal}-M_{ref}$ (nm)")
    axs[1].set_title("Diferencial (referencia de agua pura, mismo pulso):\nsin offset, solo error de escala\n(aquí exagerado a ±5 %; real 0.5–5 %)")
    axs[1].legend(fontsize=7, loc="lower right"); axs[1].grid(alpha=0.3)
    fig.tight_layout()
    guardar(fig, "diferencial")


if __name__ == "__main__":
    flujo(); arquitecturas(); spm(); diferencial()
    print("ok")
