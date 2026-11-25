---
titulo: "Platicon microcomb generation using laser self-injection locking"
autores: "Lihachev, G.; Weng, W.; Liu, J.; Chang, L.; Guo, J.; He, J.; Wang, R. N.; Anderson, M. H.; Liu, Y.; Bowers, J. E.; Kippenberg, T. J."
anio: 2022
revista: "Nat. Commun. 13, 1771"
doi: "10.1038/s41467-022-29431-0"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8975808/fullTextXML (PMC8975808)"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [platicones, self-injection locking, DFB, dispersión normal, Si3N4 530 nm, D2, eficiencia de conversión]
relevancia_proyecto: alta
---

# Lihachev 2022: platicones en SiN normal (530 nm) arrancados por self-injection locking de un DFB

## Resumen (3–5 líneas)
Un láser DFB comercial de 1556 nm se amarra por self-injection locking a un anillo de Si₃N₄ de 2.00 µm × 530 nm, R = 900 µm (FSR = 26.2 GHz), con **D₂/2π = −59.9 kHz** (normal) y Q₀ = 10⁷. El amarre lo dispara la retrodispersión Rayleigh. El sistema entra en estados de platicón (1, 2, 3 y 4 FSR, cristales perfectos) solo variando la corriente del láser. La conversión es de **4 % de láser a peine (con las pérdidas de acoplo) y de ≈40 % deducido en el chip**. Un modelo que acopla las ecuaciones de tasa del láser con la LLE reproduce el fenómeno.

## Pregunta y contexto
En dispersión normal, el régimen estable de los platicones en desintonía es estrecho y difícil de alcanzar barriendo un láser CW. ¿Puede el self-injection locking estabilizar ese régimen sin modulación del bombeo ni cruces de modos?

## Plataforma / dispositivo
- Si₃N₄ LPCVD fabricado en CMi, EPFL (Damascene, por el grupo de Kippenberg). **Ancho 2.00 µm, alto 530 nm, R = 900 µm.** Es una guía de alto confinamiento.
- ω₀/2π = 192.62 THz; **D₁/2π = 26.2 GHz** (FSR); **D₂/2π = −59.9 kHz**; también hay D₃, D₄ y cruces evitados de modos (Fig. 1d).
- κ₀/2π = 19 MHz, el valor más probable en 2414 resonancias → **Q₀ = 1 × 10⁷**. Anillo sobreacoplado.
- Retroreflexión del 15 % → β = δ/κ ≈ 0.3, con δ la tasa de acoplo por retrodispersión y κ la tasa de pérdida cargada.
- Láser: DFB de 1556 nm, hasta 100 mW de salida; acoplado a tope (edge-coupled) al taper inverso; hasta 20 mW en el bus.

## Métodos
- Experimento: espectroscopía de diodo asistida por peine (dispersión y anchos de línea, 1500–1630 nm), ruido de fase SSB, espectroscopía de batidos y autocorrelación por SHG no colineal en BBO.
- Numérico: ecuaciones de tasa del láser semiconductor acopladas a la **LLE modificada**. Solo el modo central bombeado tiene retrodispersión (modelo más simple que el de la ref. 63). Las ecuaciones y los parámetros están en la **Información Suplementaria**, no en el texto principal.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| D₂/2π | −59.9 | kHz | Fig. 1d |
| D₁/2π (FSR) | 26.2 | GHz | Fig. 1d |
| n_g derivado (c / 2πR·FSR) | ≈ 2.02 | — | derivado |
| β₂ derivado (−n_g D₂ / c D₁²) | ≈ +94 | ps²/km | derivado |
| Q₀ | 1 × 10⁷ (κ₀/2π = 19 MHz) | — | Fig. 1e |
| Potencia en el bus | hasta 20 mW | mW | texto |
| Salida del DFB usada | ≈10 mW → peine fuera del chip ≈0.4 mW (4 %) | mW | texto |
| Transmisión de la guía (acoplos) | 10 % | — | texto |
| Eficiencia de conversión **en el chip** (deducida) | **≈40 %** (~100× la de un DKS con FSR similar) | — | texto |
| Rango de amarre | 13.3 GHz (estimado de barridos: 15.6 GHz) | GHz | Fig. 3g–h |
| Movimiento de la frecuencia del láser amarrado | 160 MHz | MHz | Fig. 3g |
| Ruido de fase de f_rep | > −40 dBc/Hz a 1 kHz, pendiente de 30 dB/dec | — | Fig. 2c |
| Autocorrelación del cristal de 4 platicones | periodo de 9.6 ps (104.8 GHz); pico de ~4.3 ps | ps | Fig. 4e |
| Simulación: desintonía tras el amarre | ~+150 MHz; rango amarrado > 2.5 GHz | MHz | Fig. 5 |

