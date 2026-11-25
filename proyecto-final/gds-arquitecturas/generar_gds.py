"""generar_gds.py — GDS conceptuales de las arquitecturas A y B del proyecto final.

A: SC generado bajo óxido (W = 1.5 um, 5 mm) -> anillo add-drop sensor con ventana de analito.
B: un pulso -> divisor -> dos guías iguales de 5 mm (señal: analito; referencia: agua pura).

NO son para fabricar: capas genéricas (sin PDK), puntas de acople y divisor ilustrativos.
Ejecutar con el Python de Windows (klayout):  python.exe -X utf8 generar_gds.py
"""
import math
from pathlib import Path
import klayout.db as kdb

AQUI = Path(__file__).resolve().parent
SIN, V_ANA, V_REF, F_ANA, F_REF, CHIP, TXT = [(1, 0), (2, 0), (3, 0), (10, 0), (11, 0), (99, 0), (100, 0)]
NOMBRES = {SIN: "SiN_400nm", V_ANA: "ventana_analito", V_REF: "ventana_agua_ref",
           F_ANA: "canal_fluido_analito", F_REF: "canal_fluido_agua", CHIP: "chip", TXT: "rotulos"}

# Generador / guías de B (paso07-09)
W_SC, L_SC = 1.5, 5000.0
# Anillo sensor: geometría del FDTD 3D de la tesis (job 3247)
W_R, R, GAP_IN, GAP_DROP = 0.85, 18.2372, 0.500, 0.550
# Ilustrativos (sin simular)
W_PUNTA, L_PUNTA, L_TAPER = 0.30, 200.0, 200.0
R_CURVA, MARGEN_VENT = 50.0, 20.0
L_Y, GAP_Y, L_S, SEP_B = 20.0, 0.30, 400.0, 250.0
SEMI_VENT_B, SEMI_CANAL = 15.0, 50.0


class Dibujo:
    def __init__(self, nombre):
        self.ly = kdb.Layout(); self.ly.dbu = 0.001
        self.c = self.ly.create_cell(nombre)
        self.idx = {}
        for k in NOMBRES:
            self.idx[k] = self.ly.layer(kdb.LayerInfo(k[0], k[1], NOMBRES[k]))
        self.regs = {k: kdb.Region() for k in NOMBRES}

    def poli(self, capa, pts):
        self.regs[capa].insert(kdb.DPolygon([kdb.DPoint(*p) for p in pts]).to_itype(0.001))

    def caja(self, capa, x0, y0, x1, y1):
        self.poli(capa, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])

    def taper(self, x0, x1, y, w0, w1):
        self.poli(SIN, [(x0, y - w0/2), (x1, y - w1/2), (x1, y + w1/2), (x0, y + w0/2)])

    def recta(self, x0, x1, y, w):
        self.taper(x0, x1, y, w, w)

    def camino(self, pts, tang, w):
        izq = [(x - w/2*ty, y + w/2*tx) for (x, y), (tx, ty) in zip(pts, tang)]
        der = [(x + w/2*ty, y - w/2*tx) for (x, y), (tx, ty) in zip(pts, tang)]
        self.poli(SIN, izq + der[::-1])

    def ese(self, x0, y0, L, h, w, n=400):
        t = [i/n for i in range(n + 1)]
        pts = [(x0 + L*u, y0 + h/2*(1 - math.cos(math.pi*u))) for u in t]
        m = [h/2*math.pi/L*math.sin(math.pi*u) for u in t]
        self.camino(pts, [(1/math.hypot(1, s), s/math.hypot(1, s)) for s in m], w)

    def arco(self, xc, yc, r, a0, a1, w, n=400):
        a = [math.radians(a0 + (a1 - a0)*i/n) for i in range(n + 1)]
        s = 1 if a1 > a0 else -1
        self.camino([(xc + r*math.cos(b), yc + r*math.sin(b)) for b in a],
                    [(-s*math.sin(b), s*math.cos(b)) for b in a], w)

    def anillo(self, xc, yc, r, w, n=1024):
        c = lambda q: [(xc + q*math.cos(2*math.pi*i/n), yc + q*math.sin(2*math.pi*i/n)) for i in range(n)]
        e, i_ = (kdb.Region(kdb.DPolygon([kdb.DPoint(*p) for p in c(q)]).to_itype(0.001)) for q in (r + w/2, r - w/2))
        self.regs[SIN].insert(e - i_)

    def texto(self, s, x, y, alto):
        g = kdb.TextGenerator.default_generator()
        reg = g.text(s, 0.001, alto/g.dheight())
        self.regs[TXT].insert(reg.moved(int(x*1000), int(y*1000)))

    def guardar(self, f):
        for k, r in self.regs.items():
            r.merge(); self.c.shapes(self.idx[k]).insert(r)
        self.ly.write(str(f))


