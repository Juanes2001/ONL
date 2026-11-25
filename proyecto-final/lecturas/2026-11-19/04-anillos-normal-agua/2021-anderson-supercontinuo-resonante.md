---
titulo: "Photonic chip-based resonant supercontinuum via pulse-driven Kerr microresonator solitons"
autores: "Anderson, M. H.; Bouchand, R.; Liu, J.; Weng, W.; Obrzud, E.; Herr, T.; Kippenberg, T. J."
anio: 2021
revista: "Optica 8, 771"
doi: "10.1364/OPTICA.403302"
arxiv: "1909.00022"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://ar5iv.labs.arxiv.org/html/1909.00022"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [supercontinuo resonante, bombeo pulsado, DKS, peine EO, desincronización, LLE, Si3N4 Damascene]
relevancia_proyecto: media
---

# Anderson 2021: "supercontinuo resonante", un DKS bombeado con pulsos de ~1 ps y ~1 W de pico en SiN (28 GHz, 64 THz)

## Resumen (3–5 líneas)
Un anillo de Si₃N₄ Damascene (2350 × 770 nm, FSR = 27.88 GHz, Q_L ≈ 1.8 × 10⁶, β₂ = −11 fs²/mm) se bombea con pulsos de ~1 ps de un peine electroóptico (EO) a 13.94 GHz, es decir, una vuelta sí y otra no, con 0.6–6 W de pico. Se obtiene un DKS que cubre **64 THz (~600 nm) con ~2200–2300 líneas** y una OD en 1957 nm, con un 2.8 % de eficiencia (8 % en el estado de baja energía). El solitón queda débilmente ligado al pulso y filtra el ruido de frecuencia del bombeo. Bombear de forma asíncrona (d ≠ 0) mejora la coherencia de las líneas lejanas.

## Pregunta y contexto
El supercontinuo en guías necesita nJ y el DKS con bombeo CW es poco eficiente para FSR bajos. ¿Se pueden combinar el realce resonante y la potencia pico de un pulso para obtener un peine ancho con FSR detectable electrónicamente?

## Plataforma / dispositivo
- Si₃N₄ por **proceso fotónico Damascene**. **Sección de 2350 × 770 nm** (770 nm de espesor).
- **D₁/2π = 27.88 GHz**; κ/2π = 110 MHz; **Q_L = (1.8 ± 0.3) × 10⁶**. En la simulación: κ/2π = 100 MHz y κ_ex/2π = 50 MHz (acoplo crítico).
- **D₂/2π = 7.2 kHz** (anómala); **β₂ = −11 fs²/mm** (= −11 ps²/km); D₃/2π ≈ 15 Hz (β₃ = −120 fs³/mm), inferido de la OD en 154 THz con D₄ = 0.

## Métodos
- Bombeo: peine EO a f_eo = 13.94 GHz, comprimido a ~1 ps (1.4 ps sin amplificar); 0.6–6 pJ por pulso; 0.6–6 W de pico (estimado por FROG); potencia media efectiva de 18–180 mW en los estados de un solitón.
- **Numérico:** LLE de campo medio con bombeo pulsado (ec. 2) y término de bombeo F(φ,t) (ec. 3). No incluye β₃ ni órdenes superiores, Raman ni κ(ω). El ruido se obtiene como la transformada de Fourier de las fluctuaciones de fase de las líneas en el tiempo lento. Parámetros:
  - P₀ = 900 mW (24 veces el umbral paramétrico);
  - δω = 6κ;
  - M = 24;
  - β_c = +0.3 ps² (dispersión residual del EO);
  - g/2π = 0.054 Hz.
  El integrador no se especifica.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| DKS de baja energía | ancho a 3 dB de 9.5 THz, ~55 fs (sech²), 8 % de eficiencia | — | Resultados |
| DKS de alta energía | **64 THz (~600 nm)**, ~2300 líneas medibles (1400 a 10 dB), 2.8 % de eficiencia | — | Resultados, Fig. 2 |
| OD | 1957 nm | nm | Resultados |
| Corrimiento Raman del centro | hacia ~1590 nm | nm | Resultados |
| Ancho de línea del batido de f_rep | 1 Hz (limitado por la resolución) | Hz | Fig. 2d |
| Línea en 1908 nm (μ = −1300) | ~7.5 MHz (RF-1) → ~900 kHz (RF-2) | — | Fig. 2g |
| Rango de amarre de d | ~30–50 kHz (simulado: ±50 kHz) | kHz | Figs. 2a, 4 |
| Frecuencia de corte de la transferencia de ruido | ~2 MHz → ~500 kHz en el borde del rango de amarre; ~100 veces menor que el ancho de la cavidad | — | Fig. 4c |

