---
titulo: "Photonic chip–based optical frequency comb using soliton Cherenkov radiation"
autores: "Brasch, Geiselmann, Herr, Lihachev, Pfeiffer, Gorodetsky, Kippenberg"
anio: 2016
revista: "Science 351, 357–360"
doi: "10.1126/science.aad4811"
arxiv: "1410.8598"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/1410.8598 (fuente LaTeX e-print)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [DKS, Si3N4, Cherenkov, onda dispersiva, D2, D3, D4, LLE generalizada, self-steepening, coherencia]
relevancia_proyecto: media
---

# Brasch et al. 2016 — DKS + radiación de Cherenkov en Si₃N₄ de 800 nm: 2/3 de octava coherente

## Resumen (3–5 líneas)
Anillos de Si₃N₄ de 800 nm de espesor y 238 µm de diámetro embebidos en SiO₂, con dispersión anómala en 1.5 µm (modo TM₁₁). Bombeados a ~2 W, generan un solitón único cuyo espectro cubre 150–225 THz (2/3 de octava) gracias a la onda dispersiva (Cherenkov) cerca de 155 THz. Se verifica la coherencia (batido de repetición a 189.2 GHz y heterodinos a 1907 nm y 1552 nm) y se modela con una LLE generalizada con $D_j$ y *self-steepening*.

## Pregunta y contexto
Ampliar de forma coherente el ancho de un peine de solitón en chip mediante radiación de Cherenkov, en lugar de ensanchamiento externo.

## Plataforma / dispositivo
| Parámetro | Valor | Dónde |
|---|---|---|
| Núcleo | Si₃N₄ LPCVD casi estequiométrico, **800 nm de espesor** | Methods |
| Cladding | 4 µm de SiO₂ térmico abajo, 3 µm de SiO₂ CVD arriba | Methods |
| Anillo | diámetro **238 µm** | texto |
| Ancho de guía | **no se da en el texto arXiv** (solo SEM en la Fig. 1) | — |
| Modo | TM₁₁ | texto |
| FSR | 189.2 GHz (medido 189.179658 GHz bloqueado) | texto, Methods |
| $\kappa/2\pi$ | ~300 MHz (promedio de la familia, 1510–1580 nm) | Methods |
| $Q$ (simulación) | $Q_{int}=1.5\times10^6$, $Q_{ext}=8\times10^5$ (→ $Q_L\approx5.2\times10^5$) | Methods |
| Pérdida de acoplo | ~3 dB por faceta | Methods |
| Bomba | ~1560 nm (192.2 THz) | texto |

## Métodos
- Dispersión medida con espectroscopía de diodo asistida por peine de fibra (~80 resonancias) y simulada por FEM 2D axisimétrico (COMSOL) con índice medido de las películas.
- Umbral: barrido con FBG que filtra la bomba; se repite en ambos sentidos del chip.
- Simulación: LLE generalizada (Ec. 1) / CME.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| $D_2/2\pi$ medido | 2.4 ± 0.1 | MHz | texto, SI Fig. 6 |
| $D_2/2\pi$ FEM | 2.6 | MHz | texto |
| Parámetros de simulación (Fig. 2a) | $D_2/2\pi=2.2$ MHz, $D_3/2\pi=25$ kHz, $D_4/2\pi=-300$ Hz, $\zeta=12$, $P_{pump}=1$ W | — | Methods |
| Umbral paramétrico medido | 300 | mW (en la guía) | Methods |
| Potencia para solitones | ~500 mW (escalones); ~2 W (espectro de la Fig. 2a) | W | texto |
| Ancho a −3 dB del sech² | 10.8 → pulsos de 29 fs (~6 ciclos) | THz | texto |
| Extensión total | 150–225 (2/3 de octava) | THz | texto |
| OD (Cherenkov) | ~155 | THz | Fig. 2a |
| Batido de repetición | SNR 40 dB en 100 kHz (RBW 1 kHz) | — | texto |

