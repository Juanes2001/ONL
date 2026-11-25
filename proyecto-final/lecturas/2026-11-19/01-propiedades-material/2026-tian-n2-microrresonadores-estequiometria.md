---
titulo: "Method for measuring the nonlinear index n2 in optical microresonators"
autores: "Tian, X.; Cui, X.; Liao, J.; Gao, Y.; Wu, Z.; Jia, H.; Ye, Z.; Lei, F."
anio: 2026
revista: "Opt. Lett. 51(15), 4424–4427"
doi: "10.1364/OL.605726"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/ol-51-15-4424.pdf"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [n2, Si3N4, estequiometría, regla de Miller, microanillo, SPM, XPM, pump-probe, separación térmica, chi3, dispersión normal]
relevancia_proyecto: alta
---

# Tian et al. 2026: n₂ en microanillos a partir de los corrimientos de un modo bombeado (térmico + SPM) y otro sondeado (térmico + XPM = 2 SPM); cuatro Si₃N₄ de distinta razón Si/N siguen la regla de Miller (pendiente 4.044)

## Resumen (3–5 líneas)
Dos modos longitudinales de la misma familia transversal (bombeo y sonda, separados ~90 FSR) sienten el **mismo corrimiento térmico**, pero el bombeo sufre SPM y la sonda XPM, que es el doble. Restando los corrimientos ("frío" frente a "caliente") se aísla δω_SPM (ecs. 1–2), y n₂ sale de una integral de perturbación sobre el modo simulado en COMSOL (ec. 3). Se aplica a **cuatro anillos de Si₃N₄ idénticos** (3000 × 250 nm, R = 912 µm, Q_i ~ 2×10⁷, β₂ ~ +1000 ps²/km) con distinta razón Si/N: **n₂ = 1.62, 2.25, 2.35, 2.44 ×10⁻¹⁹ m²/W para n₀ = 1.9071, 1.9782, 1.9884, 1.9948** (Tabla 1, 6 medidas por muestra). El ajuste ln χ⁽³⁾ frente a ln χ⁽¹⁾ da pendiente **4.044 (R² = 0.9998)**, cerca del 4 de la regla de Miller.

## Pregunta y contexto
- Z-scan e interferometría no lineal sirven para material en volumen, no para dispositivos integrados. Los métodos integrados (FWM, ensanchamiento por SPM, OPO, solitones) exigen alta potencia o conocer con precisión la desintonía y la dispersión; los de XPM requieren modulación EO y simulaciones para separar térmico de Kerr [23, 24] (p. 4424).
- Propuesta: un método simple, en el dispositivo terminado, que además da el coeficiente de absorción termoóptico del material (útil para separar absorción y dispersión, como en Gao [23]).

## Plataforma / dispositivo
- **Si₃N₄** por proceso sustractivo con litografía DUV (Qoretek, ref. [27], Ye et al. 2023). Cladding de SiO₂ (Fig. 3a).
- Sección **3000 nm (ancho) × 250 nm (alto)**; **R = 912 µm**; gap al bus **1 µm**; **FSR ≈ 28 GHz**; **Q intrínseco ~ 2×10⁷**; **dispersión normal fuerte, β₂ ~ 1000 ps²/km** (p. 4425). Modo TE fundamental (Fig. 3b).
- Cuatro muestras A–D, mismo proceso y geometría, distinta razón Si/N en el depósito (p. 4426).

## Métodos
**Principio (Fig. 1a, ecs. 1–2).** Bombeo y sonda en la misma familia transversal y frecuencias cercanas: sus campos modales son casi idénticos (diferencia ~2 %, despreciada). El bombeo calienta el anillo (ambos modos se corren igual por efecto térmico) y produce SPM en su modo y XPM (= 2 × SPM [1]) en el modo de la sonda.

**Montaje (Fig. 1b, p. 4425).**
- Bombeo: láser sintonizable en banda C → EDFA → VOA (control electrónico de potencia) → PC (modo TE) → fibra lensada.
- Sonda: otro láser de banda C, PC, **inyectada por el lado opuesto del chip** para minimizar la interacción paramétrica.
- Filtros pasabanda ópticos separan bombeo y sonda; dos fotodiodos y un osciloscopio.
- Calibración de frecuencia: MZI de fibra calibrado con celda de HCN para el barrido del bombeo [26]; la sonda modulada a 1 GHz con un EOM como regla de frecuencia. "These frequency-referencing elements can be omitted if very high precision is not required."
- La dispersión normal fuerte suprime la MI y la amplificación paramétrica si bombeo y sonda están lo bastante separados [28].

