---
titulo: "Broadband Visible Wavelength Microcomb Generation In Silicon Nitride Microrings Through Air-Clad Dispersion Engineering"
autores: "Moille, G.; Westly, D.; Shrestha, R.; Hoang, K. T.; Srinivasan, K."
anio: 2025
revista: "Laser Photon. Rev. 19, 2401746"
doi: "10.1002/lpor.202401746"
arxiv: "2404.01577"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/html/2404.01577v2"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [Si3N4, cladding de aire, dispersión anómala, visible, TE0, TM0, D_int, pyLLE, gamma]
relevancia_proyecto: media
---

# Moille 2025: con cladding de aire, el SiN de 410–430 nm tiene dispersión anómala de 780 a 1060 nm

## Resumen (3–5 líneas)
Los anillos de Si₃N₄ delgados (H = 410–430 nm) con **cladding de aire** (encima y a los lados) tienen dispersión anómala hasta longitudes de onda visibles. En cambio, los mismos anillos embebidos en SiO₂ son normales a frecuencias altas. El artículo demuestra peines Kerr bombeados en 1060 nm, 980 nm y 780 nm (TM), con ondas dispersivas que llegan a 630–714 nm y un caso de una octava. El Q es modesto (Q_L ≈ 10⁵) y no lograron solitones (DKS) por la biestabilidad térmica.

## Pregunta y contexto
¿Puede el contraste de índice que da el aire (n = 1, sin dispersión) compensar la dispersión normal del material en películas delgadas y llevar los peines Kerr al visible sin recurrir a películas gruesas?

## Plataforma / dispositivo
- Núcleo: Si₃N₄. Cladding inferior de SiO₂; aire encima y a los lados. El SiO₂ de baja temperatura (PECVD) se deposita por lift-off, solo en las zonas de las guías de acceso.
- Espesores: **H = 430 nm** (dispositivos TE de 1060 nm, TM de 780 nm y caracterización lineal) y **H = 410 nm** (dispositivo bombeado en 305 THz).
- Anchos (RW): 980 nm (TE, bombeo en 283 THz); 875 nm (bombeo en 305 THz); 625 nm (TM, bombeo en 384 THz); 650 nm (medida lineal); ventana TM de 575–775 nm (Fig. 4b).
- Radio: **23 µm, FSR ≈ 1 THz** (simulaciones de las Figs. 2–4 y dispositivo TE de 283 THz); 82 µm, FSR ≈ 280 GHz (dispositivo de 305 THz).
- Acoplador tipo polea (pulley), L_c ≈ 12 µm (305 THz) y 15 µm (384 THz).
- Taper inverso de 100 nm, con ≈5 dB por faceta medidos en 18 dispositivos.
- Fabricación: litografía por haz de electrones, RIE con CHF₃.

## Métodos
- Modos y dispersión: método de elementos finitos (FEM); el software no se nombra. Usan los índices medidos del Si₃N₄ y del SiO₂ (Fig. 7a–b).
- Dispersión: $D=-\partial^2(\omega n_{\rm eff})/\partial\omega^2$, y la dispersión integrada $D_{\rm int}$ (ec. más abajo).
- Dinámica no lineal: LLE resuelta con **pyLLE** (ref. 34 del artículo). La ecuación completa no se escribe; solo aparece el término $i\gamma L|a|^2a$.
- Experimento: espectroscopía de transmisión (solo se accede a D₂; los órdenes superiores necesitan un barrido de láser más ancho) y generación de peines con bombeo CW.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Límite de dispersión anómala, aire, TE₀ | > 500 (λ < 600 nm) | THz | Fig. 2, texto |
| Límite de dispersión anómala, aire, TM₀ | ≈ 390 (λ ≈ 770 nm) | THz | Fig. 2, texto |
| Límite de dispersión anómala, SiO₂, TE₀ y TM₀ | ≈ 315 (λ ≈ 950 nm) | THz | Fig. 2, texto |
| Máximo de la onda dispersiva (OD), SiO₂ (RW 900 nm, H 670 nm) | ≈ 400 | THz | Fig. 3 |
| Máximo de la OD, aire | sin máximo hasta 600 THz (500 nm) | — | Fig. 3 |
| OD máxima con una barrera de D_int ≈ D₁/10 (aire) | ≈ 475 (630 nm) | THz | Fig. 3d–e |
| Diseños con D_int anómalo simétrico | bombeos de 193 a 517 THz (hasta 650 THz, 461 nm, en las conclusiones) | THz | Fig. 7 |
| Q₀ intrínseco, TM, 780 nm, RW 650 / H 430 nm | 3.3 × 10⁵ | — | Fig. 4d |
| Q_c de acoplo | 1.1 × 10⁵ | — | Fig. 4d |
| Q_L cargado (calculado: 1/Q₀ + 1/Q_c) | ≈ 8.2 × 10⁴ | — | derivado |
| Peine bombeado en 283 THz (1060 nm), TE | ≈150 mW en el chip; OD en 420 THz (714 nm); ≈125 THz de ancho | mW, THz | texto, Fig. 5 |
| Peine bombeado en 305 THz (≈980 nm), R = 82 µm | 400 mW en el chip; una octava (220 THz); OD en 440 THz (681 nm) y 220 THz | mW, THz | texto |
| Peine bombeado en 384 THz (780 nm), TM, RW 625 nm | ≈150 mW; OD en ≈320 THz (937 nm) y 450 THz (666 nm); > 130 THz | mW, THz | texto |
| γ: TE en aire a 780 nm frente a una referencia de 1550 nm | ≈ 10× | — | Fig. 6 |
| n₂ usado | 2.5 × 10⁻¹⁵ cm²/W (= 2.5 × 10⁻¹⁹ m²/W); el artículo imprime la unidad "W·cm⁻²" por errata | — | Fig. 6, texto |