## Ecuaciones clave
- Dispersión integrada (Resultados):
  $$D_{\rm int}(\mu)=\omega_\mu-\omega_0-\mu D_1=\frac{D_2\mu^2}{2}+\frac{D_3\mu^3}{6}+\frac{D_4\mu^4}{24}+\dots$$
  D₂ < 0 es normal.
- Acoplo por retrodispersión normalizado: β = δ/κ.
- El modelo láser + LLE está en la Información Suplementaria; el texto principal no tiene ecuaciones numeradas.

## Figuras clave
- **Fig. 1d:** D_int medido de 1500 a 1630 nm, una parábola negativa; abajo, la desviación respecto a D₂μ²/2 con cruces de modos.
- **Fig. 1e:** histograma de κ₀/2π, con pico en 19 MHz.
- **Fig. 2a:** espectro del platicón de 1 FSR (26.2 GHz), asimétrico.
- **Fig. 3:** estados de 3, 1 y 2 FSR al bajar la corriente. Transmisión y potencia del peine contra corriente; espectrograma de batidos.
- **Fig. 5:** simulación: intensidad intracavidad contra ángulo y tiempo (μs). El platicón nace de dos frentes de conmutación.

## Limitaciones y advertencias de los autores
- Los platicones tienen un espectro estrecho comparado con los DKS.
- La asimetría y la variación de potencia entre líneas vienen de la dispersión de orden superior y de la inestabilidad de la desintonía.
- El ruido de fase de f_rep es alto.
- El 40 % es una deducción "on-chip". Lo medido fue 4 % porque la transmisión es del 10 %.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Verificación de la afirmación sobre el espesor**, copiada textual: "Anomalous GVD necessitates Si3N4 film thickness exceeding 600 nm at telecommunication bands." Y: "commercial Si3N4 foundry processes, where LPCVD Si3N4 films with thickness below 400 nm are offered" (ref. 29: Muñoz et al., *IEEE JSTQE* 25, 2019). Además, las películas LPCVD se agrietan por encima de ~500 nm. **Confirma la guía**: el SiN de 400 nm de la fundición es justamente el caso normal.
- **Corrección a la guía:** la guía dice "≈30 % de eficiencia". El artículo da **4 % medido (de láser a peine, fuera del chip) y ≈40 % deducido en el chip**. Debe decir "≈40 % en el chip (4 % de punta a punta)".
- Referencia para la LLE: D₂/2π = −59.9 kHz con FSR = 26.2 GHz, equivalente a β₂ ≈ +94 ps²/km. Para la guía de 400 nm (β₂ ~ +500 ps²/km) el cociente es ≈ 5×.
- Necesitan Q₀ = 10⁷. Con agua (Q ~ 10⁴), este mecanismo no aplica.

## Frases textuales útiles
- "Anomalous GVD necessitates Si3N4 film thickness exceeding 600 nm at telecommunication bands." (Introducción)
- "film cracks often occur when the film thickness exceeds 500 nm" (Introducción).
- "commercial Si3N4 foundry processes, where LPCVD Si3N4 films with thickness below 400 nm are offered" (Introducción).
- "we deduce that the on-chip microcomb conversion efficiency reaches 40%" (Resultados).

## Referencias que vale la pena seguir
- Ref. 29: Muñoz, P. et al., "Foundry developments toward silicon nitride photonics from visible to the mid-infrared", *IEEE J. Sel. Top. Quantum Electron.* 25 (2019).
- Ref. 39: Kim, B. Y. et al., *Opt. Lett.* 44, 4475 (2019): eficiencia de los peines normales.
- Ref. 41: Lobanov et al., *Opt. Express* 23, 7713 (2015): platicones.
- Ref. 63: Kondratiev, N. M. et al., *Opt. Express* 28, 38892 (2020): pulsos solitónicos con self-injection locking en GVD normal y anómala (modelo completo).
- Ref. 64: Wang, H. et al., "Self-regulating soliton domain walls in microresonators", arXiv:2103.10422 (2021): estabilidad de los platicones con self-injection locking.
- Ref. 59: Voloshin, A. S. et al., *Nat. Commun.* 12, 235 (2021): dinámica del self-injection locking con efecto Kerr.
