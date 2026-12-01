"""estimaciones.py — primeros números del proyecto "fenómenos no lineales dentro de anillos".

Solo aritmética (sin numpy). Fuentes de los datos de entrada:
  beta2, gamma: Hito 1 de seccion_v1 (ESTADO.md §1-bis; guía RECTA, TE0, H = 400 nm, 1550 nm).
  Anillo sensor en agua: FDTD 3D de la tesis (job 3247): R = 18.2372 um, Q_L = 9536, n_g = 2.0389,
      kappa de campo 0.22 / 0.17.
  Anillo en óxido: Q_int = 3.74e5 (tesis, strip 800 nm en SiO2); acoplos SUPUESTOS.
Convención: da/dt = -(kappa/2 + i*delta) a + i g |a|^2 a + sqrt(kappa_ex1) s_in, |a|^2 = fotones,
  g = hbar*w0*gamma*c^2/(n_g^2 L),  P_th = kappa^2 n_g^2 L / (8 eta gamma c^2),  eta = kappa_ex1/kappa,
  D1 = c/(n_g R), D2 = -(c/n_g) D1^2 beta2,  desajuste del idler = D2 mu^2,
  semi-ancho de FWM (eficiencia a la mitad): mu_3dB = sqrt(kappa/(2|D2|)).
"""
import math
c = 299792458.0; lam = 1550e-9; w0 = 2*math.pi*c/lam

def anillo(nombre, R, ng, beta2, gamma, QL, eta):
    L = 2*math.pi*R; tR = ng*L/c; D1 = 2*math.pi/tR; D2 = -(c/ng)*D1**2*beta2
    k = w0/QL; Pth = k**2*ng**2*L/(8*eta*gamma*c**2)
    mu3 = math.sqrt(k/(2*abs(D2))); F = D1/k
    dl = mu3*(D1/2/math.pi)*lam**2/c*1e9
    print(f"{nombre:34s} FSR={D1/2/math.pi/1e12:5.2f} THz  F={F:6.1f}  kappa/2pi={k/2/math.pi/1e9:6.2f} GHz  "
          f"D2/2pi={D2/2/math.pi/1e6:8.1f} MHz  P_th={Pth*1e3:9.1f} mW  P_biest={1.5396*Pth*1e3:9.1f} mW  "
          f"mu_3dB={mu3:5.1f} (+-{dl:5.1f} nm)  eta_FWM(10 mW)={10*math.log10(4*eta**2*(10e-3/Pth)**2):6.1f} dB")

# Anillo sensor de la tesis en agua (gamma y beta2 de W = 1.0 um en agua: aproximación para W = 0.85)
tR = 2.0389*2*math.pi*18.2372e-6/c; k = w0/9536
anillo("sensor agua R18 (tesis, add-drop)", 18.2372e-6, 2.0389, 893e-27, 1.40, 9536, 0.22**2/tR/k)
for W, b2, g in ((1.0, 1027e-27, 1.25), (1.5, 593e-27, 1.05), (2.2, 512e-27, 0.78)):
    for R in (18.2372e-6, 100e-6):
        # óxido, Q_int = 3.74e5; all-pass crítico: Q_L = Q_int/2, eta = 0.5
        anillo(f"oxido W{W} R{R*1e6:.0f} all-pass critico", R, 2.0, b2, g, 3.74e5/2, 0.5)
anillo("oxido W1.5 R100 add-drop simetrico", 100e-6, 2.0, 593e-27, 1.05, 3.74e5/2, 0.25)
anillo("agua  W1.5 R100 Q_L=1e4 (eta 0.5)", 100e-6, 2.0, 477e-27, 1.14, 1e4, 0.5)
