---
titulo: "Mode-locked dark pulse Kerr combs in normal-dispersion microresonators"
autores: "Xue, X.; Xuan, Y.; Liu, Y.; Wang, P.-H.; Chen, S.; Wang, J.; Leaird, D. E.; Qi, M.; Weiner, A. M."
anio: 2015
revista: "Nat. Photon. 9, 594–600"
doi: "10.1038/nphoton.2015.137"
arxiv: "1404.2865"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/1404.2865"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [pulsos oscuros, dispersión normal, cruce de modos, LLE, split-step, Si3N4, puerto drop]
relevancia_proyecto: alta
---

# Xue 2015: pulsos oscuros en dispersión normal, arrancados por un cruce de modos y modelados con una LLE con desfases por modo

## Resumen (3–5 líneas)
En anillos de Si₃N₄ de 550 nm × 2 µm (R = 100 µm, β₂ ≈ +190 ps²/km, Q_L ≈ 8 × 10⁵) se generan peines con amarre de modos (mode-locked) cuyo campo intracavidad es un **pulso oscuro**. El arranque lo da la interacción con otra familia de modos: desplaza ciertas resonancias, crea una dispersión anómala local y habilita la inestabilidad modulacional (MI). El camino es **determinista**: 20 barridos dan trazas idénticas. La simulación usa la LLE estándar resuelta con split-step, con desfases adicionales en los modos acoplados.

## Pregunta y contexto
En dispersión normal, con bombeo CW por el lado azul, el campo queda en la rama superior de la biestabilidad, donde no hay MI. ¿Cómo se excitan entonces los pulsos oscuros, y cómo se caracterizan en el tiempo?

## Plataforma / dispositivo
- 3 µm de óxido térmico; **Si₃N₄ LPCVD de 550 nm** depositado a 800 °C; litografía por haz de electrones con HSQ; RIE; 3.5 µm de LTO como cladding superior; recocido a 1100 °C en N₂ (Métodos).
- Sección de la guía del anillo: **2 µm × 550 nm**; **R = 100 µm**; bus de 1 µm.
- Gap de 300 nm (dispositivo de la Fig. 1a, con microcalefactor de Au/Cr) y de 500 nm (dispositivo de la Fig. 3a, con puerto drop).
- Microcalefactor de 291 Ω y 0.82 nm/W (la segunda familia de modos se sintoniza a 0.79 nm/W).
- **FSR = 231.3 GHz**; ancho de resonancia cargado de 250 MHz → **Q_L ≈ 7.7 × 10⁵** (Fig. 1).
- Dispositivo con drop (Fig. 3): **Q_L ≈ 8.6 × 10⁵**.

## Métodos
- Experimento: dispersión medida con espectroscopía asistida por un peine. El modelado de pulsos se hace línea por línea (WaveShaper 1000S) y se mide autocorrelación o correlación cruzada. La forma de onda intracavidad se reconstruye desde el **puerto drop**.
- Numérico (Métodos y Supl. §2): **LLE de campo medio** (Haelterman 1992; Coen 2013) resuelta con **split-step Fourier**.
  - La interacción de modos se incluye **aplicando un desfase adicional por vuelta a los modos μ = 1 y μ = 2 en el paso de frecuencia** del split-step (refs. 38–39 del artículo).
  - El desfase φ_μ y el corrimiento de resonancia Δf_μ se relacionan por $\phi_\mu = 2\pi\,\Delta f_\mu/\mathrm{FSR}$ (= Δω_μ t_R). La fórmula exacta no se pudo extraer del PDF; esta es la relación dimensionalmente consistente.
  - Condición inicial: solución CW de la rama superior más ruido de ~1 pW por modo.
  - La desintonía y los corrimientos de modo se cambian por etapas para imitar la dinámica térmica.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| β₂ medido (dispositivo de la Fig. 1) | 190.7 ± 8.4 | ps²/km | Fig. 1b, texto |
