---
titulo: "Coherent supercontinuum generation in all-normal dispersion Si3N4 waveguides"
autores: "Rebolledo-Salgado, I.; Ye, Z.; Christensen, S.; Lei, F.; Twayana, K.; Schröder, J.; et al. (Zelan, Torres-Company)"
anio: 2022
revista: "Opt. Express 30(6), 8641–8651"
doi: "10.1364/OE.450987"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://research.chalmers.se/publication/529084/file/529084_Fulltext.pdf (versión editorial OA en el repositorio de Chalmers)"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [ANDi, dispersión normal, Si3N4, SPM, optical wave breaking, coherencia g12, peine electro-óptico, espiral 20 cm, OFDR]
relevancia_proyecto: alta
---

# Rebolledo-Salgado 2022: primer SC de una octava en Si₃N₄ con dispersión totalmente normal, coherente, por SPM + OWB

## Resumen (3–5 líneas)
Una espiral de Si₃N₄ de **2700 × 690 nm²** y **20 cm**, con pérdida ultrabaja (**2.09 dB/m**) y GVD normal, baja y plana (β₂ medido de **44 ps²/km** a 1550 nm; simulado, 15 ps²/km), ensancha coherentemente un peine EO de 25.1 GHz con pulsos gaussianos de 0.5 ps: el espectro crece 2.5× (1525–1575 nm a −10 dB) por SPM puro. Con pulsos de unos 50 fs, 250 MHz y **328 pJ** a 1560 nm, entra en el régimen de optical wave breaking y obtiene una **octava (1010–2020 nm, con variaciones dentro de 20 dB)**. La |g₁₂| simulada vale ≈ 1 en toda la banda y la coherencia se verifica con batidos contra láseres CW a 1064, 1542 y 2006 nm.

## Pregunta y contexto
- En Si₃N₄, el SC coherente se había logrado en régimen anómalo con fs y longitudes cortas. En régimen normal (ANDi), los procesos dominantes son SPM y OWB, sin MI ni solitones, de modo que la coherencia se conserva incluso con pulsos de ps.
- El problema: en SiN, la ANDi "posses strong requirements in propagation length and losses" (resumen). El artículo busca demostrar que una guía larga y de pérdida ultrabaja lo hace posible.
- La duración máxima del pulso semilla para un ensanchamiento coherente en ANDi está limitada por el ruido amplificado por Raman y por la MI de polarización ([33], Heidt 2017).

## Plataforma / dispositivo
- Si₃N₄ fabricado por proceso sustractivo [35] (Myfab Chalmers). Tres espirales de Arquímedes en cascada; **L = 20 cm** en 3 mm². Cladding de SiO₂.
- Sección del núcleo: **2700 nm (ancho) × 690 nm (espesor)**. Soporta hasta 8 modos. Llevan curvas S optimizadas y compensación de errores de cosido entre espirales.
- Modo bombeado: **TE fundamental**, en el que la dispersión es totalmente normal.
- Pérdida: **2.09 dB/m** (0.0209 dB/cm), medida con OFDR calibrada con peine (Fig. 1c). La revisión de Brès 2023 la tabula como 0.029 dB/cm, que parece una errata de esa revisión.
- Variabilidad: ±2 % de espesor en la oblea; el ancho fabricado se desvía del diseño.

## Métodos
- **Modos**: FEM en COMSOL con índices de Si₃N₄ y SiO₂. Dan β₂(λ) (Fig. 1b) y γ.
- **β₂ medido**: OFDR con láser barrido calibrado contra un peine autorreferenciado [39].
- **Experimento 1 (ps)**: peine EO (4 moduladores de fase y 1 de intensidad, 25.1 GHz, 1550 nm), compresión con waveshaper hasta el 6.º orden y apodización gaussiana iterativa (unas 90 líneas). La autocorrelación indica un **gaussiano limitado por transformada de 0.5 ps FWHM** (0.49 ps en la Fig. 2c). Acoplamiento con fibra lensada, **3 dB por faceta**. Potencia acoplada: 28.5 dBm. **P₀ = 62 W** al inicio.
- **Experimento 2 (fs)**: peine de fibra autorreferenciado, **1560 nm, 250 MHz, unos 50 fs**, acoplado en espacio libre (**8 dB** de pérdida de entrada), polarización TE, en guía del mismo diseño sin taper. **E = 328 pJ** en chip.
- **Numérico**: GNLSE [47 Travers–Frosz–Dudley 2010; 48 Agrawal]. **No escriben la ecuación.**
  - Caso ps: GVD medido y γ simulado a 1550 nm.
  - Caso fs: incluye A_eff(λ) y n₂ dependientes de la frecuencia, y la GVD(ω) completa del modo TE, con el método de Lægsgaard [54]. El pulso de entrada es el límite de Fourier del espectro medido del láser (con estructura compleja).
  - **Coherencia**: 100 simulaciones con ruido cuántico en la condición inicial, añadido en el tiempo como distribución de Wigner de media cero y desviación estándar de medio fotón; se calcula $g_{12}(\omega)$ [55, Gu et al. 2003].
