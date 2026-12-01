"""Cifras de la Tarea 3 (comprobación numérica de los cuatro puntos)."""
import sys
import numpy as np
from scipy.optimize import brentq
sys.stdout.reconfigure(encoding="utf-8")
# Punto 1: Saleh 6.3-3
no, ne = 1.544, 1.553; t1 = np.radians(30); ta = np.radians(60)
n = lambda T: 1/np.sqrt(np.cos(T)**2/no**2 + np.sin(T)**2/ne**2)
to = np.arcsin(np.sin(t1)/no)
te = brentq(lambda t: n(ta+t)*np.sin(t) - np.sin(t1), 0, 1)
T = ta+te; Ts = np.arctan(no**2/ne**2*np.tan(T))
print("P1 theta_o, theta_e, Theta=60+theta_e, Theta_s, rayo e desde normal, walk-off (grados):",
      np.degrees([to, te, T, Ts, Ts-ta, T-Ts]), "n(Theta) =", n(T))
te2 = brentq(lambda t: n(ta-t)*np.sin(t) - np.sin(t1), 0, 1); T2 = ta-te2
Ts2 = np.arctan(no**2/ne**2*np.tan(T2))
print("P1 (eje al otro lado) theta_e, Theta=60-theta_e, Theta_s, rayo desde normal:",
      np.degrees([te2, T2, Ts2, ta-Ts2]), n(T2))
# Punto 2: KDP
no, ne, r41 = 1.514, 1.472, 8.77e-12
for E in (1e6, 1e7):
    A = 1/no**2 - 1/ne**2
    th = 0.5*np.arctan(2*r41*E/A)
    M = np.array([[1/no**2, r41*E], [r41*E, 1/ne**2]])
    w = np.linalg.eigvalsh(M)
    print(f"P2 E={E:g} V/m: A={A:.6f}, theta={np.degrees(th):.6f} grados = {th:.4e} rad, r41 E tan(theta)={r41*E*np.tan(th):.4e};",
          "autovalores", w, "formula", 1/ne**2 - r41*E*np.tan(th), 1/no**2 + r41*E*np.tan(th),
          "dn_y', dn_z' =", -0.5*no**3*r41*E*np.tan(th), 0.5*ne**3*r41*E*np.tan(th))
# Punto 3, problema 2 de Boyd
e0 = 8.8541878128e-12; c = 299792458
I = 1/(np.pi*(15e-6)**2); E = np.sqrt(I/(2*2*e0*c)); P2 = e0*4e-11*E**2; P1 = e0*3*E
ea0 = 1.602176634e-19*5.29177210903e-11
print("B2: I, E, P(2w), mu(2w), mu(2w)/ea0, P(w), mu(w), mu(w)/ea0, razon, ea0:",
      I, E, P2, P2/1e28, P2/1e28/ea0, P1, P1/1e28, P1/1e28/ea0, P2/P1, ea0)
# Problema 6 de Boyd: comprobación numérica de d_eff (clase 3m)
rng = np.random.default_rng(0); d22, d31, d33 = rng.normal(size=3)
d = np.array([[0, 0, 0, 0, d31, -d22], [-d22, d22, 0, d31, 0, 0], [d31, d31, d33, 0, 0, 0]])
col = lambda a, b: np.array([a[0]*b[0], a[1]*b[1], a[2]*b[2], a[1]*b[2]+a[2]*b[1], a[0]*b[2]+a[2]*b[0], a[0]*b[1]+a[1]*b[0]])
err = 0
for _ in range(1000):
    th, ph = rng.uniform(0, np.pi), rng.uniform(0, 2*np.pi)
    o = np.array([np.sin(ph), -np.cos(ph), 0]); e = np.array([-np.cos(th)*np.cos(ph), -np.cos(th)*np.sin(ph), np.sin(th)])
    dI = e @ d @ col(o, o) / 1.0            # col(o,o) trae el factor 2 en las mixtas, como (1.5.26)
    dI = e @ d @ np.array([o[0]**2, o[1]**2, o[2]**2, 2*o[1]*o[2], 2*o[0]*o[2], 2*o[0]*o[1]])
    dII = e @ d @ col(e, o)
    err = max(err, abs(dI - (d31*np.sin(th) - d22*np.cos(th)*np.sin(3*ph))), abs(dII - d22*np.cos(th)**2*np.cos(3*ph)))
print("B6: error máx. de (1.5.30a,b) en 1000 direcciones:", err)
# Problema 4: tensor isótropo
dl = np.eye(3); X = (np.einsum('ij,kl->ijkl', dl, dl)+np.einsum('ik,jl->ijkl', dl, dl)+np.einsum('il,jk->ijkl', dl, dl))/3
print("B4: no nulos:", int(np.sum(np.abs(X) > 0)), "| valores distintos:", sorted(set(np.round(X[X > 0], 6))))
