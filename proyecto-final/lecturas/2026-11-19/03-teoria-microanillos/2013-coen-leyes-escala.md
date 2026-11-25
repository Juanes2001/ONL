---
titulo: "Universal scaling laws of Kerr frequency combs"
autores: "Coen, Erkintalo"
anio: 2013
revista: "Opt. Lett. 38, 1790–1792"
doi: "10.1364/OL.38.001790"
arxiv: "1303.7078"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/1303.7078 (fuente LaTeX e-print)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [leyes de escala, ancho del peine, solitón de cavidad, LLE normalizada, finesse, beta2, beta3, onda dispersiva]
relevancia_proyecto: alta
---

# Coen & Erkintalo 2013 — leyes de escala: ancho del peine de solitón $\propto\sqrt{\gamma P\mathcal F/|\beta_2|}$

## Resumen (3–5 líneas)
A partir de las soluciones de la LLE normalizada (CW, MI y solitón de cavidad CS) se obtienen tendencias universales: el pico del CS crece como $2\Delta$ y su duración como $1.763/\sqrt\Delta$, de modo que $E_{CS}\simeq\sqrt{2\Delta}\,\mathrm{sech}(\sqrt\Delta\tau)$. Con bombeo en resonancia ($\Delta=X$) y acoplo crítico se llega a una fórmula cerrada para el ancho a −3 dB del peine, validada con cinco experimentos (Tabla 1), y a un límite superior de ancho por $\beta_3$ (onda dispersiva).

## Pregunta y contexto
Dar guías de diseño analíticas para el ancho de un peine Kerr sin simular.

## Plataforma / dispositivo
Comparación con experimentos (Tabla 1):
| Ref. | γ [W⁻¹km⁻¹] | $P_{in}$ [mW] | λ [nm] | Q | FSR [GHz] | 𝓕 | β₂ [ps²/km] | Δf exp [THz] | Δf teo [THz] |
|---|---|---|---|---|---|---|---|---|---|
| Herr 2013 (MgF₂) | 0.405 | 24 | 1553 | 4×10⁸ | 35.2 | 73×10³ | −5.9 | 1.6 | 1.59 |
| Del'Haye 2007 (toroide) | 15 | 160 | 1550 | 1×10⁸ | 882 | 460×10³ | −6.3 | 31 | 36.4 |
| **Okawachi 2011 (Si₃N₄)** | **800** | **2000** | 1562 | **3×10⁵** | 226 | **350** | **−47** | **10** | **15.6** |
| Grudinin 2012 | 0.032 | 55.6 | 1560 | 1.9×10⁹ | 18.2 | 180×10³ | −13 | 0.6 | 0.71 |
| Del'Haye 2011 | 25 | 1000 | 1550 | 2.7×10⁸ | 850 | 1.2×10⁶ | −4.0 | 40 | 388 |

## Métodos
Soluciones estacionarias de la LLE normalizada con Newton y continuación; split-step para la dinámica; ajuste analítico del CS.

## Resultados principales
| Magnitud | Valor | Dónde |
|---|---|---|
| Umbral absoluto de MI | $X=1$ ("hyperparametric threshold") | texto tras la Ec. 2 |
| MI | $Y>1$, equivalente a $\Delta>\Delta_{MI}=1-\sqrt{X-1}$ | ídem |
| Salto a la rama inferior | $\Delta_\uparrow\simeq3(X/4)^{1/3}$ para $X\gg1$ | ídem |
| Existencia del CS | $\Delta>\Delta_\uparrow$ y $\Delta\lesssim\pi^2X/8$ | texto |
| Pico del CS | $Y_{peak}\simeq2\Delta$ | Fig. 2 |
| Duración del CS (FWHM normalizado) | $\Delta\tau\simeq1.763/\sqrt\Delta$ | Fig. 2 |
| OD por $\beta_3$ | $\Delta f_{DW}=3|\beta_2|/(2\pi\beta_3)$; límite superior del ancho total $\Delta f_{lim}=2\Delta f_{DW}$ | texto, Fig. 3 |

