---
titulo: "Dissipative Kerr solitons in optical microresonators"
autores: "Kippenberg, Gaeta, Lipson, Gorodetsky"
anio: 2018
revista: "Science 361, eaan8083"
doi: "10.1126/science.aan8083"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://lipson.ee.columbia.edu/sites/default/files/content/docs/eaan8083.full_.pdf (copia publicada alojada en el sitio del grupo de la coautora M. Lipson; no hay versión arXiv)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [DKS, LLE, normalizacion, umbral, V0/Q^2, platicones, dispersion normal, Si3N4, OD, Raman]
relevancia_proyecto: alta
---

# Kippenberg et al. 2018 — revisión de DKS: LLE dimensional y normalizada, dispersión normal y platicones

## Resumen (3–5 líneas)
Revisión en Science de los solitones de Kerr disipativos: formación de peines (primarios, subpeines y caos), transición a DKS al desintonizar al rojo, acceso con efectos térmicos (*power kicking*, sintonía rápida, modulador de banda lateral única), modelado con LLE y CME, plataformas (MgF₂, SiO₂, Si₃N₄, Si), ingeniería de dispersión, ondas dispersivas, Raman (solitón de Stokes), dispersión normal (pulsos oscuros, platicones) y aplicaciones.

## Pregunta y contexto
Estado del arte de los DKS hasta 2018 y su conexión con la LLE.

## Plataforma / dispositivo
General. Ejemplos de dispersión en Si₃N₄ con SiO₂: guías TE de 730 nm × 1200, 1650 y 2000 nm, en las que el ancho abre una ventana anómala en la banda de telecomunicaciones (Fig. 4D); Si₃N₄ con $n\approx2$, gap de ~3 eV y $Q$ intrínseco del material >10⁷ (sec. "Microresonator platforms").

## Métodos
Revisión. Para el modelado, LLE (Ec. 2–3) y CME equivalentes (la CME es "la transformada de Fourier discreta" de la LLE), integradas eficientemente con FFT (ref. 92, Hansson 2014).

## Resultados principales
| Magnitud | Valor / expresión | Dónde |
|---|---|---|
| Condición de umbral | corrimiento Kerr ≈ tasa de decaimiento: $g\cdot\bar n_c\sim\kappa/2$ ($\bar n_c$ = fotones en el modo) | sec. "Physics of Kerr comb formation" |
| Escala del umbral | $\propto V_0/Q^2$ (un láser convencional escala como $\propto V_0/Q$) | misma sección |
| Primer par de bandas | $\mu_i\approx\sqrt{\kappa/D_2}$ | misma sección |
| Fórmula explícita de $P_{th}$ | **no la da** | — |
| Peines de octava con potencias de decenas de mW | citados (Spencer 2018) | sec. "Stably accessing DKS" |

## Ecuaciones clave
- Ec. 1: $\omega_\mu=\omega_0+\sum_jD_j\mu^j/j!$; $D_1/2\pi$ es el FSR; $D_2>0$ es dispersión anómala. Texto: "$D_{int}(\mu)=\omega_\mu-(\omega_0-D_1\mu)$", **errata de signo**: debe ser $\omega_\mu-(\omega_0+D_1\mu)$.
- Coeficiente no lineal: $g=\hbar\omega_0^2cn_2/(n^2V_0)$ ("Kerr frequency shift per photon"; $V_0$ es el volumen no lineal efectivo del modo bombeado).
- **Ec. 2 (LLE dimensional):**
  $$\frac{\partial A}{\partial t}-i\frac{D_2}{2}\frac{\partial^2A}{\partial\phi^2}-ig|A|^2A+\Big(\frac{\kappa}{2}+i\Delta\Big)A=\sqrt{\eta\kappa}\,s$$
  con $P=\hbar\omega_0|s|^2$, $\eta=\kappa_{ex}/\kappa$ (1/2 en acoplo crítico, ≈1 muy sobreacoplado), $\Delta=\omega_0-\omega$ (desintonía de la bomba) y $\phi=\varphi-D_1t$. Los términos con $j>2$ añaden derivadas de orden superior.