**Procedimiento (muestra C, p. 4425; Fig. 2).**
1. Bombeo en **1544.2 nm**, sonda en **1524.5 nm** (~90 FSR): poca interacción paramétrica y solape espacial casi unitario.
2. Adquisiciones de disparo único del bombeo y la sonda en estado "frío" y "caliente" dentro de una misma secuencia (el VOA cambia la potencia en tiempo real), para eliminar el jitter del disparo.
3. Caliente: **12.7 dBm de bombeo en chip** (potencia de entrada menos el acoplo por el borde), con ensanchamiento térmico claro. Sonda a **≈ −13 dBm en chip**, sin ensanchamiento térmico propio.
4. Ambos láseres se barren con el PZT interno (onda triangular). El bombeo se barre despacio (**106.68 GHz/s**) para evitar el ring-down. La sonda se barre con otro período, desfasada para que su resonancia coincida en el tiempo con la región calentada por el bombeo.
5. De las posiciones fría y caliente salen δω_pump y δω_probe; de las ecs. (1)–(2), $\delta\omega_{\rm SPM}=\delta\omega_{\rm probe}-\delta\omega_{\rm pump}$ y $\delta\omega_{\rm thermal}=2\delta\omega_{\rm pump}-\delta\omega_{\rm probe}$ (despeje propio).
6. n₂ desde la ec. (3): ω₀, δω_SPM y |a|² (energía intracavidad) se miden; **F** se obtiene con COMSOL 2D axisimétrico. Para el cladding usan n₂(SiO₂) = 2.2×10⁻²⁰ m²/W [31]; el resultado es poco sensible a ese valor.
7. n₀ de cada muestra: se recupera por simulación a partir del n_g medido.
8. Cada muestra se midió **6 veces**; la incertidumbre de la Tabla 1 es la dispersión de esas medidas.

## Resultados principales
**Tabla 1 (copiada del PDF):**

| Muestra | Bombeo/sonda (nm) | FSR (GHz) | n_g (bombeo) | β₂ (ps²/km) | n₀ | n₂ (m²/W) |
|---|---|---|---|---|---|---|
| A | 1550.87 / 1525.12 | 28.12 | 1.8654 | 1142.39 | 1.9071 | (1.6227 ± 0.0213)×10⁻¹⁹ |
| B | 1547.61 / 1523.49 | 27.69 | 1.8943 | 980.86 | 1.9782 | (2.2515 ± 0.0327)×10⁻¹⁹ |
| C | 1544.18 / 1524.53 | 27.66 | 1.8975 | 1010.28 | 1.9884 | (2.3523 ± 0.0484)×10⁻¹⁹ |
| D | 1547.86 / 1525.59 | 27.55 | 1.9034 | 990.98 | 1.9948 | (2.4390 ± 0.0463)×10⁻¹⁹ |

| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección, R, gap | 3000 × 250 nm; 912 µm; 1 µm | — | Fig. 3a, p. 4426 |
| FSR, Q_i | ~28 GHz; ~2×10⁷ | — | p. 4425 |
| β₂ | ~1000 (981–1142 según la muestra) | ps²/km | p. 4425, Tabla 1 |
| Bombeo en chip (caliente) / sonda en chip | 12.7 / ≈ −13 | dBm | p. 4425 |
| Velocidad de barrido del bombeo | 106.68 | GHz/s | p. 4425 |
| Separación bombeo–sonda | ~90 FSR (~20 nm) | — | p. 4425 |
| n₂(SiO₂) usado para el cladding | 2.2×10⁻²⁰ | m²/W | p. 4426 [31] |
| Diferencia de campo modal bombeo/sonda | ~2 % (despreciada) | — | p. 4424 |
| Pendiente ln χ⁽³⁾ frente a ln χ⁽¹⁾ | **4.044**, R² = 0.9998 | — | Fig. 4b |
| Medidas por muestra | 6 | — | p. 4426 |

## Ecuaciones clave
- **Ec. (1):** $\delta\omega_{\rm pump}=\delta\omega_{\rm thermal}+\delta\omega_{\rm SPM}$.
- **Ec. (2):** $\delta\omega_{\rm probe}=\delta\omega_{\rm thermal}+\delta\omega_{\rm XPM}=\delta\omega_{\rm thermal}+2\,\delta\omega_{\rm SPM}$.
- **Ec. (3)**, corrimiento por SPM (teoría de perturbaciones de Helmholtz, ref. [23]):
  $$\frac{\delta\omega_{\rm SPM}}{\omega_0}=-\frac{\varepsilon_0 c}{2}\,|a|^2\,\frac{\int n_0^2\,n_2\,|\mathbf F|^4\,dV}{\int n_0\,n_g\,|\mathbf F|^2\,dV}$$
  ω₀: frecuencia angular de resonancia; **F**: campo modal, normalizado con $\frac{\varepsilon_0}{2}\int n_0^2|\mathbf F|^2dV=1$; n₀: índice del material (función de la posición: SiN o SiO₂); n_g: índice de grupo; |a|²: energía intracavidad; c: velocidad de la luz. El signo negativo indica corrimiento al rojo para n₂ > 0. Las integrales recorren el núcleo y el cladding, cada uno con su n₂.
