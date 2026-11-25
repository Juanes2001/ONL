---
titulo: "Performance improvement of a silicon nitride ring resonator biosensor operated in the TM mode at 1310 nm"
autores: "Castelló-Pedrero, L.; Gómez-Gómez, M.; García-Rupérez, J.; Griol, A.; Martínez, A."
anio: 2021
revista: "Biomed. Opt. Express 12, 7244"
doi: "10.1364/BOE.437823"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8606153/"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [biosensor, anillo SiN, agua, Q, sensibilidad de volumen, iLOD, TM, 1310 nm]
relevancia_proyecto: alta
---

# Castelló-Pedrero 2021: el Q de un anillo de SiN de 300 nm en agua es de 2.6 × 10³ (TE, 1550 nm) y 5.0 × 10³ (TM, 1310 nm)

## Resumen (3–5 líneas)
Anillo de Si₃N₄ de 300 nm × 1100 nm (L = 1028 µm, acoplador MMI) con una ventana de sensado abierta al líquido. Se compara el TE a 1550 nm con el TM a 1310 nm. El TM a 1310 nm mejora la sensibilidad de volumen (210.2 frente a 164.8 nm/RIU medidos), el Q en agua (4965 frente a 2575) y el límite intrínseco de detección (1.26 × 10⁻³ frente a 3.65 × 10⁻³ RIU, −65 %). El agua absorbe mucho menos a 1310 nm.

## Pregunta y contexto
Los sensores de SiN a 1550 nm sufren la absorción del agua, que baja el Q, y el TE confina mucho en el núcleo. ¿Mejora el rendimiento operar en TM y a 1310 nm?

## Plataforma / dispositivo
- **Si₃N₄ de 300 nm × 1100 nm** sobre SiO₂ inferior. Cladding de 1 µm de SiO₂ PECVD, con una **ventana circular abierta sobre el anillo** (el analito, agua o PBS, es el cladding superior en la zona de sensado).
- Longitud de la vuelta **L = 1028 µm**, con acoplador MMI al bus. No se reportan el radio ni el gap.
- Pérdida de propagación medida: ≈2.5 dB/cm.
- Fabricación: litografía por haz de electrones (PMMA de 100 nm), máscara de Cr con lift-off, ICP-RIE; segunda litografía e ICP-RIE para la ventana.
- Modos: a 1550 nm solo se guía el TE (el TM no está guiado). A 1310 nm se guían el TE y el TM, y hace falta un filtro de polarización.

## Métodos
- Simulación: **RSoft (FDTD)** para el MMI; FEM para el n_eff (el software no se nombra).
- Medida: barridos de ethanol/agua (pasos de 0.05 nm en 40 nm) y de sensado (0.01 nm en 2 nm); software LabVIEW.
- Sensado superficial: capa BSA–anti-BSA de 15 nm, n = 1.41, en PBS (n = 1.34).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| **Q en agua destilada, TE, 1550 nm** | **2575** (FWHM ≈ 0.60 nm) | — | Sec. 5.2, ec. 6 |
| **Q en agua destilada, TM, 1310 nm** | **4965** (FWHM ≈ 0.26 nm) | — | Sec. 5.2 |
| Q en aire, Q intrínseco o cargado | no se reportan por separado | — | — |
| S volumen TE 1550, simulada / medida | 163.05 / **164.8** | nm/RIU | Sec. 4.1, 5.2, Fig. 8 |
| S volumen TE 1310, simulada | 93.80 | nm/RIU | Sec. 4.1 |
| S volumen TM 1310, simulada / medida | 192.08 / **210.2** | nm/RIU | Fig. 8 |
| Mejora del TM 1310 frente al TE 1550 (medida / simulada) | 27.6 % / ≈ 17.8 % | — | Sec. 5.2 |
| iLOD TE 1550 | **3.65 × 10⁻³** | RIU | ec. 7 |
| iLOD TM 1310 | **1.26 × 10⁻³** (−65 %) | RIU | ec. 7 |
| S superficial TE 1550 / TM 1310 | 11.3 / 15.3 (+35.4 %) | nm/RIU | Sec. 5.3, Fig. 10 |
| FSR TE 1550, predicho / medido | 1.19 / 1.18 | nm | Sec. 4.1, 5.2 |
| FSR TM 1310, predicho / medido | 0.89 / 0.86 | nm | Sec. 4.1, 5.2 |
| Pérdida de propagación | ≈ 2.5 | dB/cm | Sec. 4 |

