---
titulo: "New CMOS-compatible platforms based on silicon nitride and Hydex for nonlinear optics (arXiv: «All-optical signal processing platforms for CMOS compatible integrated nonlinear optics»)"
autores: "Moss, D. J.; Morandotti, R.; Gaeta, A. L.; Lipson, M."
anio: 2013
revista: "Nat. Photon. 7, 597–607"
doi: "10.1038/nphoton.2013.183"
arxiv: "1404.3775"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/1404.3775"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [revisión, Si3N4, Hydex, CMOS, n2, gamma, FOM, TPA, OPO, peines, SC]
relevancia_proyecto: media
---

# Moss, Morandotti, Gaeta & Lipson 2013: revisión de SiN y Hydex como plataformas no lineales CMOS (sin TPA, FOM ≫ 1)

## Resumen (3–5 líneas)
Esta revisión presenta el SiN y el vidrio Hydex como alternativas al SOI para la óptica no lineal en telecom. Su n₂ es solo 5–10 veces el de la sílice, pero tienen pérdidas lineales muy bajas y ninguna absorción no lineal observada (FOM ≫ 1). La revisión cubre la FWM y la ganancia paramétrica, los OPO en microanillos, los peines (incluido uno de una octava), el SC, los láseres de modos acoplados por FWM y la metrología ultrarrápida. La Tabla I compara a-Si, c-Si, SiN y Hydex. El arXiv 1404.3775 lleva el journal-ref de Nat. Photon. 7, 597 (2013), aunque con otro título.

## Pregunta y contexto
El c-Si tiene un γ enorme, pero su TPA y los portadores (FOM ≈ 0.3 a 1550 nm) limitan los dispositivos en telecom. ¿Qué plataformas CMOS evitan esa limitación?

## Plataforma / dispositivo
- **SiN:** películas gruesas (> 500 nm) por PECVD [Ikeda 2008] y LPCVD con ciclos térmicos [Levy 2010], de 700 nm y 0.4 dB/cm. Fig. 1a: nanohilos de 500 nm de espesor por 1 µm de ancho [refs. 55, 56].
- **Hydex:** n = 1.5–1.9, sílice dopada de índice alto (n = 1.7), guía enterrada de 1.45 × 1.5 µm², contraste de 17 %, radios de 20 µm. Pérdida de 5–7 dB/m; espiral de 45 cm en 2.5 × 2.5 mm².

## Métodos
Revisión bibliográfica, sin métodos propios.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| n₂ relativo a la sílice (n₂,SiO₂ = 2.6×10⁻²⁰ m²/W): a-Si / c-Si / SiN / Hydex | 700 / 175 / 10 / 5 | — | Tabla I |
| γ: a-Si / c-Si / SiN / Hydex | 1200 / 300 / 1.4 / 0.25 | W⁻¹m⁻¹ | Tabla I |
| TPA: a-Si / c-Si / SiN / Hydex | 0.25 / 0.9 / despreciable / despreciable | cm/GW | Tabla I |
| FOM: a-Si / c-Si / SiN / Hydex | 5 / 0.3 / ≫1 / ≫1 | — | Tabla I |
| Hydex: sin absorción no lineal hasta | 25 | GW/cm² | Tabla I, nota 3 |
| n₂ del Hydex (por SPM) | 1.15×10⁻¹⁹ (~4.6 veces la sílice, ~½ del SiN); γ ≈ 233 W⁻¹km⁻¹ | m²/W | Sec. Hydex |
| Primer n₂ del SiN (Ikeda 2008) | ~10 veces la sílice; anillos de 700 nm con 200 mW CW; térmico y Kerr separados en el tiempo | — | Sec. Si₃N₄ |
| Ganancia paramétrica en SiN [Levy 2010] | γ = 1200 W⁻¹km⁻¹, ZDW ≈ 1560 nm, 6 cm, 3.6 dB on/off en 150 nm, 3 dB de pérdida total | — | Sec. Si₃N₄ |
| Peine de una octava en SiN [Okawachi 2011] | 1170–2350 nm (128 THz) | — | Sec. de peines |
| SC en SiN [Halir 2012] | guía de 1100 nm de ancho, bombeo a 1335 nm, 665–2025 nm (1.6 octavas) | — | Sec. de SC |
| SC en Hydex | > 350 nm de ancho (limitado por la medida) | — | Sec. de SC |
| γ del SOI en nanohilos | 300 000 W⁻¹km⁻¹ | — | Introducción |

## Ecuaciones clave
- γ = ωn₂/(cA_eff), escrito en el texto como "γ = n₂/cA_eff" (Introducción).
- FOM = n₂/(βλ), con β el coeficiente de TPA (Introducción).

## Figuras clave
- **Fig. 1:** (a) SEM de nanohilos de SiN de 500 nm × 1 µm [55, 56]; (b) espiral de Hydex de 45 cm y su sección de 1.45 × 1.5 µm².
- El resto de figuras (OPO, peines, láser FWM, metrología) no se revisó en detalle.

## Limitaciones y advertencias de los autores
- La revisión se centra en telecom. Admite que el Si podría dominar en el MIR (> 2 µm), donde desaparece la TPA.
- En SiN y Hydex hacen falta núcleo y cladding más gruesos que en SOI, con el problema de estrés de las películas gruesas de SiN.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Respalda poner en la GNLSE del SiN a 1550 nm **TPA = 0 y sin portadores**: "no nonlinear absorption has been observed in SiN nanowires" (Tabla I, nota 2).
- La Tabla I da **γ(SiN) = 1.4 W⁻¹m⁻¹** como orden de magnitud para nanohilos de ~500 nm × 1 µm. Sirve para validar el γ que salga del FDE para 400 nm × 0.8–1.5 µm (se espera ~1–2 W⁻¹m⁻¹).
- **Contraste con la guía:** la guía la describe como "Revisión clásica: SiN y Hydex como plataformas CMOS no lineales". **Se confirma.** Hay que anotar que el título de la versión arXiv es distinto.
- ⚠ La revisión dice que las primeras medidas de Ikeda usaron "700 nm thick" anillos, pero la Fig. 1a muestra nanohilos de 500 nm de [55, 56]. Ese dato de geometría secundaria no debe citarse sin el artículo original.

## Frases textuales útiles
- "no nonlinear absorption has been observed in SiN nanowires" (Tabla I, nota 2).
- "their n2 is typically only 5 to 10 times larger than that of fused silica" (Discusión).
- "resulting in an n2 ≈ 10× that of silica glass, which is consistent with Millers rule" (Sec. Si₃N₄).

## Referencias que vale la pena seguir
- K. Ikeda et al., Opt. Express 16, 12987 (2008). Primer n₂ del SiN, ref. 55.
- D. T. H. Tan, K. Ikeda, P. C. Sun, Y. Fainman, Appl. Phys. Lett. 96, 061101 (2010). GVD y SPM en SiN, ref. 56.
- J. S. Levy et al., Nat. Photon. 4, 37 (2010). OPO en SiN LPCVD, ref. 57.
- Y. Okawachi et al., Opt. Lett. 36, 3398 (2011). Peine de una octava en SiN, ref. 66.
- R. Halir et al., Opt. Lett. 37, 1685 (2012). SC de 1.6 octavas en SiN, ref. 93.
- L. Razzari et al., Nat. Photon. 4, 41 (2010). OPO en Hydex.