| β₂ medido (dispositivo de la Fig. 3) | 186.9 ± 7.3 | ps²/km | Fig. 3b |
| D₂/2π (dispositivo de la Fig. 1; texto: ≈ −10 MHz) | ≈ −9.3 (calculado con n_g = 2.06) | MHz | derivado |
| FSR | 231.3 | GHz | texto |
| Q_L | 7.7 × 10⁵ y 8.6 × 10⁵ | — | Figs. 1 y 3 |
| Bomba (Fig. 1) | 1549.3 nm; ≈1.7 W fuera del chip, con ≈3 dB por faceta (≈0.85 W en el bus) | — | texto |
| Bomba (Fig. 3, con drop) | ≈1 W | W | texto |
| Primeras líneas (Fig. 1d I) | a 54 FSR del bombeo | — | texto |
| Pulso comprimido tras el modelado | autocorrelación de ~318 fs → pulso de ~220 fs | fs | Fig. 2c |
| Ancho del pulso oscuro (correlación cruzada) | ~700 fs (simulación: ~800 fs) | fs | Fig. 4 |
| Pulso oscuro del dispositivo de la Fig. 1 (simulación, Supl.) | ~1.1 ps | ps | Supl. §5 |
| γ estimado | ≈ 0.89 | W⁻¹m⁻¹ | Métodos |
| n₂ usado | 2.4 × 10⁻¹⁹ | m²/W | Métodos |
| A_eff | 1.1 × 10⁻¹² | m² | Métodos |
| f₀ | 1.95 × 10¹⁴ | Hz | Métodos |
| Pérdida por vuelta α; acoplo θ (lectura del PDF) | 3.10 × 10⁻³; 1.93 × 10⁻³ | — | Métodos |
| Simulación 1-FSR (bombeo en μ = 1) | 0.4 W; desintonía de fase inicial 1.2 × 10⁻² rad; corrimientos de μ = 1, 2 de 130 y 230 MHz → luego 1.4 × 10⁻² rad (100/100 MHz) en t = 45 ns → luego 1.85 × 10⁻² rad (80 MHz, …) en t = 105 ns | — | Métodos, Fig. 5 |
| Simulación 2-FSR (bombeo en μ = 0) | 0.3 W; 1.95 × 10⁻² rad → 2.15 × 10⁻² rad en t = 200 ns | — | Métodos |
| Simulación del dispositivo de la Fig. 1 | 0.3 W; desfase de −0.815 rad por vuelta en los modos −54 y −55, que se apaga a los 60 ns → pulso oscuro estable | — | Supl. §5 |

(Las cifras de α, θ y desintonías se leyeron de un PDF con símbolos dañados; el γ y el Q son coherentes con ellas.)

## Ecuaciones clave
- LLE de campo medio (Supl. ec. S1, forma de Coen et al. 2013):
  $$t_R\frac{\partial E(t,\tau)}{\partial t}=\left[-\alpha-i\delta_0-i\frac{L\beta_2}{2}\frac{\partial^2}{\partial\tau^2}+i\gamma L|E|^2\right]E+\sqrt{\theta}\,E_{\rm in}$$
  - E: campo intracavidad; t: tiempo lento; τ: tiempo rápido; t_R: tiempo de vuelta.
  - α = (α_i + θ)/2: pérdida de amplitud por vuelta, con α_i la pérdida intrínseca (absorción y esparcimiento) y θ el acoplo de potencia al bus.
  - δ₀ = t_R(ω₀ − ω_p): desintonía de fase; L: longitud de la vuelta; β₂: GVD; γ: coeficiente Kerr; E_in: campo de bombeo.
  - Versión normalizada en las ecs. S2–S10.
