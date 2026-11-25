---
titulo: "Ultrabroadband supercontinuum generation in a CMOS-compatible platform"
autores: "Halir, R.; Okawachi, Y.; Levy, J. S.; Foster, M. A.; Lipson, M.; Gaeta, A. L."
anio: 2012
revista: "Opt. Lett. 37(10), 1685–1687"
doi: "10.1364/OL.37.001685"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/halir2012.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [primer SC en SiN, Si3N4, dispersión anómala, 1.6 octavas, OPO, ondas dispersivas, GNEE, sin Raman]
relevancia_proyecto: baja
---

# Halir 2012: primer SC ancho en SiN. 665–2025 nm (1.6 octavas, −30 dB) con 160 pJ, en una guía de 1100 × 720 nm y 4.3 cm bombeada a 1335 nm en régimen anómalo

## Resumen (3–5 líneas)
SC de 1.6 octavas en guías de Si₃N₄ compatibles con CMOS: de 665 a 2025 nm a −30 dB y 1435 nm desde el piso de ruido. La guía mide 1100 nm de ancho por 720 nm de alto y 4.3 cm de largo, con γ = 1.2 W⁻¹m⁻¹ y 0.8 dB/cm. La bomba es un OPO de unos 200 fs y 80 MHz a 1335 nm, en dispersión anómala, con 160 pJ en la guía. La dinámica es de compresión por efecto solitón y dos ondas dispersivas: A ≈ 710 nm, fija, y B ≈ 1800 nm y más, que se corre al rojo con la energía. Una GNEE sin Raman y sin parámetros libres reproduce la evolución.

## Pregunta y contexto
Obtener el SC más ancho en un chip compatible con CMOS. Antecedentes que citan:
- calcogenuros, con γ ≈ 10 W⁻¹m⁻¹ y 750 nm de SC, pero no compatibles con CMOS;
- PPLN, 2.75 octavas;
- Si, con γ ≈ 10² W⁻¹m⁻¹ pero limitado por TPA (0.74 octavas cerca de 2 µm);
- vidrio de índice alto (Hydex), con γ ≈ 1.2 W⁻¹m⁻¹ y más de 350 nm, pero con 45 cm de guía.

El SiN tiene γ ≈ 1 W⁻¹m⁻¹ y no sufre TPA (ref. 15, Levy 2009).

## Plataforma / dispositivo
- Si₃N₄ depositado; litografía por haz de electrones "como en [15]" (Levy et al., Nat. Photon. 4, 37). El texto no especifica el revestimiento ni el método de depósito.
- **Sección: 1100 nm de ancho × 720 nm de alto** (p. 1685 y pie de la Fig. 1); modo TE fundamental.
- L = **4.3 cm**; γ = **1.2 W⁻¹m⁻¹** (p. 1686).
- Pérdida de propagación medida: **0.8 dB/cm**. Acoplamiento lente-guía: **−8.3 dB** (p. 1686).
- Dispersión simulada (Fig. 1, curva de 1100 nm; lectura propia de la figura):
  - D máxima ≈ +100 ps/nm/km cerca de 1120 nm;
  - ZDW ≈ 890 nm y ≈ 1400 nm;
  - **D(1335 nm) ≈ +35 ps/nm/km**, anómala, es decir, β₂ ≈ −33 ps²/km. No dan ningún valor numérico de D ni de β₂ en el texto.

## Métodos
- **Experimento** (Fig. 2):
  - OPO "near 1300 nm", unos 200 fs, 80 MHz;
  - acoplamiento al chip en espacio libre con una lente asférica; energía controlada con filtros de densidad neutra; polarización cuasi-TE con λ/2 y polarizador;
  - salida por fibra lenticular a dos OSA (600–1700 nm y 1200–2400 nm) con filtros pasa-largos.
