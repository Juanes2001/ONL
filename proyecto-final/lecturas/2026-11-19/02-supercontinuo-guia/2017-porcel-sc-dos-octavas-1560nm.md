---
titulo: "Two-octave spanning supercontinuum generation in stoichiometric silicon nitride waveguides pumped at telecom wavelengths"
autores: "Porcel, M. A. G.; Schepers, F.; Epping, J. P.; Hellwig, T.; Hoekman, M.; Heideman, R. G.; et al. (van der Slot, Lee, Schmidt, Bratschitsch, Fallnich, Boller)"
anio: 2017
revista: "Opt. Express 25(2), 1542–1554"
doi: "10.1364/OE.25.001542"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/porcel2017.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [supercontinuo, Si3N4 LPCVD, TriPleX, 900 nm, dispersión anómala, modo TM, 1560 nm, láser de fibra de Er, fisión de solitones, ondas dispersivas, GNLSE, n2 de Si3N4, validación]
relevancia_proyecto: media
---

# Porcel 2017: SC de más de 2.2 octavas (526 nm a ≥ 2584 nm) en Si₃N₄ de 1.0 × 0.9 µm (modo TM) bombeado a 1560 nm en régimen anómalo. La GNLSE reproduce la forma del espectro, pero con 3.6 veces menos energía: el n₂ del LPCVD sería unas 3.6 veces menor que el de Ikeda

## Resumen (3–5 líneas)
Guías de Si₃N₄ estequiométrico LPCVD (plataforma de LioniX) en SiO₂, de **0.9 µm de alto** y 0.7–1.3 µm de ancho, con **L = 6 mm**, bombeadas con un láser de fibra de Er (Toptica FemtoFiber Pro) a **1560 nm**, de **120 fs** FWHM y 40 MHz. El modo TM fundamental tiene dispersión anómala en 1560 nm para anchos de más de ~0.8 µm. Con la guía de **1.0 µm** y **1.4 nJ dentro de la guía** (4.7 nJ ante la lente), el SC va de **526 nm** (borde a −30 dB) hasta **al menos 2584 nm**, el límite del OSA: más de 454 THz y más de 2.2 octavas. La dinámica es de fisión de solitones con ondas dispersivas en ≈ 520 nm y 2050–2300 nm. Una GNLSE sin parámetros ajustables (γ = 1.01 W⁻¹m⁻¹ con el n₂ de Ikeda, βₖ hasta el orden 19, choque, sin Raman) reproduce muy bien la forma, pero el umbral de la onda dispersiva sale **3.6 veces más bajo** en energía. Los autores concluyen que el n₂ de su Si₃N₄ LPCVD es unas 3.6 veces menor que 2.4 × 10⁻¹⁵ cm²/W.

## Pregunta y contexto
- En Si₃N₄, el SC se había estudiado sobre todo con bomba cerca de 1 µm (cobertura visible–NIR). Aquí se busca extenderlo al IR medio bombeando en telecomunicaciones (1.5 µm) con un láser de fibra comercial, diseñando la sección para que la dispersión anómala incluya 1560 nm (sec. 1–2).
- Objetivo secundario: calibrar el modelo GNLSE y obtener información sobre el n₂ del Si₃N₄ LPCVD, mal caracterizado: Levy da (1.1–1.2) × 10⁻¹⁵ cm²/W; Ikeda, 2.4 × 10⁻¹⁵ cm²/W en PECVD (sec. 4).

## Plataforma / dispositivo
- Si₃N₄ estequiométrico LPCVD, en SiO₂ (enterrado), de LioniX. Sección con forma real "algo redondeada", tomada de imágenes SEM [36,40] (sec. 2).
- **Alto h = 0.90 µm**; anchos de **0.7 a 1.3 µm** en pasos de 0.1 µm. Chips con 100 guías a 20 µm de paso y **L = 6 mm** (sec. 2).
- **Modo: TM fundamental** (Fig. 1).
- Dispersión: solver FEM vectorial (Fimmwave, Photon Design), con la dispersión material del Si₃N₄ y del SiO₂ tomada de Luke et al. [41]. Definición: $D(\lambda)=-\frac{\lambda}{c}\,n''(\lambda)$, con $D>0$ anómala (sec. 2).
- Pérdida de propagación supuesta: **0.5 dB/cm** (de [40]), es decir, 0.3 dB en 0.6 cm.
- Acoplamiento (guía de 1 µm): transmisión total de −8.7 dB; Fresnel de salida, −0.4 dB; truncamiento en la 2.ª lente, −2.6 dB. De ahí, **acoplamiento de entrada de −5.4 ± 0.6 dB, ≈ 29 %** (sec. 2).

