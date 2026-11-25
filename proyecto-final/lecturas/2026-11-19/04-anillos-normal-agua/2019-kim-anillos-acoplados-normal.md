---
titulo: "Turn-key, high-efficiency Kerr comb source"
autores: "Kim, B. Y.; Okawachi, Y.; Jang, J. K.; Yu, M.; Ji, X.; Zhao, Y.; Joshi, C.; Lipson, M.; Gaeta, A. L."
anio: 2019
revista: "Opt. Lett. 44, 4475"
doi: "10.1364/OL.44.004475"
arxiv: "1907.07164"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://ar5iv.labs.arxiv.org/html/1907.07164"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [anillos acoplados, dispersión normal, cruce de modos controlado, calefactores, eficiencia, coherencia g12]
relevancia_proyecto: media
---

# Kim B. Y. 2019: un peine normal con arranque determinista (anillo principal + auxiliar con calefactores) y 41 % de eficiencia

## Resumen (3–5 líneas)
Un anillo principal de SiN con óxido, en dispersión normal y sobreacoplado al bus, se acopla a un anillo auxiliar con un FSR ligeramente distinto (200 frente a 206 GHz). El cruce evitado de modos resultante (desdoblamiento de 7.1 GHz) se coloca con calefactores de Pt, y da la dispersión anómala local que arranca la MI. Con un láser de frecuencia fija y una secuencia de calefactores controlada por computador, el peine se genera de forma **automática y repetible**, con **40.6–41 % de conversión** del bombeo al peine, 51 líneas (≈ 1495–1583 nm) y coherencia ≥ 94 %.

## Pregunta y contexto
Los peines en dispersión normal son eficientes, pero su arranque depende de cruces de modos accidentales. ¿Se puede controlar el cruce para tener una fuente "llave en mano" con láser fijo?

## Plataforma / dispositivo
- SiN con cladding de óxido. **Sección de 730 × 1000 nm** en ambos anillos; el texto no dice cuál es el ancho y cuál el alto, pero por convención son 730 nm de espesor y 1000 nm de ancho.
- FSR: principal de **200 GHz**, auxiliar de **206 GHz** (interacción cada ~50 nm, por efecto Vernier).
- Gaps: principal–auxiliar de 525 nm (475 nm en otra configuración, Fig. 5a); bus–principal de 525 nm (sobreacoplado).
- Calefactores resistivos de Pt integrados.
- No se dan radios, β₂ ni Q: solo que el TE fundamental es normal cerca del bombeo.

## Métodos
- Bombeo CW fijo en **1559.79 nm** (canal ITU 22; también 1540.56 nm, canal 46), con ancho de línea de 1 kHz, amplificado con un EDFA.
- Procedimiento: calefactor del auxiliar fijo en 82 mW; el del principal baja de 28 a 16 mW (el estado deseado existe entre ~20 y 16 mW). Control con un generador arbitrario; la velocidad del barrido no es crítica.
- Coherencia con un MZI de fibra asimétrico (3 m de diferencia de camino, ~100 MHz de resolución, 50 trazas del OSA; método de Webb 2016).
- No hay simulaciones ni ecuaciones de modelo.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Eficiencia bombeo → peine | 41 (resumen); **40.6** (espectro de la Fig. 4) | % | resumen, Fig. 4 |
| Potencia en el bus | 180 mW (funciona con 115–200 mW; 115 mW en la Fig. 5b) | mW | texto, Fig. 5 |
| Espaciado del peine | 201.6 | GHz | Fig. 4 |
| Líneas | 51 entre ~1495 y 1583 nm (≈ 88 nm); 18 > 1 mW; 38 > 100 µW | — | Fig. 4 |
| Desdoblamiento en el AMX | 7.1 | GHz | texto |
| Coherencia mínima de las líneas | 94 % | — | Fig. 3a |

## Ecuaciones clave
- (1) Visibilidad: $V(\lambda)=\dfrac{I_{\max}(\lambda)-I_{\min}(\lambda)}{I_{\max}(\lambda)+I_{\min}(\lambda)}$.
- (2) Coherencia: $|g_{12}^{(1)}(\lambda)|=\dfrac{I_1(\lambda)+I_2(\lambda)}{2\sqrt{I_1(\lambda)I_2(\lambda)}}\,V(\lambda)$, con I₁ e I₂ las intensidades de cada brazo.

## Figuras clave
- **Fig. 1:** dispositivo de anillos acoplados con calefactores.
- **Fig. 2:** secuencia de potencias de calefactor y evolución del espectro.
- **Fig. 3:** coherencia |g₁₂| por línea.
- **Fig. 4:** espectro de 51 líneas con 40.6 %.
- **Fig. 5:** variantes de gap, potencia y canal.

## Limitaciones y advertencias de los autores
- No se reportan Q, β₂ ni radios.
- El ancho (~88 nm) es moderado.
- Requiere dos calefactores y calibración.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma la guía** ("anillos acoplados con calefactores (Kim 2019, 40.6 %)"). Precisión: es SiN de **730 nm** con óxido, FSR de 200 GHz y 115–200 mW. No es una plataforma delgada.
- La ec. (2) es la definición experimental de |g₁₂| para comparar con la coherencia simulada (GNLSE con ensamble de ruido, paso 6).
- Para la LLE del proyecto, el AMX controlado se modela como en Xue 2015: corrimiento de resonancia en modos concretos. La separación Vernier se puede elegir con el FSR del auxiliar.

## Frases textuales útiles
- El sistema es insensible a la velocidad de sintonía, a diferencia de la generación de solitones (paráfrasis del texto).
- "high-efficiency (41%)" (resumen).

## Referencias que vale la pena seguir
- Xue, X. et al., *Laser Photon. Rev.* 9, L23 (2015): interacción de modos controlable.
- Webb, K. E. et al. (2016): medida de coherencia con MZI asimétrico.
- Kim, B. Y. et al., "Synchronization of non-solitonic Kerr combs", arXiv:2104.15141.
