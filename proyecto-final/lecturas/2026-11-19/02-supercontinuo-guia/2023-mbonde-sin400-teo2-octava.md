---
titulo: "Octave-spanning supercontinuum generation in a CMOS-compatible thin Si3N4 waveguide coated with highly nonlinear TeO2"
autores: "Mbonde, H. M.; Singh, N.; Segat Frare, B. L.; Sinobad, M.; Torab Ahmadi, P.; Hashemi, B.; et al. (Bonneville, Mascher, Kärtner, Bradley)"
anio: 2023
revista: "arXiv:2309.08318 (preprint con formato de Optics Letters, © 2023 Optica Publishing Group)"
doi: "—"
arxiv: "2309.08318"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/2309.08318"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [supercontinuo, Si3N4 400 nm, TeO2, recubrimiento híbrido, dispersión anómala, fisión de solitones, GNLSE, THG, LioniX]
relevancia_proyecto: alta
---

# Mbonde 2023: octava de SC en Si₃N₄ de 400 nm gracias a un recubrimiento de TeO₂ que vuelve anómala la dispersión

## Resumen (3–5 líneas)
Una guía strip de Si₃N₄ LPCVD de 0.4 µm × 1.6 µm (LioniX), recubierta con 424 nm de TeO₂ por sputtering, genera un SC de una octava (0.94–1.93 µm a −30 dB) con solo 258 W de potencia pico acoplada (29.3 pJ, 100 fs, 1565 nm). Llega a 0.89–2.11 µm (−20 dB) con 482 W. El TeO₂ cumple dos funciones: lleva la dispersión de la guía de 400 nm, que sin recubrir es normal, al régimen **anómalo**, y sube γ. El mecanismo es fisión de solitones más ondas dispersivas. Una GNLSE ajustada al experimento da γ = 2.5 ± 0.5 W⁻¹m⁻¹.

## Pregunta y contexto
- Para tener dispersión anómala y SC ancho, el Si₃N₄ suele necesitar películas gruesas (≳ 700 nm), que se agrietan por esfuerzo salvo con procesos especiales (damasceno, trincheras, ciclado térmico).
- Pregunta del artículo: ¿se puede conseguir una octava en el espesor estándar de fundición (~400 nm) añadiendo una capa de TeO₂ altamente no lineal y compatible con BEOL?
- Antecedente del grupo [33]: en Si₃N₄ de 200 nm con 370 nm de TeO₂, en régimen **normal**, obtuvieron un SC de más de 500 nm.

## Plataforma / dispositivo
- Núcleo: tira de Si₃N₄ LPCVD de **1.6 µm × 0.4 µm** (LioniX). Encima, una película de **TeO₂ de 0.424 µm**, depositada por sputtering RF reactivo a temperatura ambiente. En la Fig. 1(a), la capa de TeO₂ mide 2.024 µm de ancho total sobre el escalón.
- Cladding inferior de SiO₂ (HOX) sobre Si. Encima del TeO₂ no hay cladding: es aire (Fig. 1a).
- Pérdidas: **0.6 dB/cm** en la guía híbrida, medidas por ajuste de Q en anillos de 500 µm de diámetro con la misma sección, cerca de 1550 nm. La guía sin recubrir pierde **0.2 dB/cm**. La película de TeO₂ sola pierde 2.45 ± 0.3 dB/cm a 638 nm y 0.48 ± 0.3 dB/cm a 1550 nm (prisma, TE).
- Longitud: **6.7 cm**, en forma de clip ("paperclip"). Modo: TE fundamental.
- Sellmeier del TeO₂ (elipsometría, válida de 400 a 1750 nm): $n^2-1 = 2.8939\,\lambda^2/(\lambda^2-0.13967^2)$, con λ en µm.
- n₂ del Si₃N₄ citado: 2.4 × 10⁻¹⁹ m²/W a 1550 nm [21, Ikeda 2008].