## Métodos
- **Experimento** (Fig. 2): láser a 1560 nm, 40 MHz, hasta 300 mW (7.5 nJ); 120 fs FWHM con producto tiempo-ancho de banda de 0.75, medido con FROG. Acoplamiento con lente asférica de NA 0.55. Salida por fibra lensada hacia dos OSA: ANDO AQ1425 (380–1680 nm, resolución de 2 nm) y Ocean Optics NIRQuest 512 (1200–2584 nm, 6.3 nm), unidos en 1550 nm. Energía ante la lente: 0.3–6.8 nJ, es decir, ≈ 100 pJ–2 nJ dentro de la guía (sec. 2).
- **Simulación** (sec. 4): GNLSE "como en [42]" (Kues et al., Opt. Express 17, 15827 (2009)). La ecuación no se escribe en el artículo.
  - n₂ = **2.4 × 10⁻¹⁵ cm²/W** (Ikeda [44], PECVD), usado "preliminarmente".
  - A_eff por FEM, de donde sale **γ = 1.01 W⁻¹m⁻¹** (guía de 1.0 × 0.9 µm).
  - Dispersión **hasta el orden 19**; los coeficientes no se publican.
  - **Sin Raman estimulado** (justificado por [17,47] y, a posteriori, por la ausencia de autodesplazamiento en frecuencia).
  - **Con término de choque**, que modela la dependencia en frecuencia de n₂ y de A_eff [48]: **τ_shock = 1.9 fs** para 1.0 × 0.9 µm.
  - Pérdida de 0.5 dB/cm.
  - Entrada: espectro de potencia y fase medidos con FROG (no un sech ideal). Sin parámetros de ajuste.
  - Coherencia shot-to-shot calculada (método no detallado).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección | 1.0 (ancho) × 0.9 (alto), Si₃N₄ en SiO₂, modo TM | µm | sec. 2, Fig. 1 |
| Longitud | 6 | mm | sec. 2 |
| Bomba | 1560 nm; 120 fs FWHM; TBP 0.75; 40 MHz | — | sec. 2 |
| Energía del mejor espectro | 4.7 nJ ante la lente → 1.4 nJ en la guía | nJ | sec. 5, Fig. 5 |
| P₀ en la guía (estimada aquí) | ≈ 10 kW (sech², 0.88E/T_FWHM) a 11 kW (gaussiano) | kW | cálculo propio; Brès da 11 kW |
| Ancho | 526 nm (borde a −30 dB) a ≥ 2584 nm (límite del OSA); > 454 THz; > 2.2 octavas | — | sec. 5, Fig. 5 |
| Ancho casi máximo con 2.3 nJ ante la lente | 515–2250 nm a −30 dB | nm | sec. 3, Fig. 3a |
| Centro solitónico | 1170–1750 nm a −20 dB; zona anómala de 900 a 1700 nm (w = 1 µm) | nm | sec. 3 |
| Ondas dispersivas | ≈ 520 nm y 2050–2270 nm (desde 1.8 nJ ante la lente); la roja se desplaza a ≈ 2300 nm por encima de 3.5 nJ | nm | sec. 3 |
| Picos de SPM a baja energía | 1520 y 1590 nm | nm | sec. 3 |
| D(1560 nm), w = 1.0 µm | ≈ +60 a +80 (leído de la Fig. 1, sin tabla) → β₂ ≈ −80 a −100 ps²/km | ps/(nm·km) | Fig. 1 (lectura propia) |
| ZDW, w = 1.0 µm | ≈ 900–920 nm y ≈ 1700 nm | nm | sec. 3, Fig. 1 |
| Ancho mínimo para anomalía en 1560 nm | ≈ 0.8 | µm | sec. 2 |
| γ | 1.01 (con n₂ = 2.4 × 10⁻¹⁵ cm²/W) | W⁻¹m⁻¹ | sec. 4 |
| τ_shock | 1.9 | fs | sec. 4 |
| Coherencia simulada | ≈ 1 en toda la banda por encima de −30 dB | — | sec. 4 |
| Eficiencia de conversión interna (simulada) | ≈ 93 % | — | sec. 4 |
| Umbral de la onda dispersiva azul | experimento: 2.1 nJ ante la lente = 0.61 nJ en la guía; simulación: 0.17 nJ → factor 3.6 | nJ | sec. 4 |
| n₂ inferido (LPCVD) | 3.6× menor que 2.4 × 10⁻¹⁵ cm²/W (≈ 0.67 × 10⁻¹⁵ cm²/W = 6.7 × 10⁻²⁰ m²/W, cálculo propio) y 1.8× menor que el de Levy | cm²/W | sec. 4, 6 |
| Desplazamiento del borde IR | 2.45 nm por nm de ancho (w de 0.7 a 1.0 µm); ≈ 1 nm/nm para w > 1.1 µm | — | sec. 5 |
| Borde IR predicho | 2.6, 2.7, 2.8 y 2.9 µm para w = 1.1, 1.2, 1.3 y 1.4 µm | µm | sec. 5 |

