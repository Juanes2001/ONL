---
titulo: "Probing material absorption and optical nonlinearity of integrated photonic materials"
autores: "Gao, M.; Yang, Q.-F.; Ji, Q.-X.; Wang, H.; Wu, L.; Shen, B.; et al. (con Liu, Huang, Chang, Xie, Yu, Papp, Bowers, Kippenberg y Vahala)"
anio: 2022
revista: "Nat. Commun. 13, 3323"
doi: "10.1038/s41467-022-30966-5"
arxiv: "2111.00105"
acceso: "LEÍDO COMPLETO"
url_leida: "https://pmc.ncbi.nlm.nih.gov/articles/PMC9184588/ (versión publicada, Tabla 1) + https://arxiv.org/pdf/2111.00105 (texto completo v1)"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [n2, Si3N4, LPCVD, espectroscopia fototérmica, Q de absorción, pérdida del material, regla de Miller]
relevancia_proyecto: alta
---

# Gao et al. 2022: n₂(Si₃N₄ LPCVD) = (2.2 ± 0.1)×10⁻¹⁹ m²/W, separado del efecto térmico en cavidad

## Resumen (3–5 líneas)
Con espectroscopía fototérmica en microrresonadores de Q alto, los autores separan en cavidad el corrimiento Kerr (ultrarrápido) del fototérmico (lento). Así miden a la vez el Q limitado por absorción del material (Q_abs) y el n₂ de cuatro materiales: SiO₂, Si₃N₄, Al₀.₂Ga₀.₈As y Ta₂O₅. En Si₃N₄ LPCVD (n₀ = 2.00) obtienen n₂ = (22 ± 1)×10⁻²⁰ m²/W y una pérdida por absorción de 0.12 ± 0.02 dB/m a 1550 nm. Q_abs y n₂ varían de forma complementaria entre materiales, y el χ⁽³⁾ frente al χ⁽¹⁾ sigue la regla de Miller.

## Pregunta y contexto
Mejorada la fabricación, el Q de los microrresonadores empieza a quedar limitado por la absorción del propio material. La pregunta es cuál es ese límite y cuál es la no linealidad Kerr medida in situ en los mismos dispositivos.

## Plataforma / dispositivo
- **Si₃N₄:** microanillo de Si₃N₄ LPCVD hecho con el proceso Damascene fotónico (EPFL): litografía DUV, grabado, LPCVD, planarización, cladding y recocido. El texto principal no da el radio, la sección ni el material del cladding (están en Métodos/Suplemento, no consultados). n₀ = 2.00. Modo TE fundamental.
- Q₀ (intrínseco) = 30.5×10⁶ y Q_e = 43.9×10⁶ (Fig. 1b).
- Resto de materiales: microdisco de SiO₂ (Q₀ = 418×10⁶), anillo de Al₀.₂Ga₀.₈As (Q₀ = 2.01×10⁶) y anillo de Ta₂O₅ (Q₀ = 2.69×10⁶).
- Banda C: 1530–1570 nm.

## Métodos
- **"Medida suma":** barrido lento del láser por el lado azul de la resonancia. La forma triangular da el corrimiento cuasiestático δω₀ frente a la densidad de energía intracavidad ρ (J m⁻³), que es la suma Kerr + fototérmico (Ec. 1). El barrido se calibra con un MZI de RF. El δω₀/δT se mide con un TEC, y se resta la contribución termoelástica del sustrato de Si.
- **"Medida cociente":** bomba modulada en intensidad (EOM, barrido con un VNA) en una resonancia y sonda en otra, en sentidos opuestos. La respuesta a baja frecuencia es térmica + Kerr; a alta frecuencia queda solo el Kerr (XPM). Da g/α en función de λ (Fig. 3d). En Si₃N₄ la bomba va en TE₀ y la sonda en TM₀.
- V_eff y δT/P_abs se calculan con FEM. Se descartan absorción multifotónica y armónicos observando la eficiencia de acople frente a la potencia (Supl. III).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| n₂ medido, Si₃N₄ LPCVD | 22 ± 1 (arXiv v1: 22.2 ± 1.3) | 10⁻²⁰ m²/W | Tabla 1 |
| n₂ "reportado" de Si₃N₄ con el que comparan | 24 (es **Ikeda 2008, PECVD**) | 10⁻²⁰ m²/W | Tabla 1, ref. 53 |
| n₀, Si₃N₄ | 2.00 | — | Tabla 1 |
| Q_abs, Si₃N₄ | 290 ± 50 (v1: 287 ± 51) | 10⁶ | Tabla 1 |
| σ_abs (pérdida por absorción), Si₃N₄ | 0.12 ± 0.02 (v1: 0.122 ± 0.022) | dB/m | Tabla 1 |
| Q₀ y Q_e del anillo de Si₃N₄ | 30.5 y 43.9 | 10⁶ | Fig. 1b |
| δω₀/δT (TEC), Si₃N₄ | −2.84 | GHz/K | Fig. 2d |
| SiO₂: n₀; σ_abs; Q_abs | 1.44; 0.0065 ± 0.0003 dB/m; 3900 ± 200 M (n₂ = 2.2×10⁻²⁰ m²/W, tomado de la literatura) | — | Tabla 1 |
| Al₀.₂Ga₀.₈As: n₀; n₂; σ_abs | 3.28; 1700 ± 100 ×10⁻²⁰ m²/W; 28 ± 2 dB/m | — | Tabla 1 |
| Ta₂O₅: n₀; n₂; σ_abs | 2.06; 27 ± 3 ×10⁻²⁰ m²/W; 15 ± 2 dB/m | — | Tabla 1 |
| δω₀/δT de AlGaAs, SiO₂ y Ta₂O₅ | −13.1, −1.83, −0.996 | GHz/K | Fig. 2d |