## Métodos
- **Modos y dispersión**: solver de modos FEM con dispersión material y geométrica. Sellmeier de SiO₂ y Si₃N₄ tomados de [36] (Mbonde, IEEE Photonics J. 12, 2020) y Sellmeier del TeO₂ medido. En los agradecimientos se menciona RSoft (Synopsys).
- **Experimento**: láser de fibra Menlo a 1565 nm, 100 fs, 200 MHz y 76 mW promedio, acoplado en espacio libre con lente (pérdida de acoplamiento lente–chip de 8 dB, calibrada con fibras lensadas de unos 3 dB por faceta). La salida se recoge con fibra multimodo de fluoruro y dos OSA: Ando (350–1750 nm) y Yokogawa (1200–2400 nm).
- **Numérico**: "generalized nonlinear Schrödinger equation [2]", es decir, la de Dudley, Genty y Coen (2006). **No escriben la ecuación ni dan β₂ numérico, el método de integración, Raman o choque.** Primero usaron el γ calculado, 2.28 W⁻¹m⁻¹, con las ecuaciones de [36]. Luego barrieron γ de 1 a 3 W⁻¹m⁻¹ y el mejor ajuste fue **γ = 2.5 W⁻¹m⁻¹**.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección del Si₃N₄ (ancho × espesor) | 1.6 × 0.4 | µm | texto p. 2, Fig. 1a |
| Espesor del TeO₂ | 0.424 | µm | texto p. 2 |
| Pérdida de la guía híbrida | 0.6 | dB/cm | p. 2 |
| Pérdida de la guía sin TeO₂ | 0.2 | dB/cm | p. 2 |
| Longitud | 6.7 | cm | p. 2 |
| Bomba | 1565 nm, 100 fs, 200 MHz | — | p. 2 |
| Pérdida de acoplamiento de entrada | 8 | dB | p. 2 |
| P₀ acoplada para una octava | 258 (5.86 mW promedio, 29.3 pJ) | W | p. 3, Fig. 3a |
| Ancho a 258 W | 0.94–1.93 a −30 dB | µm | Tabla 1 |
| P₀ máxima acoplada | 482 (10.94 mW promedio) | W | p. 2 |
| Ancho a 482 W | 0.89–2.11 a −20 dB | µm | p. 2, Tabla 1 |
| Barrido de potencia | 48.5 a 482 | W | Fig. 3a |
| γ calculado | 2.28 | W⁻¹m⁻¹ | p. 3 |
| γ ajustado con la GNLSE | 2.5 ± 0.5 | W⁻¹m⁻¹ | p. 3 |
| Aumento de γ por el TeO₂ | 2.5× | — | resumen |
| n₂ del TeO₂ inferido | 1.4 × 10⁻¹⁸ (unas 6 veces el del Si₃N₄) | m²/W | p. 3 |
| Inicio de la fisión de solitones (a 482 W) | 0.6 | cm | p. 3, Fig. 3c |
| Potencia de salida en fibra | ≈ 1 mW (eficiencia ≥ 9.1 %) | mW | p. 3 |
| THG | FWHM de 469 a 481 nm, unos 232 nW | — | Fig. 3d |
| Signo de la dispersión, con TeO₂ | anómala, D > 0, con máximo de unos +200 ps/(nm·km) (lectura visual de la Fig. 1d) | ps/(nm·km) | Fig. 1d |
| Signo de la dispersión, sin TeO₂ (400 nm) | normal (D < 0) en todo el rango graficado | — | Fig. 1d |

**β₂ (no tabulado en el artículo).** Si se toma D ≈ +200 ps/(nm·km) a 1565 nm, β₂ = −Dλ²/(2πc) ≈ **−260 ps²/km**. Es una conversión propia a partir de una lectura visual de la figura; tiene una incertidumbre de ±30 %.

## Ecuaciones clave
- El artículo no escribe ninguna ecuación numerada. La única fórmula explícita es el Sellmeier del TeO₂: $n^2-1=\dfrac{2.8939\,\lambda^2}{\lambda^2-0.13967^2}$, con λ en µm y válida de 0.4 a 1.75 µm.
- Relación energía–potencia que usan, comprobada aquí: para un sech² de 100 fs FWHM, T₀ = 56.7 fs y $E = 2P_0T_0 = 2\cdot258\ \text{W}\cdot56.7\ \text{fs} = 29.3$ pJ. Coincide con lo que reportan, y también con $P_{\rm avg}/f_{\rm rep}$ = 5.86 mW / 200 MHz.