## Ecuaciones clave
El artículo no escribe la GNLSE (remite a Kues et al. 2009 [42]). Las únicas expresiones son:
- Definición del parámetro de dispersión (sec. 2): $D(\lambda)=-\dfrac{\lambda}{c}\,\dfrac{d^2n_{\rm eff}}{d\lambda^2}$, con $D>0$ anómalo. Relación con β₂ (Agrawal): $\beta_2=-\dfrac{\lambda^2}{2\pi c}D$.
- $\gamma=n_2\omega_0/(cA_{\rm eff})$ implícita, con n₂ = 2.4 × 10⁻¹⁵ cm²/W y γ = 1.01 W⁻¹m⁻¹ (sec. 4).

**Parámetros para usarlo como caso de validación de la GNLSE** (todo lo publicado):
- λ₀ = 1560 nm; pulso de 120 fs FWHM, con TBP de 0.75, es decir, **con chirp** (un sech² limitado por transformada tendría 0.315). Lo ideal es usar un sech² de 120 fs y notar la diferencia.
- Energía interna de 0.1–2 nJ; el espectro de la Fig. 5 corresponde a 1.4 nJ (experimento) y la Fig. 3b barre la energía interna simulada.
- **β(ω): no hay coeficientes publicados.** Hay que calcularlos con FDE para una guía de Si₃N₄ de 1.0 × 0.9 µm en SiO₂, **modo TM**, con la dispersión material de Luke et al. 2015 [41], y comparar con la curva de w = 1.0 µm de la Fig. 1: D ≈ +170 ps/(nm·km) en el máximo (≈ 1250 nm), ZDW en ≈ 910 y ≈ 1700 nm. La sección real es redondeada; el rectángulo dará diferencias pequeñas.
- γ = 1.01 W⁻¹m⁻¹; τ_shock = 1.9 fs; α = 0.5 dB/cm; L = 6 mm; **sin Raman** (f_R = 0).
- Criterio de éxito: posiciones de las ondas dispersivas (≈ 520 nm y ≈ 2050–2300 nm) y forma de la Fig. 3b. **Ojo:** con γ = 1.01, la simulación alcanza las mismas formas con unas 3.6 veces menos energía que el experimento. Para comparar con el espectro medido, usar γ ≈ 0.28 W⁻¹m⁻¹ (n₂ efectivo 3.6 veces menor) o dividir la energía interna entre 3.6.

## Figuras clave
- **Fig. 1**: D(λ) entre 500 y 2500 nm, eje de −200 a +200 ps/(nm·km), modo TM, h = 0.9 µm, w de 0.7 a 1.3 µm. Todas las curvas suben desde ZDW₁ ≈ 900 nm hasta un máximo de 100–190 ps/(nm·km) en 1050–1300 nm y bajan; ZDW₂ va de ≈ 1420 nm (w = 0.7) a ≈ 1830 nm (w = 1.3). Una línea roja marca 1560 nm. Inserto: núcleo de Si₃N₄ redondeado en SiO₂.
- **Fig. 2**: montaje experimental (HWP, PBS, lente asférica, fibra lensada, OAPM, dos OSA).
- **Fig. 3**: (a) espectro medido en dB/nm (de −70 a 0) frente a energía ante la lente (0–6 nJ), entre 400 y 2400 nm. (b) Simulación frente a energía interna (0–0.45 nJ). La misma secuencia: SPM → fisión → ondas dispersivas.
- **Fig. 4**: espectros de los 7 anchos con 6.8 nJ, desplazados 80 dB entre sí; el borde IR a −30 dB se desplaza con el ancho.
- **Fig. 5**: espectro de 526 nm a ≥ 2584 nm (454 THz) con 1.4 nJ en la guía de 1 µm.