- **Bomba**: el texto la sitúa en **1335 nm** ("We use a 1100 nm wide waveguide and a pump wavelength of 1335 nm", p. 1685). "Near 1300 nm" y "1.3 µm" son redondeos del mismo OPO.
- **Simulación**: GNEE (*generalized nonlinear envelope equation*, Genty et al. 2007, ref. 20).
  - Incluye pérdida, GVD a todos los órdenes, SPM, **generación de tercer armónico** y autoempinamiento.
  - **No incluye el Raman.**
  - Usa los parámetros de la guía, sin parámetros libres.
- **Ajuste de fase de las ondas dispersivas**: ec. (2) de Foster et al. 2008 (ref. 21), con la potencia pico aumentada por la compresión previa por efecto solitón. La ecuación no se reproduce en el artículo.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección | 1100 × 720 | nm | p. 1685, Fig. 1 |
| L | 4.3 | cm | p. 1686 |
| γ | 1.2 | W⁻¹m⁻¹ | resumen, p. 1686 |
| Pérdida de propagación | 0.8 | dB/cm | p. 1686 |
| Pérdida de acoplamiento | 8.3 | dB | p. 1686 |
| λ de bomba | 1335 (OPO "near 1300 nm") | nm | p. 1685–1686 |
| Duración | ≈ 200 (no dicen si es FWHM ni la forma) | fs | p. 1686 |
| Tasa de repetición | 80 | MHz | p. 1686 |
| D(1335 nm) | ≈ +35 (anómala; lectura propia de la Fig. 1) | ps/nm/km | Fig. 1 |
| ZDW (w = 1100 nm) | ≈ 890 y ≈ 1400 (lectura propia) | nm | Fig. 1 |
| 2.8 pJ | sin ensanchamiento | — | Fig. 3 |
| ≤ 19 pJ | ensanchamiento por SPM | — | Fig. 3 |
| 33 pJ | aparece la onda dispersiva B ≈ 1800 nm | — | Fig. 3 |
| 58 pJ | aparece la onda dispersiva A ≈ 710 nm (fija, visible como brillo rojo) | — | Fig. 3 |
| Energía máxima en la guía | 160 | pJ | Fig. 3, p. 1686 |
| Ancho a 160 pJ | 665–2025 nm a −30 dB, es decir, 1360 nm (1.6 octavas); 1435 nm desde el piso de ruido | nm | Fig. 3, p. 1686 |
| Bandas útiles para f-2f | ≈ 710 nm y ≈ 1420 nm | nm | p. 1686 |
| Potencia pico | **no la da el artículo**. Estimación sech² propia: 0.881 × 160 pJ / 200 fs ≈ 705 W | W | — |

Estimaciones propias, no del artículo: T₀ ≈ 200/1.763 ≈ 113 fs, L_D ≈ 0.39 m, L_NL ≈ 1.2 mm, N ≈ 18 y L_fiss ≈ L_D/N ≈ 2 cm, menor que los 4.3 cm de la guía.

## Ecuaciones clave
El artículo no escribe ecuaciones propias. Remite a la GNEE de Genty et al., Opt. Express 15, 5382 (2007), y a la ec. (2) de Foster et al., Opt. Express 16, 1300 (2008), para el ajuste de fase de las ondas dispersivas.

## Figuras clave
- **Fig. 1**: D (ps/nm/km, de −150 a 100) contra λ (800–1600 nm) del modo TE para h = 720 nm y w = 1100, 1200, 1300 y 1400 nm. Al aumentar el ancho, la segunda ZDW se mueve al rojo: a ≈ 1400 nm con 1100 nm de ancho, más allá de 1600 nm con 1400 nm.
- **Fig. 2**: montaje (OPO, atenuador, control de polarización, objetivo, guía, OSA). La foto ampliada muestra el brillo rojo de la onda dispersiva A.
- **Fig. 3**: espectros medidos (500–2500 nm, 20 dB/div, desplazados 20 dB) para 2.8, 19, 33, 58, 86 y 160 pJ. Las líneas A (≈ 710 nm, fija) y B (≈ 1800 nm, se corre al rojo) marcan las ondas dispersivas. La figura anota "1360 nm at −30 dB".
- **Fig. 4**: evolución espectral simulada contra la energía (0–160 pJ), con escala de 0 a −50 dB. Las líneas discontinuas marcan el ajuste de fase y los círculos los picos medidos. B coincide; A se predice más azul que la medida.