## Ecuaciones clave
- (2) LLE con bombeo pulsado (Métodos):
  $$\frac{\partial A}{\partial t}=\left(i\delta\omega-\frac{\kappa}{2}-i\frac{D_2}{2}\frac{\partial^2}{\partial\phi^2}+ig|A|^2\right)A+\sqrt{\kappa_{ex}}\,F(\phi,t)$$
- (3) Bombeo:
  $$F(\phi,t)=\frac{\sqrt{P_0/\hbar\omega_0}}{M+1}\sum_{\mu=-M/2}^{M/2}e^{i\mu(\phi+\delta\phi(t))}e^{i\hat D_c}$$
  - P₀: potencia pico; M+1: número de líneas del peine EO acopladas;
  - $\hat D_c$: dispersión residual del EO comprimido;
  - δφ(t) = ∫2πδf dt′: fase del bombeo.
- (1) Condición de amarre del solitón: $2\pi d+\partial\phi_S/\partial t=0$, con d = f_eo − FSR la desincronización y φ_S la posición angular del solitón.
- Umbral de existencia del DKS: $|F_c|^2\ge\dfrac{2\kappa^2\delta\omega}{\pi^2 g\kappa_{ex}}$.
- Conversión de dispersión: $\beta_2=-2\pi D_2/(L D_1^3)$ (Métodos), con L la longitud de la vuelta.
- Símbolos comunes: A es el campo (normalizado a número de fotones); δω = ω₀ − ω_p; κ la tasa total; κ_ex la tasa de acoplo; φ el ángulo azimutal; g el coeficiente Kerr por fotón.
- Dispersión integrada: $\omega_\mu-\omega_0-\mu D_1=\sum_{k\ge2}\mu^kD_k/k!$.

## Figuras clave
- **Fig. 1:** comparación entre el SC de guía, el DKS con bombeo CW y el SC resonante; montaje con el peine EO; FROG; foto del chip.
- **Fig. 2:** simulación temporal; espectro de 64 THz; batidos.
- **Fig. 3:** transferencia de ruido simulada con la LLE.
- **Fig. 4:** bombeo asíncrono, experimento y simulación (d = 0–50 kHz).

## Limitaciones y advertencias de los autores
- Simulación sin β₃, Raman ni κ(ω).
- La "potencia media efectiva" no coincide directamente con la energía por la tasa de repetición (contabilidad de acoplo).
- Necesita un peine EO a f_eo = FSR/2 y estabilización.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma la guía**: 64 THz, ~2200 líneas, 28 GHz, Q ≥ 10⁶ y pulsos de ~1 W de pico. Precisión: es SiN de **770 nm** con dispersión **anómala** (β₂ = −11 ps²/km) y Q_L ≈ 1.8 × 10⁶. Bombean cada **dos** vueltas (13.94 GHz).
- Las ecs. (2)–(3) son la forma lista para añadir bombeo pulsado a la LLE del paso 7: basta con cambiar el término √κ_ex F por un peine de M+1 modos en fase.
- La conversión β₂ = −2πD₂/(L D₁³) sirve para pasar del FDE al D₂ de la LLE (equivale a −n_g D₂ / c D₁²).
- Con el anillo en agua (FSR ~1.2 THz, Q ~10⁴) la idea no se traslada sin más: no hay fuentes pulsadas a THz y el realce es bajo.

## Frases textuales útiles
- Definición: "resonant supercontinuum generation, a synthesis between conventional SCG and soliton microcombs" (introducción).
- "requiring pulses with peak powers on the order of single watts" (Fig. 1, Resultados).
- "a smooth, resonant supercontinuum based on dissipative soliton formation, comprising over 2,000 comb teeth" (resumen final).

## Referencias que vale la pena seguir
- Obrzud, Lecomte & Herr, *Nat. Photon.* 11, 600 (2017): bombeo pulsado.
- Anderson, M. H. et al., "Zero dispersion Kerr solitons in optical microresonators", *Nat. Commun.* 13, 4764 (2022), arXiv:2007.14507: 136 THz.