- No mencionan Raman ni el método de integración.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección (ancho × espesor) | 2700 × 690 | nm | Sec. 2, Fig. 1b |
| Longitud | 20 | cm | Sec. 2 |
| β₂ simulado a 1550 nm | 15 | ps²/km | Sec. 2 |
| β₂ medido a 1550 nm (OFDR) | **44** | ps²/km | Sec. 2 |
| γ simulado a 1550 nm (TE) | **0.7** | W⁻¹m⁻¹ | Sec. 2 |
| n₂ usado | 2.4 × 10⁻¹⁹ | m²/W | Sec. 2 [38] |
| Pérdida | **2.09** | dB/m | Sec. 2, Fig. 1c |
| Bomba ps: duración, tasa, P₀ | 0.5 ps FWHM gaussiano, 25.1 GHz, 62 W | — | Sec. 3, 3.1 |
| Potencia promedio acoplada (ps) | 28.5 (barrido de 18 a 28.5) | dBm | Sec. 3.1 |
| Ancho, caso ps | 1525–1575 nm a −10 dB (2.5× el inicial) | nm | Sec. 3.1, Fig. 3 |
| Bomba fs | 1560 nm, ~50 fs, 250 MHz | — | Sec. 4 |
| Energía en chip (fs) | 328 | pJ | Sec. 4 |
| P₀ acoplada (fs), según Brès 2023 (Tabla 4) | 6560 | W | Brès, Tabla 4 |
| Ancho, caso fs | **1010–2020 nm, con variaciones dentro de 20 dB** | nm | Sec. 4, Fig. 5e |
| Inicio del OWB (aparecen hombros) | ≈ 24 | pJ | Sec. 4 |
| OWB completo (dejan de nacer componentes) | ≈ 250 | pJ | Sec. 4 |
| \|g₁₂\| simulada | ≈ 1 en toda la banda (≈ 1000–2250 nm) | — | Fig. 5b |
| Batidos CW medidos | 1064, 1542, 2006 nm; tres picos limpios (RBW de 100 kHz y 10 kHz) | — | Fig. 5c |
| Ruido de fase de f_rep (ps) | sin degradación respecto del oscilador RF | — | Fig. 4a |
| Ancho de línea óptico (ps) | parábola, ≈ 7–18 kHz entre 1530 y 1595 nm, mínimo en la bomba | kHz | Fig. 4b |

**Escalas del caso fs (cálculo propio, no del artículo).** Se usa β₂ = 44 ps²/km, γ = 0.7 W⁻¹m⁻¹, sech de 50 fs (T₀ = 28.4 fs) y P₀ ≈ 6 kW. Resulta L_D ≈ 18 mm, L_NL ≈ 0.24 mm, N ≈ 8.7 y z_WB = L_D/√(4e^{−3/2}N² − 1) ≈ 2.2 mm, mucho menor que los 20 cm de la guía. Esto concuerda con lo que dicen: "a short propagation distance is just enough".

## Ecuaciones clave
- El artículo **no escribe ecuaciones numeradas**. Cita la GNLSE a [47, 48] y el modelo de A_eff(ω) a [54].
- Coherencia (definición estándar de [55], que usan sin escribirla): $|g_{12}(\omega)| = \left|\dfrac{\langle E_1^*(\omega)E_2(\omega)\rangle}{\sqrt{\langle|E_1(\omega)|^2\rangle\langle|E_2(\omega)|^2\rangle}}\right|$, promediada sobre pares de las 100 realizaciones.
- Modelo de ruido declarado: ruido cuántico en el dominio del tiempo, con distribución de Wigner de media cero y desviación estándar de medio fotón.

