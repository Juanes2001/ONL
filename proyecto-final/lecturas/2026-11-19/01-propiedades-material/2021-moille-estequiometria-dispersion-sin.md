---
titulo: "Impact of Stoichiometric Silicon Nitride Growth Conditions on Dispersion Engineering of Broadband Microresonator Frequency Combs"
autores: "Moille, G.; Westly, D.; Simelgor, G.; Srinivasan, K."
anio: 2021
revista: "arXiv:2109.03291 (preprint; consultar si salió publicado en Opt. Lett. 2022)"
doi: "—"
arxiv: "2109.03291"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/2109.03291"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [Si3N4, LPCVD, NH3/DCS, Sellmeier, dispersión del material, D_int, onda dispersiva, peine Kerr]
relevancia_proyecto: alta
---

# Moille et al. 2021: la razón de gases NH₃:DCS cambia la dispersión del Si₃N₄ "estequiométrico" lo bastante como para mover la del resonador

## Resumen (3–5 líneas)
Los autores depositan Si₃N₄ por LPCVD (775 °C, 300 Pa) con razones NH₃:DCS de 3:1, 5:1, 7:1 y 15:1, todas dentro del régimen nominalmente estequiométrico. Ajustan la elipsometría (600–1700 nm) a un Sellmeier de un polo más un término IR. El índice baja al aumentar el NH₃: de n ≈ 1.998 (3:1) a 1.967 (15:1) a 193 THz, según el texto. Esto mueve las ondas dispersivas (DW) de un peine DKS más de 10 THz con el mismo espesor. Muestran que un ajuste de espesor de ~10 nm compensa una DW.

## Pregunta y contexto
Se suele decir que el Si₃N₄ es estequiométrico con NH₃:DCS > 2:1. Pero ¿la dispersión del material sigue cambiando dentro de ese régimen, y cuánto afecta al D_int de un microanillo?

## Plataforma / dispositivo
- **Película:** LPCVD sobre 3 µm de SiO₂ térmico en oblea de Si de 100 mm. DCS = 50 sccm (8.3×10⁻⁷ m³/s) fijo; T = 775 °C; p = 300 Pa. Se incluye una oblea de Si sin óxido como referencia para la elipsometría.
- **Microanillo:** R_R = 23 µm, RW = 1060 nm, H ≈ 440 nm (se simula de 410 a 485 nm).
- Bombeo a 281 THz (1067 nm) en TE₀, con P = 120 mW en la guía. Enfriamiento con un modo cruzado contrapropagante a 307 THz (977 nm) para llegar al solitón único.

## Métodos
- Elipsometría de 600 a 1700 nm, ajustada a un Sellmeier con ~1 % de incertidumbre en los coeficientes.
- Q intrínseco medido en la banda de 280 THz (método de Borselli).
- Dispersión del anillo por FEM. Espectros con la LLE (pyLLE, ref. 21: Moille et al., J. Res. NIST 124, 124012 (2019)).
- DKS experimental en dos anillos: 3:1 con H = 445 nm y 7:1 con H = 455 nm.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Coeficientes A₁ / B₁ / E₁, 3:1 | 3.025 / 0.13534 / 0.0230 | — / µm / µm⁻² | Fig. 2a (tabla, verificada en imagen) |
| 5:1 | 2.973 / 0.13475 / 0.0220 | | Fig. 2a |
| 7:1 | 2.883 / 0.13364 / 0.0244 | | Fig. 2a |
| 15:1 | 2.842 / 0.14018 / 0.0181 | | Fig. 2a |
| n a 193 THz (1555 nm) y 283 THz (1060 nm), 3:1 | 1.998 y 2.012 | — | Texto, Fig. 2b |
| n a 193 THz y 283 THz, 15:1 | 1.967 y 1.982 según el texto | — | Texto |
| Q_i | ~10⁶, sin tendencia con la razón de gases | — | Fig. 2c |
| Espesor por debajo del cual el anillo es totalmente normal | < 410 nm (3:1); < 415 nm (5:1) | nm | Sec. de la Fig. 3a |
| Corrimiento de la DW alta con H = 455 nm, de 3:1 a 7:1 | > 10 THz; el peine pasa de 227 THz (una octava) a ~100 THz | THz | Fig. 3b |
| Espesor que compensa la DW alta | 445–453 nm (3:1, 5:1, 7:1) | nm | Fig. 3c |
| Corrimiento de la DW con 7:1, de 445 a 455 nm | ~335 → 365 THz (~30 FSR) | THz | Texto, Fig. 4 |
| Coincidencia de la DW entre 3:1 (445 nm) y 7:1 (455 nm) | dentro de 2 THz (2 dientes) | THz | Fig. 4 |