- Convención de signos: la LLE usa $e^{-i\omega t}$ (convención física), mientras que los datos experimentales usan la convención de óptica ultrarrápida. El artículo advierte que **los signos de fase espectral se invierten al comparar**.
- Dispersión integrada (Fig. 1b): $D_{\rm int}=\omega_\mu-\omega_0-D_1\mu \approx D_2\mu^2/2$, con $D_2=-\frac{c}{n}D_1^2\beta_2$. Es negativa (parábola convexa) en dispersión normal.
- Estados CW (Supl. ec. S11): la cúbica de Haelterman. Los glifos no se pudieron extraer; en la forma normalizada estándar es $Y=X\left[(\Delta-X)^2+1\right]$, con biestabilidad (curva en S) para Δ > √3. La rama de pendiente negativa es inestable.

## Figuras clave
- **Fig. 1:** b) D_int medido, parábola negativa. d) Evolución del peine al bajar el voltaje del calefactor (7.95 → 7.73 → 7.34 V): líneas primarias → breather (pico de RF en ~700 MHz) → estado de bajo ruido. f) La banda lateral larga queda anclada al mover el bombeo 12 FSR: es la firma del cruce de modos.
- **Fig. 2:** peine sintonizable de 1549 a 1550.4 nm; compresión a ~220 fs; reconstrucción de pulsos oscuros cuadrados con bordes chirpeados.
- **Fig. 3:** dispositivo con drop. Saltos de resonancia en μ = 1, 2. Escalones de potencia en el drop; 20 barridos superpuestos idénticos.
- **Fig. 5:** simulación LLE del peine contra el tiempo lento (ns): breather → pulso oscuro estable (uno por vuelta en 1-FSR, dos en 2-FSR).

## Limitaciones y advertencias de los autores
- La interacción de modos cambia dinámicamente con la desintonía térmica y Kerr, y no se puede medir durante la generación. Por eso los corrimientos se ajustan a mano en la simulación.
- El pulso oscuro tiene estructura compleja (ondulaciones chirpeadas).
- El peine ancho estable no está gobernado por el cruce de modos: este solo lo arranca.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Plantilla para la LLE add-drop del paso 7:** split-step con la ec. S1; el cruce de modos entra como un desfase extra $\phi_\mu=2\pi\Delta f_\mu/\mathrm{FSR}$ sobre modos concretos en el paso lineal. Valores de prueba: Δf ≈ 80–230 MHz en μ = 1, 2; desintonía de 0.012–0.0215 rad; 0.3–0.4 W con Q_L ≈ 8 × 10⁵.
- **Corrección a la guía:** con β₂ ≈ +500 ps²/km (estimado para 400 nm), el cociente frente a Xue (≈ 190 ps²/km) es **≈ 2.6×**, no "cuatro a diez veces". Frente a Lihachev (≈ 94 ps²/km) es ≈ 5×.
- **Corrección a la guía:** la potencia no fue de 20–200 mW. Xue usó **≈ 0.85–1 W en el bus** (1.7 W fuera del chip) con Q_L ≈ 8 × 10⁵.
- El puerto drop se usó para reconstruir el campo intracavidad: apoya el uso del drop para validar.

## Frases textuales útiles
- "dark solitons can be excited with the aid of mode interactions in microresonators which are constructed of normal dispersion waveguides" (introducción).
- "The mode interaction is taken into account by applying additional phase shifts to mode 1 and mode 2 in the frequency domain step of the split-step Fourier routine" (Métodos).
- "the intracavity energy does not change too much after dark solitons are formed; thus there is no severe thermal instability problem" (discusión).

## Referencias que vale la pena seguir
- Liu, Y. et al., *Optica* 1, 137 (2014), doi:10.1364/OPTICA.1.000137: acoplo de modos en anillos de SiN normales.
- Coen, S. et al., *Opt. Lett.* 38, 37 (2013): LLE generalizada.
- Haelterman, Trillo & Wabnitz, *Opt. Commun.* 91, 401 (1992).
- Xue, X. et al., *Laser Photon. Rev.* 9, L23 (2015), doi:10.1002/lpor.201500107: interacción de modos controlable.
