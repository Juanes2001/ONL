"""Figuras explicativas leídas DESDE los GDS (no redibujadas). Python de Windows."""
from pathlib import Path
import klayout.db as kdb
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle

AQUI = Path(__file__).resolve().parent
TINTA, GRIS = "#191919", "#666666"
EST = {(2, 0): ("#f47230", .35, "Ventana con analito (n = 1.33–1.37)"),
       (3, 0): ("#00b894", .35, "Ventana con agua pura (referencia)"),
       (1, 0): ("#257de0", 1, "Núcleo de Si₃N₄ (400 nm)")}
plt.rcParams.update({"font.family": "sans-serif", "font.size": 9, "text.color": TINTA,
                     "axes.edgecolor": "#bbbbbb", "axes.labelcolor": GRIS, "xtick.color": GRIS, "ytick.color": GRIS})


def leer(f):
    ly = kdb.Layout(); ly.read(str(f)); c = ly.top_cell(); out = {}
    for k in EST:
        i = ly.find_layer(*k)
        out[k] = [] if i is None else [[(p.x*.001, p.y*.001) for p in q.each_point_hull()]
                  for q in kdb.Region(c.begin_shapes_rec(i)).merged().decompose_trapezoids_to_region().each()]
    return out


def pinta(ax, g, xl, yl, escala=True, grueso=0):
    ax.set_facecolor("#f1f1f1")
    for k, (col, al, _) in EST.items():
        for p in g[k]:
            xs = [a for a, _ in p]; ys = [b for _, b in p]
            if max(xs) < xl[0] or min(xs) > xl[1] or max(ys) < yl[0] or min(ys) > yl[1]: continue
            ax.add_patch(Polygon(p, closed=True, fc=col, alpha=al, ec=col if (k == (1, 0)) else "none",
                                 lw=max(grueso, .4) if k == (1, 0) else 0))
    ax.set_xlim(xl); ax.set_ylim(yl)
    if escala: ax.set_aspect("equal")
    ax.set_xlabel("x (µm)"); ax.set_ylabel("y (µm)")


def nota(ax, s, xy, xt, ha="center"):
    ax.annotate(s, xy, xt, ha=ha, va="center", fontsize=8.5,
                arrowprops=dict(arrowstyle="-", color=GRIS, lw=.8),
                bbox=dict(fc="white", ec="none", alpha=.85, pad=1.5))


def corte(ax, w, arriba, col, titulo):
    ax.add_patch(Rectangle((-2.5, -1.5), 5, 1.5, fc="#d9d9d9", ec="none"))
    ax.add_patch(Rectangle((-2.5, 0), 5, 1.9, fc=col, alpha=.35 if col != "#d9d9d9" else 1, ec="none"))
    ax.add_patch(Rectangle((-w/2, 0), w, .4, fc="#257de0", ec="none"))
    ax.text(0, -.8, "SiO₂ (BOX)", ha="center", fontsize=8.5)
    ax.text(0, 1.2, arriba, ha="center", fontsize=8.5)
    ax.set_xlim(-2.5, 2.5); ax.set_ylim(-1.5, 1.9); ax.set_aspect("equal")
    ax.set_title(titulo, fontsize=9.5, loc="left"); ax.set_xlabel("ancho (µm)"); ax.set_ylabel("alto (µm)")


def leyenda(fig, ks, y):
    fig.legend([Rectangle((0, 0), 1, 1, fc=EST[k][0], alpha=EST[k][1]) for k in ks] + [Rectangle((0, 0), 1, 1, fc="#f1f1f1", ec="#bbbbbb")],
               [EST[k][2] for k in ks] + ["Cubierto por SiO₂"], loc="upper center", ncol=4, frameon=False, fontsize=9, bbox_to_anchor=(.5, y))


def sale(fig, n):
    for e in ("png", "pdf"): fig.savefig(AQUI/"figuras"/f"{n}.{e}", dpi=170, bbox_inches="tight", facecolor="white")