## Figuras clave
- **Fig. 1(b)**: GVD simulada entre 1200 y 2000 nm, eje de 0 a 400 ps²/km. Es una parábola con mínimo cercano a 30 ps²/km hacia 1400–1500 nm, que sube a unos 200 ps²/km a 2000 nm. El recuadro muestra el modo TE en 2700 × 690 nm.
- **Fig. 1(c)**: reflectividad OFDR frente a longitud (0–0.4 m), con la recta de 2.09 dB/m.
- **Fig. 2(b, c)**: espectro de la bomba gaussiana (1540–1560 nm) y autocorrelación (FWHM de 0.49 ps).
- **Fig. 3**: (a, b) salida simulada y medida tras 20 cm, de 1500 a 1600 nm; (c) evolución en z de 0 a 20 cm; (d, e) barrido de potencia de 20 a 28 dBm, simulado y medido.
- **Fig. 5(b)**: |g₁₂| simulada frente a λ, de 1000 a 2250 nm, ≈ 1.
- **Fig. 5(d, e)**: espectros a 8, 16, 24, 250 (simulado) o 225 (medido) y 328 pJ, de 1000 a 2000 nm.

## Limitaciones y advertencias de los autores
- Con ps, la potencia pico no basta para el OWB: "In order to access the OWB regime, a longer propagation distance and a higher peak power is needed".
- El β₂ medido supera en 30 ps²/km al simulado, por variaciones de geometría (±2 % de espesor y ancho) e índice. La dispersión ANDi baja es muy sensible a la fabricación.
- En el caso fs, el pulso real tiene estructura compleja (no linealidades del láser), lo que deja estructura fina en el espectro [56].
- A máxima potencia hay asimetría espectral por la mayor dispersión en el rojo.
- La calidad del pulso de bombeo (forma gaussiana) controla la planitud del espectro en régimen normal.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Es el referente experimental del régimen del proyecto (SPM + OWB en Si₃N₄ ANDi), pero no de su geometría.** La guía es de 690 nm de espesor y 2.7 µm de ancho, no de 400 nm. La guía del estado del arte la presenta como "el régimen de la guía de 400 nm": debe aclarar que es el mismo régimen con otra sección y con β₂ unas 5 a 20 veces menor que el esperado en 400 nm (+200 a +800 ps²/km).
- **Diferencias cuantitativas clave con el proyecto.** Su β₂ = 44 ps²/km es muy pequeño, su γ = 0.7 W⁻¹m⁻¹ similar al nuestro (≈ 1) y su α = 0.02 dB/cm unas 25 veces menor que los 0.5 dB/cm supuestos. Con β₂ ≈ 500 ps²/km, L_D baja unas 10 veces, z_WB es más corto y el ancho final es menor, porque Δω_max escala con √(γP₀/β₂).
- **Para la GNLSE (paso 6)**, como caso de validación ANDi reproducible: β₂ = 44 ps²/km (más el perfil de la Fig. 1b si se digitaliza), γ = 0.7 W⁻¹m⁻¹, α = 2.09 dB/m, L = 20 cm, sech o gaussiano de 50 fs, E = 8 a 328 pJ, λ₀ = 1560 nm. Debe reproducir el inicio del OWB cerca de 24 pJ y la octava a 328 pJ.
- **Para la coherencia**: copiar el protocolo de 100 realizaciones con medio fotón por modo (Wigner) y |g₁₂| ≈ 1 como resultado esperado en ANDi.

## Frases textuales útiles
- "the implementation in normal dispersion silicon nitride waveguides is challenging as it posses strong requirements in propagation length and losses" (resumen).
- "The measured β2 is equal to 44 ps2/km at the central wavelength, which is 30 ps2/km higher than the obtained in the finite-element simulations" (Sec. 2).
- "The pulse enters the optical wave breaking regime at around 24 pJ" (Sec. 4).
- "The quantum noise is added in the time domain as a Wigner distribution with zero mean value and half a photon standard deviation" (Sec. 4).

## Referencias que vale la pena seguir
- [31] C. Finot, B. Kibler, L. Provost, S. Wabnitz, JOSA B 25, 1938 (2008): wave breaking y formación del continuo coherente en fibras normales; origen de z_WB.
- [33] A. M. Heidt, J. S. Feehan, J. H. V. Price, T. Feurer, JOSA B 34, 764 (2017), DOI 10.1364/JOSAB.34.000764: límites de coherencia en ANDi (Raman y MI de polarización). La versión aceptada está en eprints.soton.ac.uk/410295.
- [30] E. Tagkoudi et al., Opt. Express 29, 21348 (2021): ANDi en el modo TM de Si₃N₄ sin cladding.
- [54] J. Lægsgaard, Opt. Express 15, 16110 (2007): A_eff(ω) en la GNLSE.
- [55] X. Gu et al., Opt. Express 11, 2697 (2003): coherencia del SC.
- [56] A. Rampur et al., Opt. Express 28, 16579 (2020): estructura fina por pulsos no ideales en ANDi.
- [57] Datos crudos en Zenodo, DOI 10.5281/zenodo.6109891.