## Ecuaciones clave
Corrimiento de la resonancia, Ec. (1):
$$\frac{\delta\omega_0}{\omega_0}=-\frac{1}{\omega_0}(\alpha+g)\rho$$
ρ es la densidad de energía intracavidad (J m⁻³); α es el coeficiente fototérmico y g el coeficiente Kerr.

Coeficientes, Ec. (2) (la barra indica un promedio ponderado por el modo, definido en el Supl. I):
$$\alpha=\kappa_a\,\frac{\delta T}{P_{\rm abs}}\Big(-\frac{\delta\omega_0}{\delta T}\Big)V_{\rm eff},\qquad g=\frac{\overline{n_2}}{\overline{n_0}\,\overline{n_g}}\,\omega_0 c$$
κ_a es la tasa de pérdida por absorción, P_abs la potencia absorbida, n_g el índice de grupo del material y c la velocidad de la luz.

Q de absorción, Ec. (3): $Q_{\rm abs}=\omega_0/\kappa_a$. Pérdida (pie de la Tabla 1): $\sigma=(10/\ln10)\,\omega_0 n_g/(Q_{\rm abs}c)$.

Umbral paramétrico por volumen modal (acople crítico y Q₀ = Q_abs), Ec. (4):
$$\frac{P_{\rm th}}{V_{\rm eff}}=\frac{n_0^2\,\omega_0}{n_2\,Q_{\rm abs}^2\,c}$$

## Figuras clave
- **Fig. 1b:** espectros de transmisión con ajuste lorentziano; ejes de ±500 MHz para SiO₂ y Si₃N₄, ±50 MHz y ±5 MHz para los otros. Indica Q₀ y Q_e.
- **Fig. 2c:** δω₀/ω₀ (10⁻⁹–10⁻⁵) frente a la densidad de energía intracavidad (10⁻²–10¹ J cm⁻³): rectas cuya pendiente es g + α. **Fig. 2d:** corrimiento (GHz) frente a ΔT (0–12 K).
- **Fig. 3c/d:** respuesta de la sonda frente a la frecuencia de modulación (10³–10⁸ Hz), con una meseta térmica y una meseta Kerr. Cociente Kerr/térmico (0.01–1) frente a λ (1525–1570 nm).
- **Fig. 4a/b:** Q_abs (10⁶–10¹⁰) frente a λ. Q_abs frente a n₂/n₀² (10⁻²⁰–10⁻¹⁷ m²/W), con isolíneas de P_th/V_eff = 0.1 nW/µm³, 10 nW/µm³ y 1 µW/µm³.

## Limitaciones y advertencias de los autores
- Los Q_abs son "state-of-the-art values rather than fundamental limits".
- Usan parámetros térmicos de volumen (bulk) para el modelado. En Ta₂O₅ la conductividad depende del método de depósito.
- Los errores sistemáticos se discuten en el Supl. IIC.
- La medida cociente no se pudo hacer en SiO₂ (difusión térmica muy lenta): su n₂ es de la literatura.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **GNLSE y LLE:** valor central n₂(Si₃N₄) = 2.2×10⁻¹⁹ m²/W con ±0.1×10⁻¹⁹ m²/W para la sensibilidad. Vale para película LPCVD estequiométrica recocida con n₀ = 2.00 a 1550 nm.
- **Pérdida del material:** el piso de absorción es 0.12 dB/m. La pérdida real de la guía (0.5 dB/cm supuesto, más el agua) está dominada por dispersión y por el cladding, no por el material.
- **LLE térmica del anillo:** −2.84 GHz/K es una referencia de orden de magnitud para el anillo Damascene en óxido. El anillo en agua tendrá otro dn/dT efectivo.
- **Contraste con la guía:** el valor (2.2 ± 0.1)×10⁻¹⁹ m²/W y "LPCVD recocido (n₀ = 2.00)" **se confirman**. Pero el valor de comparación de Gao (24×10⁻²⁰ m²/W) es el de **Ikeda 2008 en SiN PECVD**, no el de una película LPCVD. "8 % por debajo de Ikeda" compara procesos distintos y no debe leerse como una corrección del mismo material.

## Frases textuales útiles
- "The method simultaneously measures the Kerr nonlinearity in each material" (Resumen).
- "These numbers should be viewed as state-of-the-art values rather than fundamental limits" (pie de la Tabla 1).
- "The Miller's rule χ(3) ∝ χ(1)^4 relating the scaling of these two quantities is observed" (Discusión).

## Referencias que vale la pena seguir
- K. Ikeda et al., Opt. Express 16, 12987 (2008), 10.1364/OE.16.012987. Es el n₂ "reportado" de Si₃N₄.
- M. H. P. Pfeiffer et al., "Ultra-smooth silicon nitride waveguides based on the Damascene reflow process", Optica 5, 884 (2018).
- J. Liu et al., Nat. Commun. 12, 2236 (2021). Fabricación de SiN a escala de oblea.
- X. Ji et al., Optica 4, 619 (2017). Anillos de SiN de pérdida ultrabaja.
- H. Rokhsari, S. Spillane, K. Vahala, Appl. Phys. Lett. 85, 3029 (2004). Biestabilidad térmica para medir pérdidas.