## Figuras clave
- **Fig. 1(a–c)**: sección (TeO₂ de 2.024 µm de ancho total y 0.424 µm de alto sobre la tira de Si₃N₄ de 1.6 × 0.4 µm), imagen SEM y perfil del modo TE.
- **Fig. 1(d)**: D(λ) entre 400 y 2400 nm, en el intervalo de −400 a +400 ps/(nm·km). La curva de la guía recubierta es anómala en casi todo el NIR, con máximo cerca de +200. La de la guía de Si₃N₄ sin recubrir es negativa.
- **Fig. 2(c)**: SC a 482 W frente a la bomba; eje de 400 a 2400 nm, potencia de −100 a 0 dBm.
- **Fig. 3(a, b)**: espectros experimentales y simulados a 48.5, 153, 258, 363 y 482 W, de 800 a 2400 nm (20 dB por división).
- **Fig. 3(c)**: espectrograma simulado a lo largo de z, de 0 a 6.7 cm; la fisión ocurre a unos 0.6 cm.
- **Fig. 3(d)**: THG de 400 a 550 nm.

## Limitaciones y advertencias de los autores
- γ tiene ±0.5 W⁻¹m⁻¹ de incertidumbre, por el acoplamiento de entrada, la forma del pulso, las pérdidas del SC y el acoplamiento de salida dependiente de λ.
- La guía es más larga de lo necesario: con unos 0.6 cm bastaría, y se ganarían unos 3.7 dB de pérdida en la bomba.
- La película de TeO₂ añade pérdida (2.45 dB/cm a 638 nm), lo que atenúa el visible y la THG.
- Proponen que, ajustando el espesor del TeO₂, se puede diseñar dispersión normal para un SC coherente; no lo demuestran.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma con FEM que el Si₃N₄ de 400 nm sin recubrir tiene dispersión normal en el NIR** (Fig. 1d). Es la premisa del proyecto.
- **Contradice la guía, que lo presenta como "el análogo más directo" dentro del bloque de dispersión normal.** El SC de Mbonde es **anómalo**, por fisión de solitones y ondas dispersivas, y solo existe gracias al TeO₂. No es un análogo del régimen SPM + OWB del proyecto, sino un contraejemplo: muestra lo que hay que añadir para salir del régimen normal. Además, el ancho es 1.6 µm, fuera del intervalo de 0.8–1.5 µm de la guía, y la guía no lo dice.
- La guía dice "multiplica γ por 2.5". El resumen lo respalda, pero en el texto el número 2.5 es γ = 2.5 W⁻¹m⁻¹ ajustado. Para citarlo hay que decir las dos cosas.
- Para la simulación (paso GNLSE): sirve como **caso de validación cruzada en régimen anómalo** con P₀ = 258 W, 100 fs sech², λ₀ = 1565 nm, L = 6.7 cm, α = 0.6 dB/cm y γ = 2.5 W⁻¹m⁻¹. β(ω) tendría que salir de un FDE propio de la guía híbrida, porque el artículo no lo tabula.
- Para el paso FDE: el Sellmeier del TeO₂ y la pérdida de 0.2 dB/cm de la guía LioniX de 400 nm sin recubrir son datos útiles de la plataforma.

## Frases textuales útiles
- "The added TeO2 serves the role of engineering the dispersion of the thin Si3N4 into the anomalous regime while also enhancing the nonlinearity" (p. 2).
- "by adding the TeO2 coating layer to the normal dispersion thin Si3N4, anomalous dispersion can be achieved" (p. 2).
- "found the simulated SCG best matches the experiment for a γ value of 2.5 W–1m–1" (p. 3).
- "soliton fission starts to take place at a relatively shorter length of only 0.6 cm" (p. 3).

## Referencias que vale la pena seguir
- [36] H. M. Mbonde, H. C. Frankis, J. D. B. Bradley, IEEE Photonics J. 12 (2020): diseño de dispersión con TeO₂ en Si₃N₄, incluido el régimen **normal**.
- [33] N. Singh et al., Photonics Res. 8, 1904 (2020): SC en régimen normal con Si₃N₄ de 200 nm y TeO₂ de 370 nm.
- [30] H. C. Frankis et al., Photonics Res. 8, 127 (2020): pérdidas de las guías TeO₂–Si₃N₄.
- [21] K. Ikeda et al., Opt. Express 16, 12987 (2008): n₂ del SiN.
- La Tabla 1 compara SC en plataformas CMOS: L, α, τ_p, λ₀, P_p y B_λ. **Ojo**: la fila "Si₃N₄ 20 cm, 0.0209 dB/cm, 50 fs, 1560 nm, 6.56 kW, 1.01–2.02 µm" la atribuyen a [16] (Ishizawa), pero los números son los de Rebolledo-Salgado 2022 [17].