## Limitaciones y advertencias de los autores
- El borde IR está **limitado por el detector** (2584 nm). Para w ≥ 1.0 µm, el espectro probablemente sigue más allá.
- Discrepancia de energía (factor 3.6) entre simulación y experimento. La atribuyen al n₂ tras descartar el acoplamiento (como mucho un factor 1.3), los modos superiores y la sección transversal (sec. 4).
- Pequeño desfase en el borde azul, atribuido a la dispersión material en longitudes de onda cortas.
- El acoplamiento de entrada (≈ 29 %) es mejorable con tapers.
- La GNLSE no se escribe; los βₖ no se publican.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Frontera normal/anómala.** Con h = 0.9 µm, el TM fundamental es anómalo en 1560 nm desde w ≈ 0.8 µm. Con 400 nm, el proyecto queda en dispersión normal. Sirve de referencia para el `paso03` (barrido de espesor), con la salvedad de que **Porcel usa el modo TM**; hay que comparar con la misma polarización.
- **Caso de validación del FDE**: reproducir la curva de w = 1.0 µm de la Fig. 1 (ZDW en ≈ 910 y ≈ 1700 nm; D ≈ +60 a +80 ps/(nm·km) en 1560 nm, lectura de la figura). Valida el modelo de material (Luke 2015) y el mallado.
- **Caso de validación de la GNLSE** (régimen anómalo, complementario al ANDi): ver los parámetros en "Ecuaciones clave". Es útil porque la bomba (1560 nm) y el material coinciden con el proyecto.
- **n₂ del Si₃N₄ LPCVD.** Es un aviso fuerte: con su ajuste, el n₂ efectivo sería ≈ 0.67 × 10⁻¹⁵ cm²/W (6.7 × 10⁻²⁰ m²/W), unas 3.6 veces menor que 2.4 × 10⁻¹⁹ m²/W. Otros grupos miden 2.4–2.5 × 10⁻¹⁹ m²/W; conviene contrastarlo con las fichas de `01-propiedades-material`. Si la guía o `seccion_v1` usan 2.4 × 10⁻¹⁹ m²/W, conviene un caso de sensibilidad con n₂ ÷ 3.6 (γ de 0.97 a ≈ 0.27 W⁻¹m⁻¹).
- **Raman despreciado y choque incluido** con τ_shock calculado a partir de A_eff(ω) (1.9 fs frente a 1/ω₀ = 0.83 fs): es un precedente para modelar Si₃N₄ sin Raman.
- **Confirmaciones respecto de la guía.** "526 nm a más de 2.6 µm en una guía de 1.0 × 0.9 µm, con 120 fs y 1.4 nJ" es correcto, con un matiz: el borde IR medido es **2584 nm (≥ 2.584 µm)**, no "> 2.6 µm"; los autores dicen que "se extiende al menos hasta 2.6 µm, el límite instrumental". Brès 2023 (Tabla 4) da 0.526–2.584 µm, que coincide con el original. La γ de Brès (1 W⁻¹m⁻¹) es el 1.01 redondeado. Los 5.4 dB por faceta de Brès son solo de entrada (la salida suma 3.0 dB). La guía dice que la tabla da los "parámetros para validar la GNLSE": **no hay βₖ publicados**, hay que recalcularlos.

## Frases textuales útiles
- (Sec. 4) "we calculated a shock time scale of 1.9 fs."
- (Sec. 4) "the nonlinear refractive index for our waveguides appears to be about 3.6-times smaller than the previously reported value for PECVD-grown silicon nitride [44] and about 1.8-times smaller than the value reported for LPCVD-grown Si3N4".
- (Sec. 4) "The dispersion was included to high precision, up to the 19th order. A contribution from stimulated Raman emission to the nonlinearity was neglected".
- (Sec. 4) "We found a near unity degree of coherence for the entire spectral range that has a larger than -30 dB relative spectral power density."

## Referencias que vale la pena seguir
- [36] J. P. Epping et al., Opt. Express 23, 19596 (2015): SC en la misma plataforma bombeado a 1064 nm.
- [40] J. P. Epping et al., Opt. Express 23, 642 (2015): guías de Si₃N₄ de alto confinamiento; origen de los 0.5 dB/cm.
- [41] K. Luke et al., Opt. Lett. 40, 4823 (2015): dispersión material del Si₃N₄ usada.
- [42] M. Kues et al., Opt. Express 17, 15827 (2009): modelo GNLSE usado.
- [43] J. S. Levy, tesis doctoral, Cornell (2011): n₂ de LPCVD de (1.1–1.2) × 10⁻¹⁵ cm²/W.
- [44] K. Ikeda et al., Opt. Express 16, 12987 (2008): n₂ = 2.4 × 10⁻¹⁵ cm²/W (PECVD).
- [48] N. Karasawa et al., IEEE JQE 37, 398 (2001): término de choque con A_eff(ω).
- [50] J. P. Epping, tesis doctoral, U. Twente (2015): ingeniería de dispersión en Si₃N₄.
- [54] D. Grassani et al., FiO 2016: SC en el IR medio en SiN bombeado a 1.55 µm.
