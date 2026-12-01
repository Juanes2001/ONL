"""figuras_teoria.py — figuras ILUSTRATIVAS/ANALITICAS de teoria-y-plan-anillos-no-lineales.tex.
Ninguna es resultado de simulacion. Se corre con el Python de Windows (matplotlib):
    python figuras_teoria.py        -> escribe PNG + PDF en ../figuras/
Convenciones: e^{-i w t}; rho = 2 g |a|^2 / kappa; zeta = 2 delta / kappa; f^2 = P_in/P_th.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch
import matplotlib.dates as mdates
import datetime as dt

AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AQUI, "..", "figuras")
os.makedirs(OUT, exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3, "figure.dpi": 130})
PIE = "Figura ilustrativa/analítica (no es un resultado de simulación)."
AZ, RO, VE, GR, NA = "#143c78", "#aa1e1e", "#2a7f3f", "#666666", "#d97b00"


def guardar(fig, nombre, pie=PIE, y=-0.04):
    fig.text(0.5, y, pie, ha="center", va="top", fontsize=7.5, color=GR, style="italic")
    for ext in ("png", "pdf"):
        fig.savefig(os.path.join(OUT, f"{nombre}.{ext}"), bbox_inches="tight")
    plt.close(fig)


# (a) esquema del anillo add-drop -----------------------------------------------------------
def fig_a():
    fig, ax = plt.subplots(figsize=(6.4, 3.2))
    ax.set_aspect("equal"); ax.axis("off"); ax.grid(False)
    ax.add_patch(Circle((0, 0), 1.0, fill=False, lw=3, color=AZ))
    ax.plot([-2.6, 2.6], [-1.25, -1.25], lw=3, color=RO)   # bus
    ax.plot([-2.6, 2.6], [1.25, 1.25], lw=3, color=VE)     # drop
    ax.annotate("", xy=(-1.2, -1.25), xytext=(-2.6, -1.25), arrowprops=dict(arrowstyle="-|>", color=RO, lw=2))
    ax.annotate("", xy=(2.7, -1.25), xytext=(1.2, -1.25), arrowprops=dict(arrowstyle="-|>", color=RO, lw=2))
    ax.annotate("", xy=(-2.7, 1.25), xytext=(-1.2, 1.25), arrowprops=dict(arrowstyle="-|>", color=VE, lw=2))  # el drop sale hacia atrás
    ax.text(-2.6, -1.6, r"$s_{in}$, $|s_{in}|^2=P_{in}/\hbar\omega$", color=RO, ha="left")
    ax.text(2.7, -1.6, r"$s_{thr}=s_{in}-\sqrt{\kappa_{ex1}}\,a$", color=RO, ha="right")
    ax.text(-2.7, 1.55, r"$s_{drop}=\sqrt{\kappa_{ex2}}\,a$", color=VE, ha="left")
    ax.text(0, 0, r"$a(t)$" "\n" r"$|a|^2$ = fotones" "\n" r"$t_R=n_gL/c$", ha="center", va="center", color=AZ)
    ax.text(-0.55, -1.0, r"$\kappa_{ex1}$", ha="center", color=RO, fontsize=9)
    ax.text(-0.55, 1.0, r"$\kappa_{ex2}$", ha="center", color=VE, fontsize=9)
    ax.text(1.12, 0.0, r"$\kappa_0$ (pérdidas)", rotation=90, va="center", color=AZ, fontsize=9)
    ax.set_xlim(-2.8, 2.9); ax.set_ylim(-1.85, 1.85)
    ax.set_title(r"Anillo add-drop: $\kappa=\kappa_0+\kappa_{ex1}+\kappa_{ex2}=\omega_0/Q_L$", fontsize=10)
    guardar(fig, "fig_a_esquema_anillo")


# (b) resonancias reales frente a equiespaciadas ---------------------------------------------
def fig_b():
    D2 = -955.7e6   # Hz, D2/2pi de W=1.5 um, R=18.2 um, oxido (salida de estimaciones.py)
    kap = 1.03e9    # Hz, kappa/2pi (idem)
    mu = np.arange(-6, 7)
    Dint = 0.5 * D2 * mu ** 2
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.9), gridspec_kw={"width_ratios": [1, 1.15]})
    mf = np.linspace(-6, 6, 200)
    a1.plot(mf, 0.5 * D2 * mf ** 2 / 1e9, color=AZ, lw=1.5, label=r"$D_{int}=\frac{D_2}{2}\mu^2$ (solo $D_2$)")
    a1.plot(mu, Dint / 1e9, "o", color=AZ)
    a1.axhspan(-kap / 2 / 1e9, kap / 2 / 1e9, color=NA, alpha=0.3, label=r"ancho de la resonancia $\kappa/2\pi$ ($\pm\kappa/4\pi$)")
    a1.axhline(0, color="k", lw=0.8)
    a1.set_xlabel(r"índice de modo $\mu$ (adimensional)")
    a1.set_ylabel(r"$D_{int}(\mu)/2\pi$ (GHz)")
    a1.set_title(r"Desviación respecto de la rejilla equiespaciada", fontsize=10)
    a1.legend(fontsize=8, loc="lower center")
    for m in range(-3, 4):
        y = m
        x = np.linspace(-6, 6, 800)
        d = 1 / (1 + (2 * (x - 0.5 * D2 * m ** 2 / 1e9) / (kap / 1e9)) ** 2)
        a2.plot(x, y - 0.8 * d + 0.4, color=AZ)
        a2.plot([0, 0], [y - 0.4, y + 0.4], "--", color=GR, lw=0.8)
    a2.set_yticks(range(-3, 4))
    a2.set_ylabel(r"modo $\mu$ (una resonancia por fila)")
    a2.set_xlabel(r"$(\omega_\mu-\omega_0-D_1\mu)/2\pi$ (GHz)")
    a2.set_title("Resonancias (transmisión) frente a la rejilla ideal (guiones)", fontsize=10)
    fig.suptitle(r"Dispersión normal $D_2<0$; ejemplo $D_2/2\pi=-955.7$ MHz, $\kappa/2\pi=1.03$ GHz (W = 1.5 µm, R = 18.2 µm, óxido)",
                 fontsize=10, y=1.02)
    guardar(fig, "fig_b_resonancias_dispersion")


# (c) cubica de la SPM -----------------------------------------------------------------------
def ramas(zeta, f2):
    # rho^3 - 2 zeta rho^2 + (zeta^2+1) rho - f2 = 0
    r = np.roots([1, -2 * zeta, zeta ** 2 + 1, -f2])
    return np.sort(r[np.abs(r.imag) < 1e-9].real)


def fig_c():
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    cols = [GR, AZ, VE, NA, RO]
    z = np.linspace(-2, 9, 2200)
    for f2, col in zip((0.5, 1.0, 1.54, 3.0, 6.0), cols):
        est, ine = [], []
        for zz in z:
            for r in ramas(zz, f2):
                # d f^2 / d rho = 3 rho^2 - 4 zeta rho + zeta^2 + 1 < 0  -> rama inestable
                d = 3 * r ** 2 - 4 * zz * r + zz ** 2 + 1
                (ine if d < 0 else est).append((zz, r))
        est = np.array(est); ine = np.array(ine)
        ax.plot(est[:, 0], est[:, 1], ".", ms=1.6, color=col)
        ax.plot([], [], "o", ms=5, color=col, label=rf"$f^2={f2:g}$")
        if len(ine):
            ax.plot(ine[:, 0], ine[:, 1], ".", ms=1.6, color=col, alpha=0.35)
    ax.plot([], [], "o", ms=5, color=GR, alpha=0.35, label="rama inestable (tenue)")
    ax.plot([np.sqrt(3)], [2 / np.sqrt(3)], "k*", ms=10, label=r"punto crítico $(\sqrt{3},\,2/\sqrt{3})$")
    ax.set_xlabel(r"desintonía normalizada $\zeta=2(\omega_0-\omega_p)/\kappa$ (adimensional)")
    ax.set_ylabel(r"carga intracavidad $\rho=2g|a|^2/\kappa$ (adimensional)")
    ax.set_title(r"Resonancia Kerr: $\rho\,[1+(\zeta-\rho)^2]=f^2$, $f^2=P_{in}/P_{th}$", fontsize=10)
    ax.legend(fontsize=8)
    ax.set_xlim(-2, 9); ax.set_ylim(0, 7)
    guardar(fig, "fig_c_cubica_spm")


# (d) eficiencia de FWM frente a mu ----------------------------------------------------------
def fig_d():
    fig, ax = plt.subplots(figsize=(6.8, 4.2))
    mu = np.linspace(0, 8, 400)
    mi = np.arange(0, 9)
    for r, col in ((0.05, AZ), (0.5, RO)):
        eta = lambda m: 1 / (1 + (2 * r * m ** 2) ** 2)
        ax.plot(mu, eta(mu), color=col, label=rf"$|D_2|/\kappa={r}$  ($\mu_{{3dB}}={np.sqrt(1/(2*r)):.2f}$)")
        ax.plot(mi, eta(mi), "o", color=col)
    ax.axhline(0.5, color=GR, ls="--", lw=0.8)
    ax.set_yscale("log"); ax.set_ylim(1e-4, 1.3)
    ax.set_xlabel(r"separación de la señal a la bomba $\mu$ (número de resonancias)")
    ax.set_ylabel(r"$\eta_{FWM}/\eta_{FWM}(\Delta=0)=1/[1+(2\Delta/\kappa)^2]$ (adimensional)")
    ax.set_title(r"Ancho de banda de la FWM a baja potencia, $\Delta=D_2\mu^2$", fontsize=10)
    ax.legend(fontsize=8)
    guardar(fig, "fig_d_eficiencia_fwm")


# (e) diagrama de frecuencias de la FWM ------------------------------------------------------
def fig_e():
    fig, ax = plt.subplots(figsize=(8.4, 4.2))
    ax.grid(False)
    ax.set_xlim(-3.6, 3.6); ax.set_ylim(-0.95, 3.6); ax.set_yticks([])
    # posiciones (NO a escala): resonancias frias con D2<0
    # con D2<0: omega_mu = omega0 + D1 mu + (D2/2) mu^2 -> ambas laterales corridas hacia el rojo (menor frecuencia)
    res_i, res_s = -2.0 - 0.35, 2.0 - 0.35
    x = np.linspace(-3.6, 3.6, 1500)
    for c0, nom, col in ((res_i, r"resonancia $\omega_{-\mu}$", VE), (0.0, r"resonancia $\omega_0$", AZ), (res_s, r"resonancia $\omega_\mu$", RO)):
        ax.plot(x, 1.2 / (1 + ((x - c0) / 0.12) ** 2), color=col, lw=1.5)
        ax.text(c0, 1.35, nom, ha="center", color=col, fontsize=8.5)
    ax.plot([-3.6, 3.6], [0, 0], "k", lw=0.8)
    for xx, nom, col in ((0.0, r"$\omega_p$", AZ), (2.0 - 0.35, r"$\omega_s$", RO), (-2.0 + 0.35, r"$\omega_i=2\omega_p-\omega_s$", VE)):
        ax.annotate("", xy=(xx, 0.05), xytext=(xx, -0.45), arrowprops=dict(arrowstyle="-|>", color=col, lw=2))
        ax.text(xx, -0.62, nom, ha="center", color=col, fontsize=9)
    # idler: la linea generada cae a distancia Delta de su resonancia
    ax.annotate("", xy=(res_i, 2.3), xytext=(-2.0 + 0.35, 2.3), arrowprops=dict(arrowstyle="<|-|>", color="k"))
    ax.text((res_i - 2.0 + 0.35) / 2, 2.45, r"$\Delta\simeq D_2\mu^2$ (frío)", ha="center", fontsize=9)
    ax.plot([-2.0 + 0.35] * 2, [0.05, 2.3], ":", color=VE)
    ax.plot([res_i] * 2, [1.25, 2.3], ":", color=VE)
    ax.text(0, 3.2, r"$2\hbar\omega_p\;\to\;\hbar\omega_s+\hbar\omega_i$  (dos fotones de bomba $\to$ señal + idler)",
            ha="center", fontsize=10)
    ax.text(0, 2.85, r"con $D_2<0$ las resonancias laterales quedan por debajo de la rejilla; el idler generado cae fuera de la suya",
            ha="center", fontsize=8.5, color=GR)
    ax.set_xlabel(r"frecuencia (eje horizontal; desplazamientos exagerados, NO a escala)")
    guardar(fig, "fig_e_diagrama_fwm", PIE + " Desplazamientos exagerados.")


# (f) Gantt ----------------------------------------------------------------------------------
def fig_f():
    d = lambda m, dd: dt.date(2026, m, dd)
    tareas = [
        ("Teoría (este PDF) y lecturas FWM/XPM", d(11, 26), d(12, 2), AZ),
        ("Estudio anillo_nl_v1; dispersión ω_μ, D_int", d(11, 26), d(12, 2), AZ),
        ("SPM: cúbica e integración temporal", d(11, 28), d(12, 2), AZ),
        ("XPM (factor 2)", d(12, 3), d(12, 5), NA),
        ("FWM: η frente a μ, P, W, cladding, R", d(12, 3), d(12, 9), NA),
        ("LLE y validaciones; FDE curvo (si hay turno)", d(12, 5), d(12, 9), NA),
        ("Fase 2: oscilación en normal con cruce (Xue 2015)", d(12, 10), d(12, 15), VE),
        ("Figuras finales, informe y diapositivas", d(12, 10), d(12, 17), VE),
    ]
    fig, ax = plt.subplots(figsize=(9.2, 4.0))
    for i, (n, a, b, c) in enumerate(tareas):
        ax.barh(i, (b - a).days + 1, left=mdates.date2num(a), color=c, alpha=0.85, height=0.55)
    ax.set_yticks(range(len(tareas))); ax.set_yticklabels([t[0] for t in tareas], fontsize=8.5)
    ax.invert_yaxis()
    for fecha, nom in ((d(12, 2), "R1"), (d(12, 9), "R2"), (d(12, 17), "R3 (exposición,\nfecha por confirmar)")):
        ax.axvline(mdates.date2num(fecha) + 1, color=RO, ls="--", lw=1.2)
        ax.text(mdates.date2num(fecha) + 1, -0.75, nom, color=RO, ha="center", fontsize=8, va="bottom")
    ax.xaxis_date(); ax.xaxis.set_major_locator(mdates.DayLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d-%m"))
    ax.set_xlim(mdates.date2num(d(11, 26)), mdates.date2num(d(12, 20)))
    ax.set_xlabel("fecha de 2026 (día-mes)")
    plt.setp(ax.get_xticklabels(), rotation=45, fontsize=8)
    ax.set_title("Mapa temporal, 26 nov – 17 dic 2026 (azul: sem. 1; naranja: sem. 2; verde: sem. 3)", fontsize=10, pad=26)
    guardar(fig, "fig_f_gantt", "Plan de trabajo (no es un resultado). Fecha de la exposición POR CONFIRMAR.", y=-0.12)


if __name__ == "__main__":
    for f in (fig_a, fig_b, fig_c, fig_d, fig_e, fig_f):
        f()
    print("figuras escritas en", os.path.abspath(OUT))
