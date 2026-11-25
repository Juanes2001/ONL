---
titulo: "Broadband cavity-enhanced Kerr Comb spectroscopy on Chip"
autores: "Diakonov, A.; Khrizman, K.; Zano, E.; Stern, L."
anio: 2024
revista: "npj Nanophotonics 1, 47"
doi: "10.1038/s44310-024-00047-0"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://www.nature.com/articles/s44310-024-00047-0"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [peine Kerr, anillo objetivo, espectroscopía realzada por cavidad, D_int, agua, Lumerical FEM, Ligentec 800 nm]
relevancia_proyecto: alta
---

# Diakonov 2024: un peine de solitón sondea un segundo anillo; el caso con cladding de agua es solo numérico y lineal

## Resumen (3–5 líneas)
Un DKS de ~1 THz generado en un anillo de SiN (Ligentec, 800 nm × 1550 nm, R = 22.5 µm) se envía a un segundo anillo idéntico (el "objetivo"). Al barrer térmicamente el objetivo (30–33 °C), cada línea del peine traza la forma de la resonancia que tiene enfrente. Se mide así la "D_int compleja" (posición y forma de línea de 31 resonancias, 246 nm) y el Q (1–2 × 10⁶). El caso con **cladding de agua** se analiza **solo numéricamente y en régimen lineal**, como espectroscopía de absorción realzada por cavidad: n_eff complejo del FEM de Lumerical y transmisión con la fórmula all-pass.

## Pregunta y contexto
¿Puede un peine Kerr integrado servir de fuente para espectroscopía directa realzada por cavidad (CE-DFCS) en un chip, y para medir la dispersión de banda ancha mejor que un láser sintonizable (ECDL)?

## Plataforma / dispositivo
- Chip de Ligentec: **Si₃N₄ de 800 nm embebido en SiO₂**. Anillo de **1550 nm de ancho** (Métodos: "around 1500 nm"); **R = 22.5 µm**; **FSR = 1.06 THz a 1559 nm**; bus de 1000 nm de ancho; gap de 700 nm (diseñado con FDTD de Lumerical para acoplo crítico).
- Fuente y objetivo: dos chips con el mismo diseño. Cada uno tiene calefactores o un Peltier; el objetivo se barre de 30 a 33 °C.
- Bomba: ECDL Toptica CTL a 1559.3 nm, amplificada con un EDFA; ≈200–210 mW antes del chip. Solitón único por sintonía hacia atrás (Guo et al.).

## Métodos
- **FEM de Lumerical** para los modos (TE básico con curvatura): D₁ a D₄ → D_int. **FDTD de Lumerical** para el gap del acoplador.
- Medida: OSA siguiendo la potencia de cada línea frente a la temperatura del objetivo. Calibración de temperatura a frecuencia con un medidor de longitud de onda. Coherencia por batido con un peine DFC de 200 MHz amarrado a un máser de H.
- **Simulación del agua (Fig. 4):** n_eff complejo de la misma guía con agua en vez de SiO₂, usando el índice complejo del agua líquida de la ref. 50. La pérdida por vuelta es $a=\exp(2\pi n_i L f/c)$ y la transmisión sale de la ec. (2) con r = 0.993 fijo.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Líneas resueltas | 31 resonancias = 31 THz (246 nm) | — | Fig. 3a |
| Rango del CTL + medidor de λ (comparación) | 110 nm | nm | Fig. 3c |
| D₂/2π medido (óxido) | 24.8 (anómala) | MHz | Fig. 3c |
| D₂/2π simulado (FEM) | 31.2 | MHz | Fig. 3c |
| Tolerancia simulada | ±20 nm en alto y ancho | nm | Fig. 3c |
| Q cargado | ≈ 1–2 × 10⁶, creciente con μ (acoplo puntual dependiente de la frecuencia) | — | Fig. 3d |
| Coherencia | desviación estándar de 685.75–700 kHz; 3 MHz pico a pico en 800 s | kHz | Fig. 2b |
| **Agua:** longitud efectiva de interacción con pérdidas débiles | **1.4 m** | m | Fig. 4, texto |
| **Agua:** coeficiente de absorción mínimo detectable (limitado por el RIN, 10 kHz) | ≈ 7 × 10⁻⁵ | cm⁻¹ | texto |
| **Agua:** cambio de absorción visible | < 0.01 % (curvas con 0.1 % y 1 %) | — | Fig. 4c |
| **Agua:** dispersión | "concavity of the second-order dispersion is significantly increased" frente al óxido; barrido de ~10 °C | — | Fig. 4d |