def arq_A():
    d = Dibujo("ARQUITECTURA_A")
    x = 0.0
    d.taper(x, x + L_PUNTA, 0, W_PUNTA, W_SC); x += L_PUNTA
    d.recta(x, x + L_SC, 0, W_SC); x += L_SC
    d.taper(x, x + L_TAPER, 0, W_SC, W_R); x += L_TAPER
    xr = x + 300.0                       # centro del anillo
    x_fin = xr + 700.0                   # faceta de salida
    d.recta(x, x_fin - L_PUNTA, 0, W_R)  # bus de entrada -> through
    d.taper(x_fin - L_PUNTA, x_fin, 0, W_R, W_PUNTA)
    yr = -(W_R + GAP_IN + R)
    d.anillo(xr, yr, R, W_R)
    yd = yr - (R + W_R + GAP_DROP)
    x_u = xr - 120.0                     # el drop sale hacia ATRAS y se devuelve
    d.recta(x_u, xr + 60, yd, W_R)
    d.taper(xr + 60, xr + 140, yd, W_R, 0.15)   # puerto add: terminador
    d.arco(x_u, yd - R_CURVA, R_CURVA, 90, 270, W_R)
    d.recta(x_u, x_fin - L_PUNTA, yd - 2*R_CURVA, W_R)
    d.taper(x_fin - L_PUNTA, x_fin, yd - 2*R_CURVA, W_R, W_PUNTA)
    s = R + W_R/2 + MARGEN_VENT
    d.caja(V_ANA, xr - s, yr - s, xr + s, yr + s)
    d.caja(F_ANA, xr - 100, yr - 100 + 40, xr + 100, yr + 100 + 400)
    d.caja(CHIP, 0, -400, x_fin, 500)
    d.texto("A: GENERA BAJO OXIDO, SENSA EN EL ANILLO", 1500, 250, 80)
    d.texto("ENTRADA", 20, 30, 40); d.texto("THROUGH", x_fin - 330, 25, 40)
    d.texto("DROP", x_fin - 220, yd - 2*R_CURVA - 80, 40)
    d.guardar(AQUI/"gds"/"arquitectura_A.gds")
    return d


def arq_B():
    d = Dibujo("ARQUITECTURA_B")
    h = SEP_B/2
    w_sal = 2*W_SC + GAP_Y
    d.taper(0, L_PUNTA, 0, W_PUNTA, W_SC)
    x = L_PUNTA
    d.taper(x, x + L_Y, 0, W_SC, w_sal); x += L_Y     # divisor Y (placeholder sin simular)
    y0 = (W_SC + GAP_Y)/2
    for s in (1, -1):
        d.ese(x, s*y0, L_S, s*(h - y0), W_SC)
    x += L_S
    x_fin = x + L_SC + L_PUNTA
    for s, v, f in ((1, V_ANA, F_ANA), (-1, V_REF, F_REF)):
        d.recta(x, x + L_SC, s*h, W_SC)
        d.taper(x + L_SC, x_fin, s*h, W_SC, W_PUNTA)
        d.caja(v, x, s*h - SEMI_VENT_B, x + L_SC, s*h + SEMI_VENT_B)
        d.caja(f, x - 25, s*h - SEMI_CANAL, x + L_SC + 25, s*h + SEMI_CANAL)
    d.caja(CHIP, 0, -450, x_fin, 500)
    d.texto("B: EL ANALITO CUBRE LA GUIA QUE GENERA EL SC", 1500, 330, 80)
    d.texto("ENTRADA", 20, 30, 40); d.texto("SENAL", x_fin - 250, h + 60, 40)
    d.texto("REFERENCIA", x_fin - 370, -h - 105, 40)
    d.guardar(AQUI/"gds"/"arquitectura_B.gds")
    return d


def revisar(f, esperadas):
    ly = kdb.Layout(); ly.read(str(f)); c = ly.top_cell()
    r = kdb.Region(c.begin_shapes_rec(ly.find_layer(*SIN))).merged()
    bb = c.dbbox()
    print(f"{f.name}: {bb.width():.0f} x {bb.height():.0f} um | piezas SiN {r.count()} (esperadas {esperadas})"
          f" | ancho<120nm: {r.width_check(120).count()} | espacio<120nm: {r.space_check(120).count()}"
          f" | espacio<499nm: {r.space_check(499).count()} <502nm: {r.space_check(502).count()}")
    v = kdb.Region(c.begin_shapes_rec(ly.find_layer(*V_ANA)))
    print("   SiN dentro de ventana de analito: %.1f um2" % ((r & v).area()*1e-6))
    assert r.count() == esperadas


if __name__ == "__main__":
    arq_A(); arq_B()
    revisar(AQUI/"gds"/"arquitectura_A.gds", 3)
    revisar(AQUI/"gds"/"arquitectura_B.gds", 1)