- **Ec. 3 (normalizada):** $i\dfrac{\partial\Psi}{\partial\tau}+\dfrac12\dfrac{\partial^2\Psi}{\partial\theta^2}+|\Psi|^2\Psi=\zeta_0\Psi-i\Psi+if$, con $\theta=\phi\sqrt{\kappa/(2D_2)}$, $f=\sqrt{8g\eta P_{in}/(\kappa^2\hbar\omega_0)}$, $\Psi=\sqrt{2g/\kappa}\,A$, $\zeta_0=2\Delta/\kappa$ y $\tau=\kappa t/2$. Es idéntica a Herr 2014 ($\theta=\phi/\sqrt{2d_2}$ con $d_2=D_2/\kappa$).

## Figuras clave
- Fig. 2C: potencia intracavidad frente a $\zeta_0$ (de −1 a 30) con regiones de MI (1), breather (2, amarillo) y DKS estable (3–5, verde); 101 modos (adaptada de Herr 2014).
- Fig. 4A–D: índice del material e índice efectivo; confinamiento fuerte → GVD anómala, confinamiento débil → GVD normal; $D_{int}/2\pi$ medido en Si₃N₄ (GHz frente a 188–198 THz); D (ps/(nm·km)) para 730 nm de espesor con distintos anchos.
- Fig. 5: (A) DKS con dispersión cuadrática pura; (B) radiación de Cherenkov; (C) octava con dos OD en Si₃N₄ de THz; **(D) platicón (pulsos oscuros) en dispersión normal, con $D_{int}<0$ de 0 a −30 GHz en ±80 modos**; (E) solitón Raman.

## Limitaciones y advertencias de los autores
- La LLE debe generalizarse con HOD, Raman y *self-steepening* para DKS muy cortos.
- El solitón exacto sobre fondo CW (sin pérdidas) solo es buena aproximación para $\zeta_0$ grande.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- La LLE dimensional (Ec. 2) coincide con la de la guía, con $\eta\kappa=\kappa_{ex}$ como término de bombeo y $\Delta=\omega_0-\omega_p$. El signo $-i\frac{D_2}{2}\partial^2_\phi$ está en el lado izquierdo, así que en el derecho es $+i\frac{D_2}{2}\partial^2_\phi$, consistente.
- **Pedido "extrae la fórmula del umbral":** esta revisión **no da $P_{th}$ explícito**, solo $g\bar n_c\sim\kappa/2$ y la escala $V_0/Q^2$. La fórmula explícita sale de Herr 2014, Herr–Tikan 2026 (Ec. 61) o Chembo 2016 (Ec. 6).
- **Dispersión normal** (sec. "Normal dispersion solitonic pulses"): con condiciones periódicas los solitones oscuros puros son imposibles y los grises tienen un rango de existencia estrecho. Los platicones (estados ligados de *switching waves*) se excitan con bombeo bicromático o modulado, o con una perturbación local de la dispersión (acoplo de modos). Para el anillo de 400 nm en agua (normal, $Q\sim10^4$) esto refuerza que no se espera un peine sin un mecanismo adicional.

## Frases textuales útiles
- "Unlike conventional lasers in which the threshold scales as ∝ V0/Q, the threshold for parametric oscillation scales with ∝ V0/Q²" (Physics of Kerr comb formation).
- "because of periodic boundary conditions, purely dark solitons with opposite sign of phase on both sides are impossible in microresonators, whereas low-contrast gray solitons have a quite narrow, hardly achievable range of existence" (Normal dispersion solitonic pulses).
- "Platicons represent bound states of opposing switching waves that connect upper and lower branches of bistable resonance" (ídem).

## Referencias que vale la pena seguir
- Matsko et al., PRA 71, 033804 (2005), 10.1103/PhysRevA.71.033804: umbral y difusión de fase.
- Lobanov et al., Opt. Express 23, 7713 (2015), 10.1364/OE.23.007713: platicones con GVD normal.
- Xue et al., Nat. Photon. 9, 594 (2015), 10.1038/nphoton.2015.137: pulsos oscuros en dispersión normal.
- Parra-Rivas et al., PRA 93, 063839 (2016): solitones oscuros en la LLE normal.
- Godey et al., PRA 89, 063814 (2014): estabilidad en dispersión anómala y normal.
- Hansson & Wabnitz, Nanophotonics 5, 231 (2016): modelos y estabilidad.
