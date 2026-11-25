---
titulo: "Dynamics of microresonator frequency comb generation: models and stability"
autores: "Hansson, Wabnitz"
anio: 2016
revista: "Nanophotonics 5, 231–243"
doi: "10.1515/nanoph-2016-0012"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://research.chalmers.se/publication/240354/file/240354_Fulltext.pdf (versión publicada, CC BY-NC-ND 3.0, repositorio de Chalmers; la web de De Gruyter bloqueó la descarga automática)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [Ikeda, LLE, mean-field, validez, CME, MI, period doubling, P2-MI, multiestabilidad, silicio TPA, FCA, dispersion normal]
relevancia_proyecto: alta
---

# Hansson & Wabnitz 2016 — LLE frente a mapa de Ikeda: derivación, validez e inestabilidades del contorno

## Resumen (3–5 líneas)
Revisión de los modelos de peines: mapa de Ikeda (contorno + NLSE), aproximación de campo medio que lleva a la LLE, CME, extensión a silicio (TPA, FCA, FCD, con una ecuación lenta para los portadores), biestabilidad y multiestabilidad, MI de cavidad (también en dispersión normal gracias a la desintonía) e inestabilidades del contorno (period doubling, P2-MI) que solo captura Ikeda. Cierra con los solitones de cavidad (expresión aproximada) y los "super cavity solitons".

## Pregunta y contexto
¿Qué modelo usar y cuándo? ¿Qué inestabilidades explican la formación de peines?

## Plataforma / dispositivo
Ejemplos numéricos: (Figs. 1 y 3) **microanillo de Si₃N₄ de 200 GHz de FSR**, $\alpha=\theta=0.0025$, $\beta_2=-3$ ps²/km, $\gamma=0.22$ W⁻¹m⁻¹, $L=270\pi$ µm, $\delta_0=0.012$, $P_{in}=200$ mW; (Fig. 2) anillo de fibra con $\alpha=\theta=0.13$, $\beta_2=-20$ ps²/km, $\gamma=1.8$ W⁻¹km⁻¹, $L=380$ m, $\delta_0=0$.

## Métodos
Derivación analítica (Ikeda → LLE), análisis de estabilidad lineal (Ec. 13), modelo truncado de tres ondas, Floquet numérico para el mapa (Ec. 14), split-step para la LLE con pasos mayores que $t_R$ y CME por FFT.

## Resultados principales
| Magnitud | Valor / afirmación | Dónde |
|---|---|---|
| Condiciones de campo medio | desintonía pequeña (campo casi resonante) **y** longitudes de dispersión y no lineal promediadas $\gg L$; términos de la Ec. 3 pequeños; $\sqrt{1-\theta}e^{-i\delta_0}\approx1-\theta/2-i\delta_0$ | sec. 3 |
| Criterio numérico de finesse | **no se da** (solo cualitativo) | — |
| Biestabilidad | $\delta_0>\sqrt3\,\alpha$ | sec. 6 |
| Ikeda frente a LLE (CW) | Ec. 12 se reduce a Ec. 11 si $\phi\ll1$; a potencia alta la intracavidad crece linealmente con la bomba (la LLE da una dependencia cúbica, que es un artefacto) | sec. 6 |
| MI de cavidad | puede estar en fase también con **dispersión normal** gracias a la desintonía; valores propios reales (patrones estacionarios) | sec. 7 |
| P2-MI (period doubling) | anti-resonancia, $\phi$ múltiplo impar de π; **"most easily observed for normal dispersion resonators"**, donde suele ser la de menor umbral si la desintonía no favorece la CW-MI | sec. 8 |
| Excitación dura | común en dispersión normal; los peines aparecen por cruces de modos | sec. 6 |

