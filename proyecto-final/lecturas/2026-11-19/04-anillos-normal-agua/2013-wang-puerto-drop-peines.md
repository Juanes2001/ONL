---
titulo: "Drop-port study of microresonator frequency combs: power transfer, spectra and time-domain characterization"
autores: "Wang, P.-H.; Xuan, Y.; Fan, L.; Varghese, L. T.; Wang, J.; Liu, Y.; Xue, X.; Leaird, D. E.; Qi, M.; Weiner, A. M."
anio: 2013
revista: "Opt. Express 21, 22441"
doi: "10.1364/OE.21.022441"
arxiv: "1305.7420"
acceso: "LEÍDO COMPLETO"
url_leida: "https://engineering.purdue.edu/~fsoptics/articles/Drop-Port_Study-Wang.pdf (PDF del grupo de los autores, versión del editor)"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [puerto drop, add-drop, peine Kerr, dispersión normal, acoplo, saturación del bombeo, autocorrelación, TM]
relevancia_proyecto: alta
---

# Wang 2013: por el puerto drop se ve el peine intracavidad (bombeo comparable a las líneas, sin ASE); modelo lineal de acoplo por vuelta

## Resumen (3–5 líneas)
Un anillo add-drop de Si₃N₄ (2 µm × 550 nm, R = 100 µm, gaps simétricos de 700 nm, dispersión normal) genera peines con bombeo CW en resonancias TM. El puerto through muestra el bombeo 16–19 dB por encima de las líneas vecinas. **En el drop, el bombeo queda comparable a ellas** (−1.7 a +5.5 dB) y el ASE se filtra. El reparto de potencia se explica en buena parte con un **modelo lineal de acoplo por vuelta** (ecs. 1–3), más la saturación del bombeo por encima del umbral. Por el drop, y sin filtrar el bombeo, se miden pulsos con amarre de modos y fondo bajo (mínimo de la autocorrelación del 2 % del pico).

## Pregunta y contexto
En el through, el bombeo transmitido directamente interfiere con el campo que sale del anillo y oculta si hay fondo CW intracavidad. ¿Qué revela el drop sobre el campo interno, la transferencia de potencia y la forma temporal en dispersión normal?

## Plataforma / dispositivo
- Si₃N₄ (Purdue), **2 µm × 550 nm**, **R = 100 µm**, cladding de SiO₂.
- **Gaps through y drop: 700 nm** cada uno (acoplo simétrico). Los autores notan que un drop asimétrico más débil afectaría menos el Q_L.
- Fibras lensadas en ranuras en U; pérdida de fibra a fibra de 3–5 dB (la mitad se asigna a la entrada).
- Simulación de modos con n(SiN) = 2.07 y n(SiO₂) = 1.45; se comparan espesores de 550 y 765 nm. **Los espesores menores dan dispersión normal; la anómala es posible por encima de ~700 nm.** La dispersión se midió con espectroscopía asistida por peine (Fig. 2).
- Resonancias usadas:
  - TM1 en 1558.4 nm (doblete), Q_i ≈ 3.1 × 10⁶, FSR = 1.84 nm, ancho de línea de 64 MHz;
  - TM2 en 1558.7 nm, Q_i ≈ 1.0 × 10⁶, FSR = 1.76 nm;
  - TM2 en 1551.5 nm, Q ≈ 6.5 × 10⁵: sin peine con 430 mW.

## Métodos
- Espectros del through y del drop con OSA (medidos en secuencia). Barrido desde el lado azul con amarre térmico suave. Autocorrelación por SHG no colineal con el enlace compensado con DCF (pulso de prueba: autocorrelación de 368 fs frente a 302 fs calculados).
- **Modelo:** acoplo de modos lineal en el dominio de la longitud de onda (ref. 33 del artículo), con coeficientes adimensionales por vuelta: δ_e² (entrada), δ_d² (drop) y δ_p² (pérdida intrínseca). Se ajusta el through (ec. 1), se predice el drop (ec. 2) y se usa el realce intracavidad (ec. 3) para explicar la saturación. **No resuelven una LLE.**

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| δ_e² = δ_d² (TM1) | 1.49 × 10⁻⁴ | — | Tabla 1 |
| δ_p² (TM1) | 1.57 × 10⁻³ | — | Tabla 1 |
| T_thru / T_drop en resonancia (TM1) | 0.70 / 0.028; cociente de 14.5 dB (medido 14.0 dB) | — | Tabla 1 |
| δ_e² = δ_d² (TM2) | 1.41 × 10⁻³ | — | Tabla 1 |
| δ_p² (TM2) | 5.04 × 10⁻³ | — | Tabla 1 |
| T_thru / T_drop (TM2) | 0.42 / 0.142; cociente de 5 dB (medido 4.7 dB) | — | Tabla 1 |
| Régimen | subacoplado (δ_p² ≫ δ_e²) → el drop afecta poco al Q_L | — | Sec. 3 |
| Bombeo (TM1) | 430 mW en el bus; peine de 3 FSR | mW | Fig. 3a |
| Bombeo (TM2) | 680 mW; peine de 5 FSR | mW | Fig. 3b |
| Bombeo frente a líneas vecinas, through / drop (TM1) | +19.1 dB / −1.7 dB | dB | Sec. 3 |
| Bombeo frente a líneas vecinas, through / drop (TM2) | +16.3 dB / +5.5 dB | dB | Sec. 3 |
| Bombeo en el drop frente al through (TM1 / TM2) | −22.6 dB / −12.5 dB | dB | Sec. 3 |
| Potencia total en el drop (TM1), medida / predicha (P_in × T_drop) | 9.6 / 12 | mW | Sec. 3 |
| Potencia total en el drop (TM2), medida / predicha | 55 / 97 | mW | Sec. 3 |
| Pulsos (TM1, 3 FSR) | periodo de 1.45 ps (689 GHz); autocorrelación de 526 fs medida frente a 423 fs con fase plana | — | Fig. 5 |
| Pulsos (1 FSR, 1 W, 1560.4 nm) | periodo de 4.35 ps (230 GHz); autocorrelación de 698 fs; mínimo ≈ 2 % del pico | — | Fig. 6c |
| Pulsos (700 mW, 1562.2 nm) | autocorrelación de 1.1 ps; mínimo del 4 % | — | Fig. 6e |