## Ecuaciones clave
- Expansión: $\omega_\mu=\omega_0+\sum_jD_j\mu^j/j!$, con **$D_2=-\frac{c}{n}D_1^2\beta_2$** (texto). Aquí "$n$" no se precisa; la forma rigurosa usa $n_g$ (Herr, Tikan & Kippenberg 2026, Ec. 9).
- **Ec. 1 (LLE generalizada):**
  $$\frac{\partial A}{\partial t}+i\sum_{j\ge2}\frac{D_j}{j!}\Big(\frac{\partial}{i\,\partial\phi}\Big)^jA-ig\Big(1+\frac{iD_1}{\omega_0}\frac{\partial}{\partial\phi}\Big)|A|^2A=-\Big(\frac{\kappa}{2}+i(\omega_0-\omega_p)\Big)A+\sqrt{\frac{\kappa\eta P_{in}}{\hbar\omega_0}}$$
  con $g=\hbar\omega_0^2cn_2/(n^2V_{eff})$, $V_{eff}=A_{eff}L$ y $P_{in}$ en la guía bus. El término $(1+\frac{iD_1}{\omega_0}\partial_\phi)$ es el *self-steepening*. Para $j=2$ el término del lado izquierdo es $-i\frac{D_2}{2}\partial^2_\phi$, consistente con Herr 2014.
- Ec. 2: $A(\phi)\approx A_{cw}+A_1\sum_j\mathrm{sech}(\sqrt{2(\omega_0-\omega_p)/D_2}\,(\phi-\phi_j))e^{i\psi_0}$.
- Duración mínima: $\Delta t_{3dB}\approx2\sqrt{-\beta_2/(\gamma\mathcal FP_{in})}$, con $\gamma=\omega n_2/(cA_{eff})$.
- Criterio de umbral (biestabilidad): $\gamma\mathcal FP_{thres}\,c/(n\pi)\approx\kappa/2$.
- ZDP: $\mu_{ZDP}=-D_2/D_3$. Cero de $D_{int}$ (OD): $\mu=-3D_2/D_3$ (Fig. 1e). Con $D_4$: $\mu_{DW}=-\frac{2D_3}{D_4}\pm\sqrt{(2D_3/D_4)^2-12D_2/D_4}$.

## Figuras clave
- Fig. 1e: esquema de $D_{int}(\mu)$ con región anómala finita, ZDP y cruce por cero (OD) con *recoil*.
- Fig. 2a: espectro de un solitón (150–225 THz) con OD en ~155 THz y envolvente simulada; 2b: $D_{int}$ FEM frente a ~80 resonancias medidas; 2c–e: batidos.
- SI Fig. 6: ajuste cuadrático de $D_{int}$ que da 2.4 MHz; $\kappa/2\pi$ por resonancia.

## Limitaciones y advertencias de los autores
Cruces evitados débiles (no impiden el solitón). El estado de alto ruido (sintonía continua) tiene un ancho parecido pero no es coherente.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Corrección a la guía:** la guía dice "datos de $D_2$, $D_3$, $D_4$ medidos". Solo $D_2$ es medido (2.4 MHz). $D_3=25$ kHz y $D_4=-300$ Hz son **parámetros de simulación** derivados del FEM, y el $D_2$ simulado es 2.2 MHz.
- Requiere 800 nm de espesor para la dispersión anómala, lo que confirma que la guía de 400 nm no da DKS a 1550 nm.
- La Ec. 1 es un buen modelo para la LLE propia si se quiere *self-steepening*. El criterio de umbral $\gamma\mathcal FPc/(n\pi)=\kappa/2$, con $\mathcal F=D_1/\kappa$ y $D_1=2\pi c/(nL)$, se reduce a $P=n^2\kappa^2L/(4\gamma c^2)$, que es la fórmula de la guía con $\eta=1/2$ (derivación propia).
- El umbral de 300 mW con $Q_L\sim5\times10^5$ sirve como punto de calibración del escalado $1/Q^2$.

## Frases textuales útiles
- "The experimentally determined value $D_2/2\pi$ = 2.4 ± 0.1 MHz is in close agreement with the value of $D_2/2\pi$ = 2.6 MHz obtained by finite element modeling" (texto).
- "The measured threshold is $P_{thres}$ = 300 mW in the waveguide. The coupling loss per chip facet is approximately 3 dB" (Methods).

## Referencias que vale la pena seguir
- Herr et al., PRL 113, 123901 (2014): espectro de modos y AMX.
- Akhmediev & Karlsson, PRA 51, 2602 (1995): radiación de Cherenkov.
- Lamont, Okawachi & Gaeta, Opt. Lett. 38, 3478 (2013): LLE con términos de orden superior.
- Jang et al., Opt. Lett. 39, 5503 (2014): OD de solitones de cavidad.