## Ecuaciones clave
Convención de fibra ($\beta_2<0$ anómala).
- Ec. 1–2 (Ikeda): $E_{m+1}(0,\tau)=\sqrt\theta E_{in}+\sqrt{1-\theta}e^{i\phi_0}E_m(L,\tau)$, con $\phi_0=2\pi l-\delta_0$; $\partial_zE_m=-\frac{\alpha_i}{2}E_m-i\frac{\beta_2}{2}\partial^2_\tau E_m+i\gamma|E_m|^2E_m$, con $\gamma=\omega_0n_2/(cA_{eff})$.
- Ec. 3: $E_m(L)-E_m(0)=-\frac{\alpha_iL}{2}E_m-i\frac{\beta_2L}{2}\partial^2_\tau E_m+i\gamma L|E_m|^2E_m$ (campo medio).
- **Ec. 5 (LLE):** $t_R\dfrac{\partial E}{\partial t}+i\dfrac{\beta_2L}{2}\dfrac{\partial^2E}{\partial\tau^2}-i\gamma L|E|^2E=-(\alpha+i\delta_0)E+\sqrt\theta E_{in}$, con $\alpha=(\alpha_iL+\theta)/2$.
- Ec. 6 (CME): $t_R\dot A_\mu=-[\alpha+i(\delta_0-\frac{\beta_2L}{2}\Omega_\mu^2)]A_\mu+i\gamma L\sum A_\nu A_\rho^*A_\sigma+\delta(\mu)\sqrt\theta E_{in}$, con $\Omega_\mu=\sqrt{2D_2/(\beta_2L)}\,\mu$ y **$\omega_\mu\approx\omega_0+D_1\mu+D_2\mu^2$ (sin el 1/2: su $D_2$ es la mitad del $D_2$ estándar)**.
- Ec. 7–10 (silicio): NLSE con $(1+\frac{i}{\omega_0}\partial_\tau)i\gamma(1+ir)|E|^2E-\frac{\sigma}{2}(1+i\mu)N_c$ y $\frac{d\langle N_c\rangle}{dt}=\frac{\beta_{TPA}}{2\hbar\omega}\frac{\langle|E|^4\rangle}{A_{eff}^2}-\frac{\langle N_c\rangle}{t_{eff}}$.
- Ec. 11 (cúbica LLE): $\theta|E_{in}|^2=|E_0|^2[(\delta_0-\gamma L|E_0|^2)^2+\alpha^2]$.
- **Ec. 12 (CW de Ikeda):** $\theta|E_{in}|^2=|E_0|^2[4\rho\sin^2(\phi/2)+(1-\rho)^2]$, con $\phi=\delta_0-\gamma L_{eff}|E_0|^2$, $\rho=\sqrt{1-\theta}e^{-\alpha_iL/2}$ y $L_{eff}=(1-e^{-\alpha_iL})/\alpha_i$.
- Ec. 13 (MI de la LLE): $\lambda=-\alpha\pm\sqrt{(\gamma L|E_0|^2)^2-(\delta_0-(\beta_2L/2)\omega^2-2\gamma L|E_0|^2)^2}$.
- Ec. 14 (Floquet del mapa): $\frac{dw}{dz}=\begin{bmatrix}0&-(\beta_2/2)\omega^2\\(\beta_2/2)\omega^2+2\gamma|E_0|^2e^{-\alpha_iz}&0\end{bmatrix}w$; se aplica la Ec. 1 y la condición de estabilidad es |valor propio| < 1.
- Ec. 15 (CS aproximado): $E=-i\frac{\sqrt\theta E_{in}}{\delta_0}+\sqrt{\frac{2\delta_0}{\gamma L}}\,\mathrm{sech}\Big(\sqrt{\frac{2\delta_0}{|\beta_2|L}}\tau\Big)e^{i\varphi}$, con $\cos\varphi=2\alpha\sqrt{2\delta_0}/(\pi\sqrt{\gamma L\theta}|E_{in}|)$.

## Figuras clave
- Fig. 1: biestabilidad con inclinación Kerr para el anillo de Si₃N₄ de 200 GHz ($|E_0|^2$ hasta 80 W frente a $\delta_0$ de −0.03 a 0.03).
- Fig. 2: lenguas de inestabilidad de Ikeda (CW-MI/P2-MI) frente a la región de MI de la LLE (contorno rojo), anillo de fibra.
- Fig. 3: CS simulado (pico de ~150 W, ~20 fs) y espectro (±60 THz) del anillo de Si₃N₄.

## Limitaciones y advertencias de los autores
- Ikeda es el modelo más general (alta potencia, multiestabilidad, period doubling) pero el más costoso.
- La mayoría de los experimentos de microrresonadores están bien descritos por la LLE o la CME.
- El truncado a tres ondas no permite explorar todo el espacio de soluciones.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Criterio de validez** (pedido en la lista): cualitativo. Desintonía pequeña, $L_D,L_{NL}\gg L$ y cambios pequeños por vuelta (que implica $\theta,\alpha_iL\ll1$, es decir $\mathcal F\gg1$). El criterio cuantitativo ($\mathcal F\gg1$, $\sum\beta_kL\Delta\omega^k/k!\lesssim\pi$) está en Coen et al. 2013.
- **Muy relevante para el anillo en agua:** con $\mathcal F\approx12$ las pérdidas por vuelta (~0.5) no son pequeñas, así que conviene usar el mapa de Ikeda (Ec. 1–2) y la Ec. 12 para la CW. Además, en **dispersión normal la P2-MI (period doubling) puede ser la inestabilidad de menor umbral**, y la LLE no la captura. Es un argumento fuerte para implementar Ikeda en paralelo a la LLE.
- **Cuidado de convención:** su $D_2$ (Ec. 6) es la mitad del $D_2$ usado en la guía.
- La extensión para silicio (Ec. 10 con portadores lentos) sirve para el contraste Si frente a SiN si se quiere.

## Frases textuales útiles
- "This can be formulated as a requirement that the detuning should be a small parameter, i.e., the field be nearly resonant, and that the characteristic length scales associated with cavity-averaged dispersion and nonlinearity should both be much longer than the cavity length L" (sec. 3).
- "P2-MI is most easily observed for normal dispersion resonators, where it is typically the instability with the lowest power threshold if the detuning has not been selected in order to phase match the CW-MI process" (sec. 8).
- "Such higher-order instabilities and period doubling phenomena cannot be described using conventional mean-field models, and thus require use of the more general Ikeda map" (sec. 10).

## Referencias que vale la pena seguir
- Coen & Haelterman, PRL 79, 4139 (1997): MI inducida por el contorno en dispersión normal.
- Hansson & Wabnitz, JOSA B 32, 1259 (2015), 10.1364/JOSAB.32.001259: multiestabilidad y super-CS.
- Hansson, Modotto & Wabnitz, PRA 88, 023819 (2013): dinámica de la MI.
- Matsko, Savchenkov & Maleki, Opt. Lett. 37, 43 (2012): peine con GVD normal.
- Liu et al., Optica 1, 137 (2014): acoplo de modos en Si₃N₄ con dispersión normal.
- McLaughlin, Moloney & Newell, PRL 54, 681 (1985): inestabilidades de cavidades pasivas.