## Limitaciones y advertencias de los autores
- La onda dispersiva corta se predice más azul que la medida. Lo atribuyen a la incertidumbre en la dispersión del material del SiN depositado.
- El corrimiento de B no se debe al autocorrimiento Raman: lo explica el ajuste de fase sin Raman.
- El espectro no es plano.
- A 160 pJ, un leve desalineamiento de la fibra de salida reduce la potencia medida, pero no cambia la forma del espectro. Eso confirma que no hay ensanchamiento dentro de la fibra colectora.
- No miden la coherencia.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Es una referencia histórica de régimen **anómalo**, con 720 nm de espesor, bomba a 1335 nm y fisión con ondas dispersivas. No aporta valores para la simulación del régimen normal a 1550 nm.
- Sí sirve como precedente de modelo: la GNEE **sin Raman** reproduce un SC en SiN sin parámetros libres. Eso apoya el caso base f_R = 0 de la guía.
- **Contra la guía**: la tabla de la guía (línea 166) deja la geometría en "—". Se puede completar con "1100 × 720 nm, 4.3 cm, 0.8 dB/cm, 1335 nm (OPO, ~200 fs)". El "665–2025 nm con 160 pJ" de la guía está **confirmado**.
- **Discrepancias de las fuentes secundarias, resueltas con el original:**
  - **λ de bomba: 1335 nm** (Brès 2023, Tabla 4, correcto). El "1300 nm" de Mbonde 2023 es el "near 1300 nm" del OPO, un redondeo.
  - **Pérdida: 0.8 dB/cm** (Mbonde, correcto). El 0.2 dB/cm de Brès es un **error**.
  - **Acoplamiento: 8.3 dB** (Brès, correcto).
  - **Potencia pico: el artículo no la da.** Los 704 W de Mbonde coinciden con la estimación sech² 0.881·E/τ (≈ 705 W). Los 900 W de Brès no se pueden derivar del texto. Los 14.4 mW de Brès tampoco cuadran con 160 pJ × 80 MHz = 12.8 mW.
  - **Ancho**: 1100 nm (Brès dice 1.1 µm × 0.72 µm, correcto).

## Frases textuales útiles
- "We use a 1100 nm wide waveguide and a pump wavelength of 1335 nm" (p. 1685).
- "The coupling loss from the lens to the waveguide is −8.3 dB, and the waveguide propagation losses are measured to be 0.8 dB/cm" (p. 1686).
- "At the maximum available pulse energy of 160 pJ, the supercontinuum extends over 1.6 octaves from 665 nm to 2025 nm at −30 dB, and over 1435 nm when measured from the noise level" (p. 1686).
- "The contributions from the Raman effect are not included. These simulations are carried out using the silicon nitride waveguide characteristics with no free parameters" (p. 1686).
- "silicon nitride […] does not suffer from the effects of TPA at communication wavelengths" (p. 1687).

## Referencias que vale la pena seguir
- [15] Levy et al., Nat. Photon. 4, 37 (2009): fabricación de las guías de SiN y OPO en chip.
- [19] Turner et al., Opt. Express 14, 4357 (2006): ingeniería de dispersión en SiN.
- [20] Genty, Kinsler, Kibler y Dudley, Opt. Express 15, 5382 (2007): la GNEE, que incluye el THG.
- [21] Foster, Turner, Lipson y Gaeta, Opt. Express 16, 1300 (2008): ajuste de fase de las ondas dispersivas en guías.
- [16] Dudley, Genty y Coen, RMP 78, 1135 (2006).
