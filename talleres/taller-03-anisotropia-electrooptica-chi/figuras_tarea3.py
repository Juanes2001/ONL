"""Figuras de la Tarea 3. Uso: python figuras_tarea3.py  (escribe PNG y PDF en figuras/)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import brentq

FIG = Path(__file__).resolve().parent / "figuras"; FIG.mkdir(exist_ok=True)
plt.rcParams.update({"font.family": "serif", "font.size": 10, "axes.grid": True, "grid.alpha": 0.3,
                     "mathtext.fontset": "cm"})

def guardar(fig, nombre):
    fig.savefig(FIG / f"{nombre}.png", dpi=300, bbox_inches="tight"); fig.savefig(FIG / f"{nombre}.pdf", bbox_inches="tight")
    plt.close(fig)

# ───────── Punto 1: doble refracción en cuarzo (Saleh 6.3-3) ─────────
def n_ext(T, no, ne):
    return 1/np.sqrt(np.cos(T)**2/no**2 + np.sin(T)**2/ne**2)

def resolver(no, ne, t1, ta):
    to = np.arcsin(np.sin(t1)/no)
    te = brentq(lambda t: n_ext(ta+t, no, ne)*np.sin(t) - np.sin(t1), 0, 1.2)
    T = ta+te; Ts = np.arctan(no**2/ne**2*np.tan(T))
    return to, te, Ts-ta

t1, ta = np.radians(30), np.radians(60)
fig, ax = plt.subplots(1, 2, figsize=(12.5, 5.2))
# (a) construcción con superficies k; birrefringencia EXAGERADA para que se vea
no_x, ne_x = 1.544, 2.3
to, te, tr = resolver(no_x, ne_x, t1, ta)
a = ax[0]; a.grid(False); a.set_aspect("equal")
eje = np.array([-np.cos(np.radians(30)), np.sin(np.radians(30))])       # (x, z): eje óptico, a 60° de la normal
perp = np.array([eje[1], -eje[0]])
phi = np.linspace(0, 2*np.pi, 721)
a.plot(no_x*np.cos(phi), no_x*np.sin(phi), color="#257de0", lw=1.3, label="superficie $k$ ordinaria (círculo, $n_o$)")
# elipse de la onda e: k = n(Θ) k0, Θ desde el eje: componente a lo largo del eje n cosΘ (semi-eje no... ) -> k_par²/ne² + k_perp²/no² = 1 con n(Θ)
T = phi; ne_T = n_ext(T, no_x, ne_x)
pts = np.outer(ne_T*np.cos(T), eje) + np.outer(ne_T*np.sin(T), perp)
a.plot(pts[:, 0], pts[:, 1], color="#e24d8b", lw=1.3, label="superficie $k$ extraordinaria (elipse)")
a.plot(np.sin(phi), np.cos(phi), color="0.5", lw=1, label="superficie $k$ en el vacío ($n=1$)")
a.axhline(0, color="k", lw=1.2); a.axvline(0, color="k", lw=0.6, ls=":")
kx = np.sin(t1); a.axvline(kx, color="0.3", lw=0.8, ls="--")
a.annotate("", xy=(0, 0), xytext=(-1.6*np.sin(t1), -1.6*np.cos(t1)), arrowprops=dict(arrowstyle="-|>", color="k", lw=1.6))
a.text(-2.6, -0.75, "onda incidente\n$\\theta_1=30^\\circ$", fontsize=9)
ko = no_x*np.array([np.sin(to), np.cos(to)]); ke = n_ext(ta+te, no_x, ne_x)*np.array([np.sin(te), np.cos(te)])
a.annotate("", xy=ko, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#257de0", lw=1.8))
a.annotate("", xy=ke, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#e24d8b", lw=1.8))
S = 1.9*np.array([np.sin(tr), np.cos(tr)])
a.annotate("", xy=S, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="#e24d8b", lw=1.4, ls="--"))
a.text(ko[0]-0.52, ko[1]-0.05, "$\\mathbf{k}_o$", color="#257de0"); a.text(ke[0]+0.05, ke[1]+0.03, "$\\mathbf{k}_e$", color="#e24d8b")
a.text(S[0]-0.75, S[1]-0.05, "rayo $e$ ($\\mathbf{S}_e$)", color="#e24d8b", fontsize=9)
a.plot([-2.6*eje[0], 2.6*eje[0]], [-2.6*eje[1], 2.6*eje[1]], color="#00b894", lw=1.2, ls="-.")
a.text(-2.5, 1.5, "eje óptico\n(a $60^\\circ$ de la normal)", color="#00b894", fontsize=9)
a.text(1.45, -0.2, "vacío", fontsize=9); a.text(1.45, 0.1, "cuarzo", fontsize=9)
a.text(kx+0.03, -1.9, "$k_x=k_o\\sin\\theta_1$\n(se conserva)", fontsize=8.5)
a.set_xlim(-2.7, 2.7); a.set_ylim(-2.1, 2.7)
a.set_xlabel("$k_x/k_o$ (paralelo a la superficie)"); a.set_ylabel("$k_z/k_o$ (normal, hacia el cristal)")
a.set_title("(a) Construcción con superficies $k$ (esquema: $n_e$ exagerado a 2.3)", fontsize=10, loc="left")
a.legend(fontsize=7.5, loc="lower left", frameon=True)
# (b) solución real
no, ne = 1.544, 1.553
to, te, tr = resolver(no, ne, t1, ta)
th = np.radians(np.linspace(18.6, 19.05, 400))
b = ax[1]
b.plot(np.degrees(th), no*np.sin(th), color="#257de0", label="ordinaria: $n_o\\sin\\theta$")
b.plot(np.degrees(th), n_ext(ta+th, no, ne)*np.sin(th), color="#e24d8b", label="extraordinaria: $n(60^\\circ+\\theta)\\sin\\theta$")
b.axhline(0.5, color="k", lw=0.9, ls="--", label="$\\sin\\theta_1=0.5$")
b.plot(np.degrees([to, te]), [0.5, 0.5], "ko", ms=5)
b.annotate(f"$\\theta_o={np.degrees(to):.3f}^\\circ$", (np.degrees(to), 0.5), (np.degrees(to)-0.02, 0.4975), fontsize=9)
b.annotate(f"$\\theta_e={np.degrees(te):.3f}^\\circ$", (np.degrees(te), 0.5), (np.degrees(te)-0.14, 0.5015), fontsize=9)
b.axvline(np.degrees(tr), color="#e24d8b", lw=0.9, ls=":"); b.text(np.degrees(tr)+0.005, 0.5025, f"rayo $e$: {np.degrees(tr):.3f}$^\\circ$", color="#e24d8b", fontsize=9, rotation=90)
b.set_xlabel("Ángulo de refracción $\\theta$ (grados)"); b.set_ylabel("$n\\,\\sin\\theta$ (adimensional)")
b.set_title("(b) Cuarzo real ($n_o=1.544$, $n_e=1.553$): solución de la ley de Snell", fontsize=10, loc="left")
b.legend(fontsize=8.5)
guardar(fig, "punto1_doble_refraccion")

# ───────── Punto 2: KDP con campo en x ─────────
no, ne, r41 = 1.514, 1.472, 8.77e-12
fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.8))
a = ax[0]; a.grid(False); a.set_aspect("equal")
# esquema exagerado: elipse 1 = y²/no² + z²/ne² + 2 c yz
no_x, ne_x, cE = 1.9, 1.2, 0.12
A_, B_ = 1/no_x**2, 1/ne_x**2
tht = 0.5*np.arctan(2*cE/(A_-B_))
ang = np.linspace(0, 2*np.pi, 721)
def elipse(c):
    M = np.array([[A_, c], [c, B_]]); r = 1/np.sqrt(np.einsum("ij,jk,ik->i", np.c_[np.cos(ang), np.sin(ang)], M, np.c_[np.cos(ang), np.sin(ang)]))
    return r*np.cos(ang), r*np.sin(ang)
a.plot(*elipse(0), color="0.5", lw=1.2, ls="--", label="sin campo: $y^2/n_o^2+z^2/n_e^2=1$")
a.plot(*elipse(cE), color="#e24d8b", lw=1.6, label="con $E_x$: término $2r_{41}E\\,yz$")
for v, nom in (((1, 0), "$y$"), ((0, 1), "$z$")):
    a.annotate("", xy=(2.3*v[0], 2.3*v[1]), xytext=(-2.3*v[0], -2.3*v[1]), arrowprops=dict(arrowstyle="-|>", color="k", lw=0.9)); a.text(2.35*v[0]+0.03, 2.35*v[1]+0.03, nom)
for v, nom in (((np.cos(tht), np.sin(tht)), "$y'$"), ((-np.sin(tht), np.cos(tht)), "$z'$")):
    a.annotate("", xy=(2.2*v[0], 2.2*v[1]), xytext=(-2.2*v[0], -2.2*v[1]), arrowprops=dict(arrowstyle="-|>", color="#257de0", lw=1.1)); a.text(2.3*v[0], 2.3*v[1], nom, color="#257de0")
arc = np.linspace(0, tht, 30); a.plot(1.1*np.cos(arc), 1.1*np.sin(arc), color="#257de0", lw=1); a.text(1.2, -0.22, "$\\theta$", color="#257de0")
a.set_xlim(-2.7, 2.7); a.set_ylim(-2.7, 2.7); a.set_xlabel("$y$ (unidades de índice)"); a.set_ylabel("$z$ (unidades de índice)")
a.set_title("(a) Corte $x=0$ del elipsoide de índices\n(esquema: birrefringencia y campo exagerados; $n_o>n_e\\Rightarrow\\theta<0$)", fontsize=10, loc="left")
a.legend(fontsize=8, loc="lower left")
b = ax[1]
E = np.logspace(5, 9.5, 300)
thE = 0.5*np.arctan(2*r41*E/(1/no**2-1/ne**2))
b.loglog(E, np.degrees(np.abs(thE)), color="#257de0", label="$|\\theta|$ exacto: $\\tan2\\theta=2r_{41}E/(n_o^{-2}-n_e^{-2})$")
b.loglog(E, np.degrees(np.abs(r41*E/(1/no**2-1/ne**2))), "k:", label="lineal: $\\theta\\approx r_{41}E/(n_o^{-2}-n_e^{-2})$")
b.set_xlabel("Campo aplicado $E_x$ (V/m)"); b.set_ylabel("$|\\theta|$ (grados)", color="#257de0")
b2 = b.twinx(); b2.grid(False)
b2.loglog(E, 0.5*no**3*np.abs(r41*E*np.tan(thE)), color="#e24d8b", label="$|\\Delta n_{y'}|=\\frac{1}{2}n_o^3\\,r_{41}E\\,|\\tan\\theta|$")
b2.set_ylabel("$|\\Delta n_{y'}|$ (adimensional)", color="#e24d8b")
h1, l1 = b.get_legend_handles_labels(); h2, l2 = b2.get_legend_handles_labels(); b.legend(h1+h2, l1+l2, fontsize=8, loc="upper left")
b.set_title("(b) KDP real ($n_o=1.514$, $n_e=1.472$, $r_{41}=8.77$ pm/V, 546 nm)", fontsize=10, loc="left")
guardar(fig, "punto2_elipsoide_kdp")

# ───────── Punto 3, problema 6: d_eff de la clase 3m ─────────
d22, d31 = 18.0, 11.0     # proustita (Boyd, Tabla 1.5.3): d22 = 18, d15 = d31 = 11 pm/V (Kleinman)
ph = np.radians(np.linspace(0, 360, 721))
fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.3))
for th_g, c in zip((0, 30, 60, 90), ("#257de0", "#00b894", "#f2a600", "#e24d8b")):
    th = np.radians(th_g)
    ax[0].plot(np.degrees(ph), d31*np.sin(th) - d22*np.cos(th)*np.sin(3*ph), color=c, label=f"$\\theta={th_g}^\\circ$")
    ax[1].plot(np.degrees(ph), d22*np.cos(th)**2*np.cos(3*ph), color=c, label=f"$\\theta={th_g}^\\circ$")
ax[0].set_title("Tipo I ($o+o\\to e$): $d_{\\rm eff}=d_{31}\\sin\\theta-d_{22}\\cos\\theta\\sin3\\phi$", fontsize=10, loc="left")
ax[1].set_title("Tipo II ($e+o\\to e$): $d_{\\rm eff}=d_{22}\\cos^2\\theta\\cos3\\phi$", fontsize=10, loc="left")
for a in ax:
    a.set_xlabel("Ángulo azimutal $\\phi$ (grados)"); a.set_ylabel("$d_{\\rm eff}$ (pm/V)"); a.set_xticks(range(0, 361, 60)); a.legend(fontsize=8, ncol=4)
    a.set_ylim(-34, 34)
fig.suptitle("Proustita (clase $3m$): $d_{22}=18$ pm/V, $d_{31}=11$ pm/V", fontsize=10, y=1.0)
guardar(fig, "punto3_deff_3m")

# ───────── Punto 1 (esquema mejorado): superficies k solo en el cuarzo + rayos ─────────
def esquema_punto1(no_x=1.544, ne_x=2.1):
    """Vacío arriba, cuarzo abajo. Coordenadas de dibujo: (x, y) con y = -z (z = normal hacia el cristal)."""
    AZ, RO, VE = "#257de0", "#e24d8b", "#00a383"
    to, te, tr = resolver(no_x, ne_x, t1, ta)
    to_r, te_r, tr_r = resolver(1.544, 1.553, t1, ta)                    # cuarzo real, para el recuadro
    fig, a = plt.subplots(figsize=(8.6, 7.4)); a.grid(False); a.set_aspect("equal")
    a.axhspan(-3.2, 0, color="#eef3fa", zorder=0)
    a.axhline(0, color="k", lw=1.4); a.plot([0, 0], [-3.1, 1.9], color="0.35", lw=0.8, ls=":")
    a.text(-0.04, 1.1, "normal", fontsize=8.5, color="0.35", ha="right")
    # eje óptico: a 60° de la normal, del lado opuesto al de los rayos refractados
    ex = np.array([-np.sin(ta), -np.cos(ta)]); pe = np.array([-ex[1], ex[0]])
    a.plot([0, 3.1*ex[0]], [0, 3.1*ex[1]], color=VE, lw=1.3, ls="-.")
    a.plot([0, 2.3*-ex[0]], [0, 0], alpha=0)
    a.text(3.0*ex[0]-0.05, 3.0*ex[1]+0.22, "eje óptico", color=VE, fontsize=9.5, ha="left")
    # superficies k, solo la mitad que está dentro del cuarzo (y < 0)
    ph = np.linspace(0, 2*np.pi, 1441)
    pc = np.linspace(np.pi, 2*np.pi, 721)
    a.plot(no_x*np.cos(pc), no_x*np.sin(pc), color=AZ, lw=1.5, label="superficie $k$ ordinaria: círculo de radio $n_o$")
    nT = n_ext(ph, no_x, ne_x); P = np.outer(nT*np.cos(ph), ex) + np.outer(nT*np.sin(ph), pe)
    P = P[np.argsort(np.arctan2(P[:, 1], P[:, 0]))]; m = P[:, 1] <= 0
    a.plot(P[m, 0], P[m, 1], color=RO, lw=1.5, label="superficie $k$ extraordinaria: elipse $n(\\Theta)$")
    # conservación de k_x
    kx = np.sin(t1)
    a.plot([kx, kx], [0, -n_ext(ta+te, no_x, ne_x)*np.cos(te)], color="0.3", lw=0.9, ls="--")
    a.annotate("", xy=(kx, 0.10), xytext=(0, 0.10), arrowprops=dict(arrowstyle="<->", color="0.3", lw=0.9))
    a.text(kx+0.06, 0.13, "$k_x=k_o\\sin\\theta_1$ (se conserva)", fontsize=8.5, color="0.3", va="bottom")
    # rayo incidente
    L = 2.1; ini = np.array([-L*np.sin(t1), L*np.cos(t1)])
    a.plot([ini[0], 0], [ini[1], 0], color="k", lw=1.8)
    a.annotate("", xy=0.45*ini, xytext=0.55*ini, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.8))
    a.text(0.5*ini[0]-0.15, 0.5*ini[1]-0.05, "rayo incidente\n(no polarizado)", fontsize=9.5, ha="right", va="top")
    # vectores de onda y rayos refractados
    ko = no_x*np.array([np.sin(to), -np.cos(to)]); ke = n_ext(ta+te, no_x, ne_x)*np.array([np.sin(te), -np.cos(te)])
    so = np.array([np.sin(to), -np.cos(to)]); se = np.array([np.sin(tr), -np.cos(tr)])
    a.plot([0, 3.0*so[0]], [0, 3.0*so[1]], color=AZ, lw=1.1, ls=(0, (5, 3)))
    a.plot([0, 3.0*se[0]], [0, 3.0*se[1]], color=RO, lw=2.0)
    a.annotate("", xy=ko, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=AZ, lw=2.0))
    a.annotate("", xy=ke, xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color=RO, lw=1.3))
    a.plot(*ko, "o", color=AZ, ms=4); a.plot(*ke, "o", color=RO, ms=4)
    a.text(ko[0]+0.10, ko[1]+0.42, "$\\mathbf{k}_o$", color=AZ, fontsize=11, ha="left")
    a.text(ke[0]-0.12, ke[1]+0.35, "$\\mathbf{k}_e$", color=RO, fontsize=11, ha="right")
    a.text(3.0*so[0]+0.10, 3.0*so[1]+0.45, "rayo $o$\n($\\mathbf{S}_o\\parallel\\mathbf{k}_o$)", color=AZ, fontsize=9.5, ha="left")
    a.text(3.0*se[0]-0.15, 3.0*se[1]+0.38, "rayo $e$\n($\\mathbf{S}_e\\perp$ elipse)", color=RO, fontsize=9.5, ha="right")
    # tangente a la elipse en la punta de k_e y normal trasladada (S_e ⟂ superficie k)
    tg = np.array([-se[1], se[0]])
    a.plot([ke[0]-0.45*tg[0], ke[0]+0.45*tg[0]], [ke[1]-0.45*tg[1], ke[1]+0.45*tg[1]], color="0.25", lw=0.9)
    a.annotate("", xy=ke+0.6*se, xytext=ke, arrowprops=dict(arrowstyle="-|>", color=RO, lw=1.0, ls=":"))
    # arcos de ángulos
    def arco(r, a0, a1, c, txt, rt, dt=0.0):
        g = np.linspace(a0, a1, 40); a.plot(r*np.sin(g), -r*np.cos(g), color=c, lw=0.9)
        gm = 0.5*(a0+a1)+dt; a.text(rt*np.sin(gm), -rt*np.cos(gm), txt, color=c, fontsize=10, ha="center", va="center")
    g = np.linspace(0, t1, 30); a.plot(-0.8*np.sin(g), 0.8*np.cos(g), color="k", lw=0.9)
    a.text(-0.95*np.sin(t1/2), 0.95*np.cos(t1/2), "$\\theta_1$", fontsize=10, ha="center", va="center")
    arco(0.62, 0, to, AZ, "$\\theta_o$", 0.62, 0.36)
    arco(1.05, 0, te, RO, "$\\theta_e$", 1.05, -0.26)
    arco(2.3, 0, tr, RO, "$\\theta_s$", 2.3, -0.08)
    g = np.linspace(-ta, 0, 40); a.plot(0.45*np.sin(g), -0.45*np.cos(g), color=VE, lw=0.9)
    a.text(0.62*np.sin(-ta/2), -0.62*np.cos(-ta/2), "$60^\\circ$", color=VE, fontsize=9, ha="center", va="center")
    a.text(2.95, 0.12, "vacío ($n=1$)", fontsize=9.5, ha="right", va="bottom"); a.text(2.95, -0.12, "cuarzo", fontsize=9.5, ha="right", va="top")
    a.text(0.25, 1.9, "Cuarzo real ($n_o=1.544$, $n_e=1.553$), $\\theta_1=30^\\circ$:\n"
           f"$\\theta_o={np.degrees(to_r):.3f}^\\circ$   $\\theta_e={np.degrees(te_r):.3f}^\\circ$   $\\theta_s={np.degrees(tr_r):.3f}^\\circ$",
           fontsize=9, va="top", bbox=dict(boxstyle="round", fc="white", ec="0.6"))
    a.set_xlim(-3.1, 3.1); a.set_ylim(-3.15, 2.0)
    a.set_xlabel("$k_x/k_o$ (paralelo a la superficie)"); a.set_ylabel("$-k_z/k_o$ (normal; el cristal está hacia abajo)")
    a.set_title(f"Doble refracción en el cuarzo: superficies $k$ y rayos\n(esquema: $n_e$ exagerado a {ne_x} para separar las dos ondas)", fontsize=10.5, loc="left")
    a.legend(fontsize=8.5, loc="lower left", framealpha=0.95)
    guardar(fig, "punto1_esquema_rayos")
    return np.degrees([to, te, tr])
print("esquema punto 1 (exagerado): theta_o, theta_e, theta_s =", esquema_punto1())
print("figuras escritas en", FIG)