## Ecuaciones clave
- (1) $D_{\rm int}=\omega_\mu-\omega_0-D_1\mu$, con $\omega_\mu=\omega_0+D_1\mu+\tfrac12D_2\mu^2+\dots$; D₁/2π es el FSR y μ el número de modo relativo al bombeo.
- (2) Transmisión all-pass: $H(\omega)=\left|\dfrac{r-a e^{i\phi}}{1-r a e^{i\phi}}\right|^2$, donde r es el coeficiente de autoacoplo, a la pérdida por vuelta y $\phi=n_{\rm eff}(\omega)kL$.
- Pérdida a partir del n_eff complejo: $a=\exp(2\pi n_i L f/c)$, con $n_{\rm eff}=n_r+i n_i$. Así está escrito; físicamente debería llevar signo negativo en el exponente para que a < 1.

## Figuras clave
- **Fig. 1:** concepto: fuente de peine → anillo objetivo (óxido o analito) con calefactores; mecanismo del barrido.
- **Fig. 3:** a) 31 filas de transmisión contra frecuencia. c) D_int real: medido, FEM y medidor de λ. d) Q contra μ.
- **Fig. 4:** a) n_r y n_i simulados de la guía de 800 × 1550 nm con agua. b) Pérdida por vuelta. c) Transmisión del anillo frente a la de una guía recta de igual longitud. d) D_int complejo simulado con agua, con μ = 0 en 1559 nm.

## Limitaciones y advertencias de los autores
- OSA de mesa; los dos chips están separados por fibra (se pierde ancho útil).
- La simulación del agua no incluye un acoplo dependiente de la frecuencia (se sugiere un acoplador de polea).
- r = 0.993 fijo da acoplo crítico solo en una parte del espectro.
- **No hay experimento en agua ni generación no lineal en agua.**

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma la guía**: "el único esquema peine + anillo + agua es numérico (Diakonov 2024)". Precisión: el anillo con agua es solo el sensor lineal, el peine se genera con óxido, y el SiN es de 800 nm (anómalo), no de 400 nm. Es la misma arquitectura de "separar funciones" que propone la guía.
- **Metodología copiable al paso02 (FDE):** sustituir el SiO₂ por agua con índice complejo, sacar n_i → pérdida por vuelta → Q y transmisión. Usaron Lumerical FEM (equivalente al FDE de MODE).
- Dato cualitativo útil: **con agua, la D_int de la guía de 800 nm se vuelve mucho más cóncava (más anómala) que con óxido**. Para 400 nm sugiere que el agua reduce el β₂ normal frente al óxido. Hay que verificarlo con el FDE: el rango de +400 a +800 ps²/km de la guía podría ser distinto con agua.

## Frases textuales útiles
- "we numerically investigate the coupling of a microcomb to a water-cladded cavity" (Introducción).
- "In the presence of water, the concavity of the second-order dispersion is significantly increased with respect to the oxide cladding" (Resultados, Fig. 4d).
- "our MRR-based system simulation reveals the effective interaction length of 1.4 m in case of a weak losses" (Resultados).

## Referencias que vale la pena seguir
- Ref. 50 del artículo: índice complejo del agua líquida (ver la lista de referencias).
- Ref. 48: Moille et al., acoplo de polea y dependencia del acoplo con la frecuencia.
- Ref. 47: cálculo de los coeficientes D desde el n_eff.
- Guo, H. et al., *Nat. Phys.* 13, 94 (2017): sintonía hacia atrás (ref. 44).