## Ecuaciones clave
- (1) $\lambda_{\rm res}=L\,n_{\rm eff}/N$ (N entero).
- (2) $\mathrm{FSR}=\lambda^2/(n_g L)$.
- (3) $n_g=n_{\rm eff}-\lambda\,\partial n_{\rm eff}/\partial\lambda$.
- (4) $S=\Delta\lambda_{\rm res}/\Delta n_{\rm clad}$.
- (5) $S'=S/\lambda_{\rm res}$ (sensibilidad normalizada).
- (6) $Q=\lambda_{\rm res}/\Delta\lambda_{\rm FWHM}$.
- (7) $\mathrm{iLOD}=\lambda_{\rm res}/(Q\,S)$.
- (8) S en función de n_eff, n_g y ∂n_eff/∂n_clad. Forma estándar: $S=\dfrac{\lambda_{\rm res}}{n_g}\dfrac{\partial n_{\rm eff}}{\partial n_{\rm clad}}$.
- (9)–(10) Conversión del % en volumen de etanol a % en masa y a índice de la solución.

## Figuras clave
- **Figs. 1–2:** esquema del anillo con MMI y ventana; imágenes de fabricación.
- **Fig. 8:** corrimiento de resonancia contra índice (soluciones de etanol) para TE 1550 y TM 1310. Las pendientes son S.
- **Fig. 10:** sensado superficial BSA/anti-BSA.

## Limitaciones y advertencias de los autores
- A 1310 nm se requiere un filtro de polarización.
- El Q está limitado por el agua y por la pérdida de la guía (2.5 dB/cm).
- No reportan Q intrínseco ni cargado por separado.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma la guía:** "Los anillos de SiN en agua miden Q = 2.6 × 10³ – 1.3 × 10⁴". El valor bajo (2575) es este artículo, TE a 1550 nm con 300 nm de espesor.
- Referencias de comparación para el sensor del proyecto (850 × 400 nm, TE₀, agua). El FDTD 3D del proyecto da Q_L = 9536 y n_g = 2.039, frente a Q = 2575 aquí. El proyecto tiene más confinamiento (400 nm), pero acopla distinto.
  - Sensibilidad de volumen del orden de 165 nm/RIU (TE 1550).
  - iLOD ~ 3.7 × 10⁻³ RIU.
  - Es el mismo rango de analito (agua–etanol, n = 1.33–1.37) que la decisión de "sensado de volumen" del proyecto.
- La ec. (7) y la (8) se pueden usar tal cual en el análisis del sensor (paso de sensibilidad con el FDE: ∂n_eff/∂n_clad).
- Idea para más adelante: TM a 1310 nm reduce la absorción del agua. Para el SC, implica que la pérdida del agua es mucho menor en el lado azul del espectro.

## Frases textuales útiles
- "a circular window aimed at sensing was opened on the RR" (Sec. 4).
- Q = 2575 (TE, 1550 nm) y Q = 4965 (TM, 1310 nm) en agua destilada (Sec. 5.2).

## Referencias que vale la pena seguir
- Bryan et al. (2023), citado por la guía como el otro valor de Q en agua (1.3 × 10⁴); no es de este artículo.
- Referencias del artículo sobre SiN a 1310 nm y sobre la absorción del agua (ver la lista en PMC8606153).