- **Regla de Miller** (p. 4426): $\chi^{(3)}\propto\left(\chi^{(1)}\right)^4$, con $\chi^{(3)}=\dfrac{4\varepsilon_0 c\,n_0^2}{3}\,n_2$ y $\chi^{(1)}=n_0^2-1$.
- Consecuencia (despeje propio): $n_2\propto (n_0^2-1)^4/n_0^2$.

## Figuras clave
- **Fig. 1:** (a) principio: resonancias del bombeo (térmico + SPM) y de la sonda (térmico + XPM) en cavidad fría y caliente; (b) montaje.
- **Fig. 2:** (a) transmisión de disparo único del bombeo y la sonda frente al tiempo (0–0.5 s) con la señal triangular del PZT; (b, c) zoom de los modos bombeo y sonda, fríos y calientes, con δω_pump y δω_probe marcados (el bombeo muestra el perfil triangular térmico).
- **Fig. 3:** (a) sección 3000 × 250 nm, R = 912 µm, en SiO₂; (b) modo TE fundamental simulado.
- **Fig. 4:** (a) D_int de las cuatro muestras de 1520 a 1600 nm (eje de +20 a −140 GHz; curvas descendentes, dispersión normal); (b) ln χ⁽³⁾ (de −47.7 a −47.1, ln(m²/V²)) frente a ln χ⁽¹⁾ (0.95–1.1), recta de pendiente 4.044.

## Limitaciones y advertencias de los autores
- Se desprecia la diferencia (~2 %) entre los campos de bombeo y sonda (p. 4424).
- Requiere suprimir la interacción paramétrica: dispersión normal fuerte y bombeo y sonda separados (~90 FSR) y contrapropagantes (p. 4425).
- n₀ no se midió por elipsometría: se recuperó por simulación desde el n_g medido (p. 4426), así que depende del modelo de la geometría (espesor y ancho reales).
- La validación del método es indirecta: que los cuatro puntos sigan Miller (pendiente ≈ 4) (p. 4426).
- Datos no públicos; se piden a los autores. Z. Ye es fundador de Qoretek, la fundición de los chips (conflicto declarado).
- **Advertencias propias:**
  - Las incertidumbres de la Tabla 1 (1–2 %) son la repetibilidad de 6 medidas; no incluyen errores sistemáticos de |a|² (acoplo, Q, potencia en chip) ni del modelo de **F**.
  - La pendiente 4.044 sale de solo cuatro puntos, tres de ellos agrupados (n₀ = 1.978–1.995); el punto A domina la pendiente.
  - Aunque prometen el "thermo-optic absorption coefficient", el artículo no da ningún valor numérico de dn/dT ni de absorción.
  - La ref. [23] (Gao et al.) aparece citada como Nat. Commun. 13, 4978 (2022); en el resto del proyecto ese artículo figura como Nat. Commun. 13, 3323 (2022). Comprobar cuál es la correcta antes de citarla.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **VERIFICACIÓN DE LOS PARES (n₀, n₂) DE LA GUÍA:** la guía dice 1.62 / 2.25 / 2.35 / 2.44 ×10⁻¹⁹ m²/W para n₀ = 1.907 / 1.978 / 1.988 / 1.995. **Confirmado** por la Tabla 1: (1.6227 ± 0.0213), (2.2515 ± 0.0327), (2.3523 ± 0.0484), (2.4390 ± 0.0463) ×10⁻¹⁹ m²/W para n₀ = 1.9071, 1.9782, 1.9884, 1.9948. Solo hay redondeo (1.9948 → 1.995). Conviene añadir las incertidumbres y precisar que n₀ es el índice del material recuperado por simulación a ~1550 nm, no elipsometría.