## Ecuaciones clave
- Dispersión integrada (texto, Fig. 1):
  $$D_{\rm int}(\mu)=\omega_{\rm res}(\mu)-(\omega_{\rm pmp}+D_1\mu)=\sum_{k\ge2}\frac{D_k}{k!}\mu^k$$
  donde μ es el número de modo relativo al bombeo y D₁/2π el FSR. D₂ > 0 (D_int cóncavo) es anómala y D₂ < 0 (convexo) es normal.
- Parámetro de dispersión usado en la simulación: $D=-\dfrac{\partial^2}{\partial\omega^2}(\omega\,n_{\rm eff})$.
- No linealidad efectiva: $\gamma=\dfrac{n_2\,\omega}{A_{\rm eff}\,c}$.

## Figuras clave
- **Fig. 1:** el material (SiO₂) se vuelve más normal a frecuencias altas, mientras que el aire no es dispersivo. Por eso el término geométrico necesita menos fuerza para compensar.
- **Fig. 2:** límite de dispersión anómala (frecuencia máxima) para TE₀ y TM₀, con aire o SiO₂ y R = 23 µm. Cada punto usa el ancho y el espesor óptimos, pero el artículo no da el H del límite.
- **Fig. 3:** D_int frente a μ, con la ubicación de las OD con SiO₂ (máximo ≈ 400 THz con RW 900 / H 670 nm) y con aire.
- **Fig. 4:** ventana de RW con dispersión anómala para TM con H = 430 nm (575–775 nm) y el Q medido.
- **Fig. 6:** γ frente a frecuencia para TE₀ y TM₀. En aire usa {RW, H} = {1550, 600}, {1050, 440} y {600, 400} nm (el primer par parece errata); en SiO₂, guías embebidas. Solo da cocientes, no A_eff absolutos.
- **Fig. 7:** diseños de D_int anómalo simétrico para bombeos de 193, 283, 383, 475 y 517 THz. El de 475 THz cubre ≈ 360–635 THz.

## Limitaciones y advertencias de los autores
- No hubo DKS, por biestabilidad térmica (absorción lineal residual). Se vio un posible estado de cristal de solitones.
- El Q es unas 5 veces menor que el estado del arte de anillos gruesos de 780 nm.
- La medida solo da D₂.
- El taper de 100 nm (en vez de 50 nm) sube la pérdida a ≈5 dB por faceta.
- La Fig. 2 no especifica el H y el RW de cada límite.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **TE₀ y TM₀ cerca de 400 nm:** el único dato explícito con H = 400 nm es el par {RW = 600 nm, H = 400 nm} en aire de la Fig. 6 (γ). Con H = 430 nm, el TM₀ es anómalo en 780 nm para RW de 575–775 nm. El TE₀ en aire es el más anómalo (límite > 500 THz), el TM₀ llega a ≈ 390 THz y con SiO₂ ambos se quedan en ≈ 315 THz.
- **A 1550 nm (193 THz)** el artículo dice que hay diseños con aire, pero no da su geometría. No dice nada del agua (n = 1.33, entre el aire y el SiO₂). Cualitativamente, el agua aumenta el contraste respecto al SiO₂ y debería empujar la dispersión hacia lo anómalo frente al caso con óxido. **Hay que verificarlo con el FDE (paso02: TE₀ y TM₀ con agua frente a óxido).**
- Confirma la frase de la guía "cladding de aire en 410–430 nm bombeando en 780–1060 nm (Moille 2025)". Precisión: también bombean en 980 nm (305 THz, octava, H = 410 nm), y Q_L ≈ 10⁵, no ≥ 10⁶.
- Para el FDE: usar la misma definición $D=-\partial^2(\omega n_{\rm eff})/\partial\omega^2$ y el D_int con D_k/k!.

## Frases textuales útiles
- "only the optimum ring width is utilized" (Fig. 2, texto).
- La Fig. 2 se describe como el "Limit of anomalous dispersion in the case of fundamental transverse electric (TE) and magnetic (TM) modes" (pie de figura).
- "The limit is found for a different set of ring width and thickness parameters" (pie de la Fig. 2).

## Referencias que vale la pena seguir
- Ref. 34: Moille et al., pyLLE, *J. Res. NIST* 124, 124012 (2019), doi:10.6028/jres.124.012.
- Ref. 30 (diseño de 193 THz con aire; ver la lista de referencias del arXiv 2404.01577).
- Moille et al., arXiv:2109.03291 (2021): la estequiometría cambia la dispersión del material.