**Cálculo propio (fecha_lectura) con los coeficientes de la tabla:** n(1555 nm) = 1.9981 (3:1), 1.9855 (5:1), 1.9610 (7:1) y 1.9549 (15:1). Con 3:1 sale exactamente el número del texto. Con 15:1 sale 1.955/1.968, no 1.967/1.982: **el texto y la tabla no concuerdan para 15:1**. La curva de la Fig. 2b para 15:1 queda cerca de ~1.965 a 200 THz, más cerca del texto. Conviene usar 3:1 o 5:1 si se toma este modelo. β₂ del material a 1550 nm (cálculo propio): 3:1 ≈ +19 ps²/km y 15:1 ≈ +38 ps²/km, frente a Luke ≈ +8.4 ps²/km. El término −E₁λ² añade dispersión normal en el IR.

## Ecuaciones clave
Sellmeier usado (λ_µ en µm, λ_µ = 10⁶c/f):
$$\varepsilon_{\rm SiN}(\lambda_\mu)=n^2_{\rm SiN}=1+\frac{A_1\lambda_\mu^2}{\lambda_\mu^2-B_1^2}-E_1\lambda_\mu^2$$
Dispersión integrada:
$$D_{\rm int}(\mu)=\omega_{\rm res}-(\omega_{\rm pmp}+D_1\mu),\qquad D_1=2\pi\times{\rm FSR}$$
Las DW aparecen donde D_int = 0.

## Figuras clave
- **Fig. 1:** reactor LPCVD, anillo (R_R, H, RW) y D_int esquemático.
- **Fig. 2:** (a) tabla A₁, B₁, E₁; (b) n (≈1.95–2.12) frente a f (150–550 THz), con el SiN rico en Si (1:8) como referencia a trazos; (c) Q_i (10⁵–10⁷) frente a la razón de gases.
- **Fig. 3:** (a) D (ps/nm/km, ±100) frente a f para H = 410–485 nm y las 4 razones; (b) D_int/2π (−50 a 250 GHz) y espectros LLE; (c) frecuencia de la DW (150–400 THz) frente a H.
- **Fig. 4:** espectros DKS (dB) de 200 a 400 THz para 3:1/445 nm y 7:1/455 nm.

## Limitaciones y advertencias de los autores
- El Sellmeier vale en el NIR y la banda telecom. Para el IR extendido hay otros modelos (citan a Luke 2015).
- Las diferencias de Q son variación de proceso entre corridas.
- El espesor solo compensa una DW. Para las dos hace falta también el ancho.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Paso 1 (materiales):** un cambio en la estequiometría equivale a decenas de nm de espesor en la dispersión. A 400 nm el anillo de Moille (1060 nm de ancho, aire u óxido) ya es totalmente normal por debajo de ~410 nm: concuerda con el régimen normal del proyecto.
- **Sensibilidad:** correr el FDE con Luke y con Moille 3:1/5:1 para acotar el efecto del material sobre β₂ y D_int. Si la elipsometría propia da n < 1.99 a 1550 nm, el material es más rico en N y más normal.
- **Contraste con la guía:** la guía cita a "Moille (2021)" con razón: la razón NH₃/DCS cambia la dispersión del material. **Se confirma.** Ojo: es un preprint arXiv de 2021, sin DOI de revista visto en la lectura.

## Frases textuales útiles
- "modifications to the LPCVD growth conditions, specifically the ratio of the gaseous precursors, has a significant impact on material dispersion and hence the overall microresonator dispersion" (Resumen).
- "the ring exhibit complete normal dispersion at a thickness below 410 nm for the 3:1 gas ratio" (Sec. de la Fig. 3).
- "the thickness alone cannot compensate for shifts in the position of both DWs" (Sec. de la Fig. 3).

## Referencias que vale la pena seguir
- K. Luke et al., Opt. Lett. 40, 4823 (2015). Sellmeier de amplio rango.
- Y. Xuan et al., Optica 3, 1171 (2016). Si₃N₄ con otras razones de gases.
- G. Moille et al., J. Res. NIST 124, 124012 (2019), 10.6028/jres.124.012. pyLLE.
- H. E. Dirani et al., Appl. Phys. Lett. 113, 081102 (2018). NH₃:DCS > 2:1.
- C. J. Krückel et al., Opt. Express 23, 25827 (2015). Dispersión del SiN rico en Si.