- **Regla "n₀ < 1.95 → bajar n₂":**
  - Cualitativamente, **sí se justifica**: n₂ crece monótonamente con n₀, y la regla de Miller con pendiente 4.044 lo respalda.
  - Pero **el umbral 1.95 no está en el artículo**: no hay ninguna muestra entre 1.907 y 1.978. Es interpolación.
  - Con Miller anclado en la muestra D (cálculo propio, $n_2=2.439\times10^{-19}\,[(n_0^2-1)/(1.9948^2-1)]^4(1.9948/n_0)^2$): n₂ = 1.58 / 1.74 / **2.00** / 2.19 / 2.39 / 2.50 ×10⁻¹⁹ m²/W para n₀ = 1.90 / 1.92 / 1.95 / 1.97 / 1.99 / 2.00. La pendiente reproducida con la Tabla 1 es 4.044.
  - Por tanto, la regla útil no es un umbral sino una **escala continua**: cada −0.01 en n₀ cerca de 1.99 baja n₂ ≈ 5 %. Recomendación: reescribirla en la guía como "n₂ ∝ (n₀²−1)⁴/n₀² (Miller, verificada por Tian 2026 de n₀ = 1.907 a 1.995)".
- **Para la GNLSE y la LLE (pasos 2, 6, 7):** con el Sellmeier de Luke (n = 1.996 a 1.55 µm, LPCVD recocido), el punto más cercano es D: **n₂ ≈ 2.44×10⁻¹⁹ m²/W**. Gao 2022 da (2.2 ± 0.1)×10⁻¹⁹ para n₀ = 2.00, unos 10 % menos; la diferencia está fuera de las barras de Tian (que solo son de repetibilidad). Intervalo razonable para el proyecto: 2.2–2.45×10⁻¹⁹ m²/W.
- **Para el FDE:** su guía de 250 nm × 3 µm tiene β₂ ≈ +1000 ps²/km, del mismo orden que el esperado para nuestra guía de 400 nm (+200 a +800 ps²/km). Es un dato de comparación para el β₂ del paso 2.
- **Método para el anillo add-drop:** más sencillo que el pump-probe modulado de Ikeda 2008 (no requiere EOM ni detección a GHz), pero exige Q alto: con Q_i ~ 2×10⁷ bastaron 12.7 dBm. En el anillo en agua (Q_L ≈ 10⁴), el δω_SPM sería del orden de 10³ veces menor a igual potencia (|a|² crece con Q; estimación propia); el método probablemente no sea aplicable allí, pero sí en un anillo de prueba en SiO₂ de la misma fundición.
- **Contraste con la guía:** la guía describe el artículo como "n₂(n₀) por la regla de Miller"; precisión: el artículo es un **método de medida**, y la regla de Miller es su comprobación de consistencia.

## Frases textuales útiles
- "By leveraging the fact that the XPM coefficient is twice that of SPM [1], we express the resonance frequency shifts of the pump and probe modes as follows" (p. 4424).
- "A linear fit of ln(χ(3)) versus ln(χ(1)) yields a slope of 4.044 with R2 = 0.9998, closely matching the theoretical scaling exponent of 4 predicted by Miller's rule" (p. 4426).
- "Based on the experimentally measured group index (ng), the material refractive index (n0) for the four silicon nitride compositions was retrieved via numerical simulations" (p. 4426).
- "In this calculation, the n2 of SiO2 is taken as 2.2 × 10−20 m2·W−1 [31]. Since it is an order of magnitude smaller than that of silicon nitride, the final result exhibits low sensitivity to its exact magnitude" (p. 4426).

## Referencias que vale la pena seguir
- [23] M. Gao, Q.-F. Yang, Q.-X. Ji et al., Nat. Commun. 13, 4978 (2022), tal como lo cita Tian; es el artículo de espectroscopía fototérmica de n₂ (verificar volumen y página).
- [24] X. Lu, J. Y. Lee, S. Rogers et al., Opt. Express 22, 30826 (2014): XPM con modulación EO para separar térmico y Kerr.
- [25] T. Carmon, L. Yang, K. J. Vahala, Opt. Express 12, 4742 (2004): ensanchamiento térmico de resonancias.
- [27] Z. Ye, H. Jia, Z. Huang et al., Photonics Res. 11, 558 (2023): proceso sustractivo DUV de los chips.
- [28] X. Cui, X. Hao, Z. Ye et al., Opt. Lett. 50, 5666 (2025): supresión de MI en dispersión normal.
- [32] R. C. Miller, Appl. Phys. Lett. 5, 17 (1964); [33] W. Ettoumi et al., Opt. Express 18, 6613 (2010): regla de Miller generalizada para χ⁽³⁾.
- [20] J. Cardenas et al., Opt. Lett. 40, 4138 (2015): n₂ por ensanchamiento SPM en guía.