def fig_A():
    g = leer(AQUI/"gds"/"arquitectura_A.gds")
    f = plt.figure(figsize=(12, 9)); gs = f.add_gridspec(2, 3, height_ratios=[1, 1.25], hspace=.12, wspace=.35, width_ratios=[1.5, 1, 1])
    f.suptitle("Arquitectura A: el SC nace bajo óxido y el anillo sensa", fontsize=14, weight="bold", y=.975); leyenda(f, [(1, 0), (2, 0)], .945)
    a = f.add_subplot(gs[0, :]); pinta(a, g, (-80, 6480), (-230, 110), False, 1.6)
    a.set_title("Chip completo (el eje y está ampliado; las guías se engrosaron para verlas)", fontsize=9.5, loc="left")
    nota(a, "Entrada\npulso 100 fs, 1 nJ", (30, 0), (400, 70)); nota(a, "Generador de SC: W = 1.5 µm, 5 mm, TODO bajo óxido", (2700, 0), (2700, 55))
    nota(a, "Anillo con analito", (5690, -30), (5100, -55)); nota(a, "Through", (6370, 0), (6200, 60)); nota(a, "Drop (sale hacia atrás y se devuelve)", (6100, -140), (5500, -195))
    b = f.add_subplot(gs[1, 0]); pinta(b, g, (5515, 5860), (-160, 60)); b.set_title("Zona del anillo (a escala)", fontsize=9.5, loc="left")
    nota(b, "bus de entrada, 0.85 µm", (5560, 0), (5600, 32)); nota(b, "ventana: solo aquí\ntoca el analito", (5730, -55), (5795, -90)); nota(b, "curva R = 50 µm", (5535, -62), (5600, -105))
    nota(b, "puerto add (terminado)", (5820, -39.2), (5795, 28))
    c = f.add_subplot(gs[1, 1]); pinta(c, g, (5696, 5704), (-5, 3)); c.set_title("Acople de entrada", fontsize=9.5, loc="left")
    c.text(5700, -.675, "espacio 500 nm", ha="center", va="center", fontsize=8.5); c.text(5700, 0, "bus", color="white", ha="center", va="center"); c.text(5700, -1.35, "anillo", color="white", ha="center", va="center")
    d = f.add_subplot(gs[1, 2]); corte(d, .85, "analito", "#f47230", "Corte en el anillo")
    sale(f, "arquitectura_A")


def fig_B():
    g = leer(AQUI/"gds"/"arquitectura_B.gds")
    f = plt.figure(figsize=(12, 9)); gs = f.add_gridspec(2, 3, height_ratios=[1, 1.25], hspace=.12, wspace=.35, width_ratios=[1.5, 1, 1])
    f.suptitle("Arquitectura B: el SC nace tocando el analito", fontsize=14, weight="bold", y=.975); leyenda(f, [(1, 0), (2, 0), (3, 0)], .945)
    a = f.add_subplot(gs[0, :]); pinta(a, g, (-80, 5900), (-230, 230), False, 1.6)
    a.set_title("Chip completo (el eje y está ampliado; las guías se engrosaron para verlas)", fontsize=9.5, loc="left")
    nota(a, "Entrada\npulso 100 fs, 2 nJ", (30, 0), (290, 190)); nota(a, "Divisor: mismo pulso, 1 nJ por brazo", (230, 0), (1300, 0))
    nota(a, "Señal: W = 1.5 µm, 5 mm dentro del analito", (3000, 125), (3000, 185)); nota(a, "Referencia: guía idéntica, 5 mm en agua pura", (3000, -125), (3000, -185))
    b = f.add_subplot(gs[1, 0]); pinta(b, g, (150, 760), (-190, 190), True, .8); b.set_title("Divisor y comienzo de las ventanas (a escala)", fontsize=9.5, loc="left")
    nota(b, "brazos bajo óxido\n(0.4 mm)", (420, 60), (330, 140)); nota(b, "empieza el\nanalito", (622, 112), (690, 60)); nota(b, "empieza el\nagua pura", (622, -112), (690, -60))
    c = f.add_subplot(gs[1, 1]); corte(c, 1.5, "analito", "#f47230", "Corte en la guía de señal")
    d = f.add_subplot(gs[1, 2]); corte(d, 1.5, "agua pura", "#00b894", "Corte en la referencia")
    sale(f, "arquitectura_B")


fig_A(); fig_B(); print("ok")