## Ecuaciones clave
Los glifos del PDF no se extrajeron. La forma siguiente es la reconstruida del modelo de acoplo (Little/Haus, ref. 33) y **reproduce los números de la Tabla 1** (T_thru = 0.70 y T_drop = 0.025–0.028 para TM1; 0.42 y 0.142 para TM2).

- (1) Through:
  $$T_{\rm thru}=\frac{(\lambda-\lambda_0)^2+\left(\frac{\mathrm{FSR}}{4\pi}\right)^2(\delta_d^2+\delta_p^2-\delta_e^2)^2}{(\lambda-\lambda_0)^2+\left(\frac{\mathrm{FSR}}{4\pi}\right)^2(\delta_d^2+\delta_p^2+\delta_e^2)^2}$$
- (2) Drop:
  $$T_{\rm drop}=\frac{\left(\frac{\mathrm{FSR}}{4\pi}\right)^2 4\delta_d^2\delta_e^2}{(\lambda-\lambda_0)^2+\left(\frac{\mathrm{FSR}}{4\pi}\right)^2(\delta_d^2+\delta_p^2+\delta_e^2)^2}$$
- (3) Realce en resonancia: $\dfrac{P_{\rm ring}}{P_{\rm in}}=\dfrac{4\delta_e^2}{(\delta_d^2+\delta_p^2+\delta_e^2)^2}$
- Símbolos:
  - FSR en longitud de onda;
  - δ_e² y δ_d²: potencia acoplada por vuelta desde la entrada y hacia el drop;
  - δ_p²: pérdida intrínseca por vuelta.
- Por encima del umbral, la transferencia al peine actúa como un aumento efectivo de δ_p² en la ec. (3). En subacoplo, eso reduce la fracción de bombeo que entra al anillo y explica la saturación del drop.
- Equivalencia con la CMT temporal y la LLE add-drop de la guía: δ_e² ≈ κ_ex1 t_R, δ_d² ≈ κ_ex2 t_R y δ_p² ≈ κ₀ t_R. En resonancia, $T_{\rm drop}=4\kappa_{ex1}\kappa_{ex2}/\kappa^2$, coherente con $s_{\rm drop}=\sqrt{\kappa_{ex2}}A$.

## Figuras clave
- **Fig. 2:** dispersión medida y simulada para 550 nm (normal) y 765 nm (anómala), modos TM1 y TM2.
- **Fig. 3:** espectros del through (azul) y del drop (rojo). En el drop el ASE desaparece y el bombeo baja al nivel de las líneas.
- **Fig. 4:** potencia del bombeo y del peine frente a la de entrada (mW), en el through y en el drop. El bombeo en el drop satura por encima del umbral (sujeción de la ganancia paramétrica).
- **Figs. 5–6:** autocorrelaciones directas del drop.

## Limitaciones y advertencias de los autores
- Las líneas del drop salen 2.5 dB por debajo de las del through, aunque el diseño es simétrico (diferencia de acoplo o pérdida de la guía de salida); los autores lo corrigen en la Fig. 4.
- Para TM2, la predicción lineal sobreestima la potencia del drop en un factor menor que 2.
- No hay teoría completa de los pulsos de fondo bajo en dispersión normal.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Matiz a la guía:** la frase "Su salida es s_drop = √κ_ex2 A … (Wang 2013, 2016)" es conceptualmente correcta, pero **Wang 2013 no escribe la CMT temporal ni la LLE**. Usa un modelo de potencia por vuelta (ecs. 1–3, con δ²). Para la LLE add-drop conviene citar Wang 2016 o Herr 2014 para la ecuación y Wang 2013 para la validación experimental.
- **Prueba de validación para la LLE (paso 7):** en régimen lineal, el código debe reproducir T_thru = 0.70 y T_drop = 0.028 con δ_e² = δ_d² = 1.49 × 10⁻⁴ y δ_p² = 1.57 × 10⁻³. Por encima del umbral debe aparecer la saturación del bombeo en el drop.
- El sensor del proyecto (κ₁,₂ ≈ 0.2) está mucho más acoplado que estos anillos. Allí el drop afecta mucho el Q_L, y por eso el sensor tiene Q_L ≈ 10⁴.
- Confirma que por debajo de ~700 nm de espesor (n = 2.07, con SiO₂) la dispersión es normal.

## Frases textuales útiles
- "much of the ASE noise is filtered out by transmission to the drop-port" (resumen).
- "Thinner films are expected to exhibit normal dispersion, with anomalous dispersion possible for films thicker than about 700 nm." (Sec. 3)
- "to a large extent, the much stronger pump line observed at the thru-port is related to coupling conditions, not to the actual comb in the ring" (Sec. 3).

## Referencias que vale la pena seguir
- Ref. 33: modelo de acoplo de anillos (Little/Haus; ver la lista del artículo).
- Barwicz, T. et al., *Opt. Express* 12, 1437 (2004): filtros add-drop de SiN.
- Wang, P.-H. et al., *Opt. Express* 24, 10890 (2016), doi:10.1364/OE.24.010890: caracterización intracavidad en régimen de solitón (puerto drop).
- Chembo & Menyuk, *Phys. Rev. A* 87, 053852 (2013): LLE espaciotemporal.