## Ecuaciones clave
- **Ec. 1 (LLE normalizada):** $\dfrac{\partial E}{\partial t}=\Big[-1+i(|E|^2-\Delta)-i\eta\dfrac{\partial^2}{\partial\tau^2}\Big]E+S$, con $\eta=\mathrm{sgn}(\beta_2)$ ($-1$ anómala). Normalización: $t\to\alpha t/t_R$, $\tau\to\tau\sqrt{2\alpha/(|\beta_2|L)}$, $E\to E\sqrt{\gamma L/\alpha}$, $S=E_{in}\sqrt{\gamma L\theta/\alpha^3}$, $\Delta=\delta_0/\alpha$ ("formalmente idéntico al $\zeta_0$ de Herr"), $\alpha=(\alpha_iL+\theta)/2$, $\gamma=2\pi n_2/(\lambda_pA_{eff})$.
- Ec. 2 (cúbica): $X=Y^3-2\Delta Y^2+(\Delta^2+1)Y$, con $X=|S|^2$ e $Y=|E|^2$.
- CS: $E_{CS}\simeq\sqrt{2\Delta}\,\mathrm{sech}(\sqrt\Delta\,\tau)$.
- **Ec. 3 (ancho a −3 dB) — VERIFICADA:**
  $$\Delta f_{theo}=\frac{0.315}{1.763}\sqrt{\frac{2\gamma P_{in}Q\lambda_p\mathrm{FSR}}{\pi c|\beta_2|}}=\frac{0.315}{1.763}\sqrt{\frac{2\gamma P_{in}\mathcal F}{\pi|\beta_2|}}$$
  válida para bombeo en resonancia ($\Delta=X$) y acoplo crítico ($\alpha=\theta$), con $\mathcal F=\pi/\alpha=Q\lambda_p\mathrm{FSR}/c$.

## Figuras clave
- Fig. 1: potencia pico frente a la desintonía para las ramas CW (negra), MI (verde) y CS (azul) con $X=10$, más los perfiles de MI y CS.
- Fig. 2: duración normalizada y pico del CS frente a $\Delta/X$ para varios $X$.
- Fig. 3: ancho teórico frente a $\beta_2$ para varios $\gamma P_{in}\mathcal F$ y límite $\Delta f_{lim}$ con $\beta_3=0.1$ ps³/km; puntos experimentales.

## Limitaciones y advertencias de los autores
- No incluye HOD: sobreestima el ancho si el peine entra en dispersión normal (caso Del'Haye 2011: 388 THz teóricos frente a 40 THz medidos).
- Las discrepancias se atribuyen a la incertidumbre en los parámetros y a la estructura de los espectros.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Verificación:** la fórmula de la guía, $\Delta f\simeq(0.315/1.763)\sqrt{2\gamma P_{in}\mathcal F/(\pi|\beta_2|)}$, coincide exactamente con la Ec. 3. La guía debería añadir los supuestos: **solitón de cavidad en dispersión anómala, $\Delta=X$ y acoplo crítico**. También es correcta la consecuencia de que duplicar $Q$ o $P_{in}$ da $\sqrt2$ de ancho. Notar que $\Delta=X$ está dentro del rango de existencia ($\le\pi^2X/8$) pero no en su máximo.
- **No aplica directamente** al anillo de 400 nm en agua, que tiene dispersión normal: allí no hay CS brillantes. Solo sirve como referencia de escalado para el caso anómalo (guías de ≥700 nm).
- El límite $\Delta f_{lim}=3|\beta_2|/(\pi\beta_3)$ da una cota rápida con los $\beta_k$ del FDE.

## Frases textuales útiles
- "the suitability of a given resonator for broadband comb generation is determined solely by its finesse (or losses), nonlinearity, and GVD coefficient, and is independent of its FSR" (texto tras la Ec. 3).
- "It is also found that CS existence is limited to a maximum detuning of about $\pi^2X/8$" (texto).
- "$\Delta_{MI}$ is always smaller than $\Delta_\uparrow$, it implies that MI will always occur first" (texto).

## Referencias que vale la pena seguir
- Leo et al., Nat. Photon. 4, 471 (2010): normalización usada.
- Barashenkov & Smirnov, PRE 54, 5707 (1996): existencia del CS.
- Haelterman, Trillo & Wabnitz, Opt. Commun. 91, 401 (1992): cúbica y MI.
- Erkintalo et al., PRL 109, 223904 (2012): OD en peines de fibra.
