---
titulo: "Frequency combs and coherent dissipative structures in nonlinear optical microresonators"
autores: "Herr, Tikan, Kippenberg"
anio: 2026
revista: "arXiv preprint (revisión, ~70 pp.)"
doi: "—"
arxiv: "2604.05897"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/2604.05897 (fuente LaTeX e-print y versión HTML https://arxiv.org/html/2604.05897 para los números de ecuación)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [LLE, CME, Ikeda, umbral parametrico, MI, DKS, D_int, d2, dispersion normal, switching waves, platicones, numerica]
relevancia_proyecto: alta
---

# Herr, Tikan & Kippenberg 2026 — revisión de referencia: LLE, CME, Ikeda, umbral y estados del microanillo Kerr

## Resumen (3–5 líneas)
Revisión extensa de microcombs: resonancias y dispersión integrada, acoplo entrada-salida (formalismo de Langevin), Hamiltoniano Kerr, biestabilidad, modelos (ecuaciones de modos acoplados CME, LLE, mapa de Ikeda), diagrama de fases de la LLE, inestabilidad modulacional (MI) y umbral paramétrico, estados (Turing, caos, DKS, breathers), técnicas numéricas, dispersión generalizada (HOD, dispersión normal y *switching waves*, dispersión cero), Raman, bombeo pulsado, modos acoplados, efectos térmicos y ruido. Es la mejor fuente única para fijar convenciones de la LLE.

## Pregunta y contexto
Unificar en una notación la física de los resonadores Kerr bombeados en CW, desde la ecuación de un modo hasta las estructuras disipativas, con énfasis en DKS.

## Plataforma / dispositivo
Revisión general (MgF₂, SiO₂, Si₃N₄, etc.). No hay un dispositivo propio.

## Métodos
- Teoría: Langevin para los modos del resonador (sec. "Input-output coupling"), Hamiltoniano Kerr (Ec. 32), CME (Ec. 44, 47), LLE (Ec. 50–54) e Ikeda (Ec. 55–56).
- Numérica (sec. "Numerical techniques"): integración temporal con Runge–Kutta adaptativo de la CME o la LLE en forma normalizada, de forma que la dispersión (incluido el AMX) va en el dominio de frecuencia y el término no lineal en el temporal, conectados por FFT. N = potencia de 2. **De-aliasing** ampliando N "por un factor 2²" al calcular el término no lineal. Ruido cuántico (medio fotón por modo) como semilla. Búsqueda de estados estacionarios por Newton con el Jacobiano. Solvers abiertos citados: pyGLLE, pyLLE, PyCORe.

## Resultados principales
| Magnitud | Valor / expresión | Unidades | Dónde |
|---|---|---|---|
| Umbral de MI normalizado | $f_{th}^2 = 1+(1-\zeta_0)^2$, mínimo $f^2=1$ en $\zeta_0=1$ | — | Ec. 60 |
| Primer par de bandas laterales | $\mu_{th}=\sqrt{2(1+\sqrt{f^2-1})/d_2}=\sqrt{(\kappa/D_2)(1+\sqrt{P_{in}/P_{th}-1})}$ | — | Ec. 60, 62 |
| Umbral paramétrico dimensional | $P_{th}=\frac{\pi}{4}\frac{n_0 V_{eff}}{n_2\eta\lambda Q^2}$ (**así impreso, con $n_0$ a la primera potencia**) | W | Ec. 61 |
| Factor OPO estable / umbral de MI | ≈ 1.54 (atribuido a Matsko et al. 2005) | — | texto tras la Ec. 61 |
| Existencia del DKS | $\zeta_0^{max}=\pi^2 f^2/8$ | — | Ec. 72 |
| Biestabilidad | $\zeta_0>\sqrt3$ | — | tras la Ec. 41 |
| Potencia intracavidad (acoplo crítico, en resonancia) | $P_{cav}=(\mathcal F/\pi)P_{in}$ | W | Ec. 21 |
| Finesse | $\mathcal F = 2\pi\,\mathrm{FSR}/\kappa$ | — | Ec. 19 |

## Ecuaciones clave
Convención: campo $\propto e^{i((\mu+m_0)\phi-\omega_\mu t)}$ (Ec. 10), es decir $e^{-i\omega t}$; $D_2>0$ es dispersión anómala.

- Resonancias y dispersión integrada (Ec. 5, 7):
  $\omega_\mu=\omega_0+D_1\mu+\frac{D_2}{2!}\mu^2+\dots$, $D_{int}(\mu)=\omega_\mu-(\omega_0+\mu D_1)=\sum_{n\ge2}D_n\mu^n/n!$.
- Relación con la guía recta, con $L$ independiente de la frecuencia (Ec. 8–9):
  $D_1=2\pi/(\beta_1L)=2\pi v_g/L$, $D_2=-D_1^2\beta_2/\beta_1=-4\pi^2\beta_2/(\beta_1^3L^2)$. Como $\beta_1=n_g/c$, esto es $D_2=-(c/n_g)D_1^2\beta_2$.
- Amplitud normalizada: $|a_\mu|^2$ es el número de fotones (Ec. 12). $|s_{in}|^2=P_{in}/(\hbar\omega_p)$.
- Acoplo: $\kappa=\kappa_0+\kappa_{ex}$ (Ec. 16), $\eta=\kappa_{ex}/\kappa$, $Q=\omega_0/\kappa$ (Ec. 18), $s_{out}=s_{in}-\sqrt{\kappa_{ex}}\,a_0$ (Ec. 22), $T=1-\frac{4\eta(1-\eta)}{1+[(\omega_0-\omega_p)/(\kappa/2)]^2}$ (Ec. 23). Para add-drop remite a Van (2016).
- Coeficiente Kerr por fotón (Ec. 33): $g_K=\dfrac{\hbar\omega_0^2 c\, n_2}{n_{eff}^2 V_{eff}}$, con $V_{eff}=(\int u^2dV)^2/\int u^4dV$ (Ec. 34) y $V_{eff}=A_{eff}L$. Además $\gamma=\omega_p n_2/(cA_{eff})$ y $n_2=\frac{3}{4n_{eff}^2\varepsilon_0c}\chi^{(3)}$ (Ec. 35).
- Un modo con SPM (Ec. 39): $\dot a_0=-(\kappa/2+i(\omega_0-\omega_p))a_0+ig_K|a_0|^2a_0+\sqrt{\kappa_{ex}}s_{in}$. Su estado estacionario es la cúbica $\rho^3-2\zeta_0\rho^2+(\zeta_0^2+1)\rho=f^2$ (Ec. 41).
- CME normalizada (Ec. 47): $\partial_\tau\psi_\mu=-(1+i\zeta_\mu)\psi_\mu+i\sum_{k,l}\psi_k\psi_l\psi^*_{k+l-\mu}+\delta_{0\mu}f$, con $\zeta_\mu=\frac{2}{\kappa}(\omega_\mu-\omega_p-\mu D_1)=\zeta_0+\frac{d_2\mu^2}{2}$ y **$d_2=2D_2/\kappa$** (Ec. 46, 48).
- **LLE dimensional (Ec. 50):**
  $$\frac{\partial A}{\partial t}=-\Big(\frac{\kappa}{2}+i(\omega_0-\omega_p)\Big)A+i\frac{D_2}{2}\frac{\partial^2A}{\partial\phi^2}+ig_K|A|^2A+\sqrt{\kappa_{ex}}\,s_{in}$$
  con $A=\sum_\mu a_\mu e^{i\mu\phi}$, $\phi=\varphi-D_1t$ y salida $s_{out}=s_{in}-\sqrt{\kappa_{ex}}A(\phi_0,t)$ (Ec. 51).
- **Normalización (Ec. 52):** $\Psi=\sqrt{2g_K/\kappa}\,A$, $\tau=\kappa t/2$, $d_2=2D_2/\kappa$, $\zeta_0=2(\omega_0-\omega_p)/\kappa$, $f=\sqrt{8\eta g_K/\kappa^2}\,s_{in}=\sqrt{P_{in}/P_{th}}$.
- **LLE normalizada (Ec. 53):** $\partial_\tau\Psi=-(1+i\zeta_0)\Psi+i\frac{d_2}{2}\partial_\phi^2\Psi+i|\Psi|^2\Psi+f$. Con $\theta=\phi/\sqrt{|d_2|}$ queda la Ec. 54, en la que el término de dispersión es $i\,\mathrm{sgn}(d_2)/2\,\partial_\theta^2$.
- HOD (sec. "Effects of higher order dispersion"): se añade $i\sum_{j>2}\frac{D_j}{j!}\left(\frac{\partial}{i\partial\phi}\right)^jA$ al lado derecho de la Ec. 50, y en forma normalizada $d_j=D_j\frac{2}{\kappa j!}\left(\frac{\kappa}{2|D_2|}\right)^{j/2}$. **Advertencia de signo:** para $j=2$ esa regla da $-i\frac{D_2}{2}\partial^2_\phi$, opuesto a la Ec. 50, porque $(\partial/i\partial\phi)^2=-\partial_\phi^2$. La forma consistente es $-i\sum_j\frac{D_j}{j!}(-i\partial_\phi)^jA=\mathcal F^{-1}[-iD_{int}(\mu)\hat A_\mu]$, que es la que usa Brasch 2016 (Ec. 1, con el término en el lado izquierdo).
- Mapa de Ikeda (Ec. 55, convención de fibra): $E^{m+1}(t,0)=\sqrt{\Theta_P}E_{in}+\sqrt{1-\Theta_P}e^{i\phi_0}E^m(t,L)$; $\partial_zE=-\frac{\alpha}{2}E-i\frac{\beta_2}{2}\partial_t^2E+i\gamma|E|^2E$, con $\alpha_{loss}=\kappa_0T_R/L$. Solución CW de Airy (Ec. 56): $P=\frac{\Theta_PP_{in}}{(1-C)^2[1+F\sin^2((\phi_0+\gamma LP)/2)]}$, con $C=\sqrt{1-\Theta_P}e^{-\alpha L/2}$ y $F=4C/(1-C)^2$.
- Condiciones de validez de la LLE frente a Ikeda (texto tras la Ec. 56): pérdidas pequeñas por vuelta, $L_{nl}=(\gamma|E|^2)^{-1}\gg L$, $L_d=t_0^2/|\beta_2|\gg L$ y desintonía pequeña, $|2\pi m_0-\phi_0|\ll1$.
- Jacobiano de la MI (Ec. 58–59): $\lambda_\pm(\mu)=-1\pm\sqrt{|\psi_0|^4-(\zeta_\mu-2|\psi_0|^2)^2}$.
- DKS (Ec. 70–77): $B\simeq\sqrt{2\zeta_0}$; $\cos\varphi_0=2B/(\pi f)=\sqrt{8\zeta_0}/(\pi f)$; $\zeta_0^{max}=\pi^2f^2/8$; $\psi_\mu=\mathcal{FT}\{\sqrt{2\zeta_0}\,\mathrm{sech}(\sqrt{\zeta_0\kappa/D_2}\,\phi)\}=\sqrt{D_2/2\kappa}\,\mathrm{sech}(\frac{\pi\mu}{2}\sqrt{D_2/(\zeta_0\kappa)})$; $\Delta t=\frac{1}{D_1}\sqrt{D_2/(\zeta_0\kappa)}$; $\Delta t_{min}=\frac{1}{\pi D_1}\sqrt{\frac{\kappa D_2n_0^2V_{eff}}{\eta P_{in}\omega_0cn_2}}$ (Ec. 78).
- OD por $D_3$ (Ec. 87–89): $\mu_d=-3D_2/D_3-\dots$; *recoil* $\Omega_{DW}=\zeta_0\kappa D_3/(6D_2)$.

## Figuras clave
- Diagrama de fases de la LLE en el plano $|f|^2$–$\zeta_0$: DKS (verde), breather (rojo), Turing (azul claro), caos (azul oscuro); cortes a $|f|^2=36$ ("Phase diagram of the LLE").
- Comparación LLE–Ikeda de la resonancia no lineal: solo Ikeda captura la multiestabilidad ("Nonlinear cavity resonances").
- Lóbulos de ganancia de MI para $f=1.5,4,8$.
- *Phase matching* de FWM en dispersión anómala frente a normal: con dispersión normal no hay excitación suave (figura tomada de Moille 2025).
- *Switching wave* en dispersión normal: espectro de techo plano y NDR con tres parábolas.

## Limitaciones y advertencias de los autores
- La LLE no describe multiestabilidad: hace falta Ikeda cuando la inclinación Kerr supera un FSR (resonadores de fibra) o cuando las condiciones de validez fallan.
- El umbral de la aproximación de bomba no agotada describe el inicio de la MI. El OPO estable requiere ≈1.54× más.
- En dispersión normal la MI solo aparece con bombeo desintonizado al rojo (más potencia, inestable térmicamente). La excitación práctica requiere AMX o *mode splitting*, auto-inyección (SIL) o bombeo pulsado o policromático. Los peines de *switching waves* tienen menos ancho que los DKS, pero más eficiencia de conversión.
- Un acoplador discreto (Ikeda) puede crear bandas de inestabilidad en ambos regímenes de dispersión (cita a Hansson 2015).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **LLE del anillo:** usar las Ec. 50–53. Para add-drop basta con poner $\kappa=\kappa_0+\kappa_{ex1}+\kappa_{ex2}$ y $\eta=\kappa_{ex1}/\kappa$; la revisión no trae add-drop explícito.
- **Convención $d_2=2D_2/\kappa$** (Ec. 48 y 52). Con ella el argumento del sech es $\sqrt{2\zeta_0/d_2}\,\phi=\sqrt{\zeta_0\kappa/D_2}\,\phi$. Herr 2014 usa $d_2=D_2/\kappa$, de ahí el $\sqrt{\zeta_0/d_2}$ que escribe la guía.
- **Umbral:** la Ec. 61 imprime $n_0$, pero derivando de su propio $g_K$ (Ec. 33, con $n_{eff}^2$) y $f^2=1$ sale $P_{th}=\pi n^2V_{eff}/(4\eta\lambda n_2Q^2)$, con $n^2$. Es probablemente una errata. La guía usa la forma con $n^2$, que es la correcta.
- **$D_2=-(c/n_g)D_1^2\beta_2$** (Ec. 9 con $\beta_1=n_g/c$): confirma la guía (Herr 2014 y Brasch escriben "$n$").
- **Dispersión normal:** confirma la idea de la guía de no esperar peines suaves en el anillo de 400 nm. Si se simula, aparecerán *switching waves* o platicones solo con AMX o bombeo pulsado.
- **Numérica:** split-step o RK con dispersión en Fourier ($D_{int}(\mu)$ tabulado desde el FDE) y de-aliasing ×4 en el término no lineal; ruido de medio fotón por modo.

## Frases textuales útiles
- "The undepleted pump approximation used here correctly describes the onset of MI, however, the threshold for stable OPO is higher by a factor of approximately 1.54" (sec. MI and OPO threshold).
- "the normal dispersion precludes such a nonlinear state, preventing the soft excitation of frequency combs in this regime" (pie de la figura de phase matching).
- "While SW combs do generally not achieve the wide spectral span characteristic of DKS, their pump-to-comb conversion efficiency is often much higher" (sec. Normal dispersion).
- "a discrete input-output coupler ... can create instability sidebands in both normal and anomalous dispersion regime" (final de la sec. MI).

## Referencias que vale la pena seguir
- Matsko et al., Phys. Rev. A 71, 033804 (2005), 10.1103/PhysRevA.71.033804: origen del factor 1.54.
- Hansson, Modotto & Wabnitz, Opt. Commun. 312, 134 (2014): CME por FFT.
- Godey et al., Phys. Rev. A 89, 063814 (2014): estabilidad de la LLE anómala y normal.
- Parra-Rivas et al. (2016), "Origin and stability of dark pulses": SW y *snaking* en dispersión normal.
- Lobanov et al., Opt. Express 23, 7713 (2015): platicones.
- Xue et al., Nat. Photon. 9, 594 (2015): peines de pulso oscuro.
- Anderson et al. (2022), *zero-dispersion solitons*.
- Van, *Optical Microring Resonators* (2016): add-drop general.
