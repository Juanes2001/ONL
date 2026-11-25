---
titulo: "Octave-spanning supercontinuum generation in a wafer-scale, low loss deuterated silicon nitride waveguide"
autores: "Wang, Y.; Cao, Y.; Tobing, L.; Chowdury, A.; Choi, J.; Sohn, B.-U.; et al. (Chen, Lee, Ng, Luo, Tan)"
anio: 2026
revista: "Opt. Express 34(11), 20843–20853"
doi: "10.1364/OE.588127"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/oe-34-11-20843.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [SiN deuterado, SiD4, baja temperatura, BEOL, 8 pulgadas, supercontinuo, dispersión anómala, fisión de solitones, GNLSE, split-step, ruido OPPM, coherencia g12, Michelson asimétrico, 1555 nm]
relevancia_proyecto: media
---

# Wang 2026: SC de 1.7 octavas (587–1883 nm a −30 dB) en SiN deuterado de 1500 × 800 nm, régimen **anómalo** (β₂ = −53.5 ps²/km), con GNLSE sin Raman validada; |g₁₂| = 0.81 medida solo a 350 pJ, y muy baja (simulada) a 1700 pJ

## Resumen (3–5 líneas)
Guía de SiN **deuterado** (SiD₄ en lugar de SiH₄; el sobretono Si–H pasa de 1.52 µm a ~2.1 µm) depositada en un solo paso a **< 400 °C** en obleas de 8″, **1500 × 800 nm**, **L = 5.21 cm**, pérdida **0.54 dB/cm** por recorte, acoplo **3.67 dB/faceta**. Diseñada con **GVD anómala** en 1555 nm (β₂ = −53.5 ps²/km). Con pulsos de un láser de fibra de "500 fs" (autocorrelación ≈ **400 fs**, usada en la simulación), 20 MHz, y **1700 pJ antes del acoplo (≈ 729 pJ en la guía, P₀ ≈ 1.6 kW, N ≈ 38)**, el SC va de **587 a 1883 nm a −30 dB** (619–1844 nm a −20 dB; 575–2124 nm a −40 dB). Una GNLSE con dispersión hasta β₄, pérdida, SPM y autoinclinación (**sin Raman**), resuelta por **split-step Fourier**, reproduce los espectros. La coherencia **medida** (Michelson asimétrico) a **350 pJ** da |g₁₂| promedio ponderado = **0.81** en 1425–1675 nm; a **1700 pJ solo se simula** y es mucho menor (|g₁₂| ≈ 1 solo en el primer ~1 cm).

## Pregunta y contexto
- El SiN de baja pérdida requiere LPCVD (~800 °C) y recocido a 1050–1200 °C para eliminar los enlaces Si–H, y las películas gruesas (> 650 nm, necesarias para la dispersión anómala) sufren estrés que obliga a zanjas y depósitos multipaso (Sec. 1, refs. [16, 17]).
- El SiN deuterado evita el recocido y permite películas gruesas en un paso a temperatura BEOL. Antes solo se había hecho a nivel de chip y en guías de pocos mm [25, 26]; aquí se hace a escala de oblea y en guías de cm (Sec. 1).

## Plataforma / dispositivo
- **Proceso (Sec. 2):** 5 µm de SiO₂ térmico sobre Si; **800 nm de SiN por CVD con SiD₄**, un solo paso, < 400 °C; litografía DUV; grabado; cladding superior de SiO₂ por CVD. Oblea de 8″.
- **Elipsometría:** Woollam VASE de 1000 a 2000 nm, ángulos de 65°, 70° y 75°, modelo de Cauchy. El índice del material varía de ≈ 1.928 (1000 nm) a ≈ 1.922 (2000 nm) (Fig. 1a, eje derecho). En el texto: **n₀ = 1.92**.
- **Guía:** canal de **1500 nm (ancho) × 800 nm (alto)**, modo **TE₀** (cuasi-TE). Espiral con radio de curvatura de **100 µm** (Fig. 1c). Tapers inversos a la entrada y salida.
- **Longitudes del recorte:** 1.51, 2.51, 3.71 y 5.21 cm. **Pérdida de 0.54 dB/cm** (ajuste y = −0.5391x − 7.3426, R² = 0.99) y **acoplo de 7.34 dB por las dos facetas (3.67 dB/faceta)** (Fig. 1b).
- **Dispositivo del SC: L = 5.21 cm.**

## Métodos
**Experimento (Sec. 3).**
- Láser de fibra con amarre de modos, "500 fs", **20 MHz**, ≈ 1555 nm, todo con fibra PM; polarización ajustada al modo cuasi-TE; acoplo por fibras lensadas a tope.
- Autocorrelación antes del chip: FWHM ≈ 0.248 (unidades del eje del autocorrelador; el texto dice "ms", probablemente tiempo de barrido), que "corresponds to a pulse duration of around **400 fs**" (Fig. 2b).
- Dos OSA: 450–1750 nm y 1600–2200 nm.
- Barrido de energía (antes del acoplo): 350 pJ sin EDFA (Fig. 2d, luz roja visible), y con EDFA 600, 950, 1450 y 1700 pJ (Fig. 3).

**Simulación (Sec. 3).**
- **GNLSE, ec. (1)**, resuelta por **split-step Fourier** (no dan paso, ventana ni número de puntos).
- Incluye: pérdida lineal (0.54 dB/cm), dispersión hasta 4.º orden, SPM, autoinclinación. **No incluye Raman** (no se menciona respuesta retardada).
- β(ω) = n_eff(ω)ω/c con n_eff de FEM; Taylor: **β₂ = −5.35×10⁻²⁶ s²/m, β₃ = −3.5×10⁻⁴¹ s³/m, β₄ = 2.5×10⁻⁵⁵ s⁴/m**.
- **γ = S² n₂ 2π/(λA_eff)**, con λ = 1555 nm, **n₂ ≃ 2.4×10⁻¹⁹ m²/W tomado de Ikeda 2008 [27]** ("due to a similar fabrication process"), factor de autoinclinación **S = n_g/n₀ = 2.01/1.92 ≈ 1.047** → **γ ≈ 0.924 W⁻¹m⁻¹**. A_eff no se da; el implícito es ≈ 1.15 µm² (cálculo propio).
- **τ_shock = 1/ω₀** (sin corrección por dispersión de A_eff).
- Pulso de entrada **sech, T_FWHM = 400 fs, T₀ = 227 fs**. Energías acopladas: E_in × 10^(−0.367): **150 pJ (de 350 pJ)** y **729 pJ (de 1700 pJ)**; **P₀ = E/(2T₀) ≈ 330 W y 1606 W**.

**Escalas (Sec. 3, valores del artículo; comprobados con cálculo propio):**

| E de entrada | E acoplada | P₀ | L_NL = 1/(γP₀) | N = √(L_D/L_NL) | L_MI ≈ 16 L_NL | L_fis = L_D/N |
|---|---|---|---|---|---|---|
| 350 pJ | 150 pJ | 330 W | 3.3 mm | ≈ 17 | ≈ 5.3 cm | ≈ 5.6 cm |
| 1700 pJ | 729 pJ | 1606 W | 0.7 mm | ≈ 38 | ≈ 1.1 cm | ≈ 2.5 cm |

con L_D = T₀²/|β₂| ≈ 0.96 m.

**Coherencia: medida (Sec. 3, Fig. 5a).**
- Michelson asimétrico [28]: acoplador 90:10; brazo del 90 % en espacio libre con espejo fijo M1 y espejo M2 en una platina motorizada (retardo variable); brazo del 10 % con ~11 m de fibra (retardo fijo, iguala pulsos consecutivos). Recombinación en un 50:50 y OSA. Se interfieren dos pulsos de SC sucesivos.
- |g₁₂(λ)| desde la visibilidad (ec. 2), y promedio ponderado por el espectro (ec. 3) en **1425–1675 nm** (se excluyen los extremos ruidosos del rango observable de 1400–1700 nm, limitado por la baja potencia y el acoplo espacio libre–fibra; el acoplador de 3 dB tiene 200 nm de ancho de banda).

**Coherencia: simulada (Sec. 3).**
- **50 realizaciones** con ruido cuántico de "one photon per mode" (OPPM) [2], generado **en el dominio de la frecuencia**: $A_{\rm noise}(\omega)=\sqrt{\tfrac12\hbar|\omega|\Delta f}\;\xi(\omega)$, con $\xi=(r_1+ir_2)/\sqrt2$ (r₁, r₂ normales independientes de media 0 y varianza 1) y Δf el paso de la rejilla espectral. Se transforma al tiempo y se suma al sech determinista.
- g₁₂ por la ec. (4), promediando sobre todos los pares i < j, en 1400–1700 nm, y también en función de z (Fig. 5h).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección (ancho × alto) | 1500 × 800 | nm | Sec. 2, Fig. 1a |
| Longitud de la guía del SC | 5.21 | cm | Sec. 1, 3 |
| Radio de curvatura de la espiral | 100 | µm | Fig. 1c |
| Temperatura de depósito | < 400 | °C | Sec. 2 |
| Pérdida de propagación | 0.54 | dB/cm | Fig. 1b |
| Acoplo | 7.34 (dos facetas); 3.67 por faceta | dB | Fig. 1b |
| n₀ (material), n_g | 1.92; 2.01 | — | Sec. 3 |
| β₂ a 1555 nm | −53.5 ps²/km = −5.35×10⁻²⁶ s²/m (**anómalo**) | — | Sec. 2, 3 |
| β₃ | −3.5×10⁻⁴¹ | s³/m | Sec. 3 |
| β₄ | 2.5×10⁻⁵⁵ | s⁴/m | Sec. 3 |
| n₂ usado | 2.4×10⁻¹⁹ (de Ikeda 2008, SiN PECVD) | m²/W | Sec. 3 [27] |
| γ | 0.924 (incluye S² = 1.096) | W⁻¹m⁻¹ | Sec. 3 |
| Bomba | 1555 nm, 20 MHz, "500 fs" nominal / ≈ 400 fs medido (sech, T₀ = 227 fs) | — | Sec. 3, Fig. 2b |
| Energía máxima | 1700 pJ antes del acoplo; **≈ 729 pJ acoplados**; P₀ ≈ 1606 W | — | Sec. 3 |
| Ancho a −20 / −30 / −40 dB (1700 pJ) | 619–1844 (1225 nm) / **587–1883** (1296 nm) / 575–2124 (1549 nm) | nm | Sec. 3, 4 |
| Ancho a −20/−30/−40 dB frente a E (600 → 1700 pJ) | ≈ 320 → 1225 / ≈ 1100 → 1296 / ≈ 1220 → 1549 | nm | Fig. 4a (lectura) |
| Zona donde se forma la mayor parte del SC (1700 pJ, sim.) | primeros ≈ 1.5 cm | — | Fig. 4b |
| \|g₁₂\| medida, 350 pJ, promedio ponderado 1425–1675 nm | **0.81** | — | Sec. 3, ec. (3) |
| \|g₁₂\| simulada, 350 pJ | ≈ 1 en 1400–1700 nm | — | Fig. 5c |
| \|g₁₂\| simulada, 1700 pJ | ≈ 0.05–0.1 en 1400–1650 nm, sube a ≈ 0.3 hacia 1700 nm | — | Fig. 5g (lectura) |
| \|g₁₂\|(z) simulada, 1700 pJ | ≈ 1 hasta ~8–10 mm; ≈ 0.3 a 15 mm; ≈ 0.2 a 50 mm | — | Fig. 5h (lectura) |

## Ecuaciones clave
- **Ec. (1), GNLSE (forma impresa):**
  $$\frac{\partial A}{\partial z}=-\frac{\alpha}{2}+i\sum_{k\ge2}\beta_k\frac{i^k}{k!}\frac{\partial^kA}{\partial t^k}+i\gamma\left(1+i\tau_{\rm shock}\frac{\partial}{\partial t}\right)|A|^2A$$
  A: envolvente (√W); α: pérdida (0.54 dB/cm, convertir a m⁻¹); β_k: coeficientes de Taylor; γ: no lineal; τ_shock = 1/ω₀; t: tiempo retardado. **Errata:** al primer término le falta A: debe ser $-\tfrac{\alpha}{2}A$. El factor $i\cdot i^k=i^{k+1}$ y el signo de la autoinclinación coinciden con la forma de Dudley 2006 (convención $e^{-i\omega_0 t}$ para la portadora). No hay término Raman: equivale a f_R = 0.
- **Coeficiente no lineal (Sec. 3):** $\gamma=\dfrac{S^2\,n_2\,2\pi}{\lambda A_{\rm eff}}$, $S=n_g/n_0$. **Ojo:** el factor S² (corrección por "slow light" para guías de alto contraste) no es la definición estándar $\gamma=n_2\omega_0/(cA_{\rm eff})$; sube γ un 9.6 %.
- **Ec. (2), |g₁₂| desde el interferómetro:** $|g_{12}(\lambda)|=\dfrac{(I_1+I_2)\,V(\lambda)}{2\sqrt{I_1I_2}}$, con $V=(I_{\max}-I_{\min})/(I_{\max}+I_{\min})$; I₁, I₂: intensidades de cada brazo.
- **Ec. (3), coherencia global:** $\langle|g_{12}|\rangle=\dfrac{\int_{\lambda_1}^{\lambda_2}|g_{12}(\lambda)|P(\lambda)\,d\lambda}{\int_{\lambda_1}^{\lambda_2}P(\lambda)\,d\lambda}$, con P el espectro del SC de referencia.
- **Ec. (4), coherencia simulada:** $g^{(1)}_{12}(\lambda,z)=\dfrac{\left|\langle U_i^*(\lambda,z)U_j(\lambda,z)\rangle_{i<j}\right|}{\sqrt{\langle|U_i(\lambda,z)|^2\rangle\langle|U_j(\lambda,z)|^2\rangle}}$.
- **Ruido de entrada:** $A_{\rm noise}(\omega)=\sqrt{\tfrac12\hbar|\omega|\Delta f}\,\xi(\omega)$, $\xi=\tfrac{1}{\sqrt2}(r_1+ir_2)$. **Ojo:** se llama "one photon per mode", pero la energía por modo es ½ħω (medio fotón), como en Rebolledo-Salgado 2022; la normalización exacta (√W en tiempo frente a espectro) depende de la convención de la FFT y no se precisa.
- **Escalas:** $L_D=T_0^2/|\beta_2|$, $L_{NL}=1/(\gamma P_0)$, $N=\sqrt{L_D/L_{NL}}$, $P_0=E/(2T_0)$ (sech), $L_{MI}\approx16L_{NL}$, $L_{\rm fis}=L_D/N$ [2].

## Figuras clave
- **Fig. 1(a):** n_eff (1.85 → 1.70, de 1000 a 2000 nm), índice del material (1.928 → 1.922) y β₂ (eje de −50 a 200 ps²/km): anómalo con mínimo ≈ −50 ps²/km hacia 1400–1500 nm; cruza a normal cerca de 1750 nm y sube a ≈ +200 ps²/km en 2000 nm (lectura aproximada). Recuadro: modo TE₀ en 1500 × 800 nm. **(b)** pérdida de inserción (−8 a −11 dB) frente a longitud (1.5–5.5 cm). **(c)** espiral de 1.51 cm. **(d)** SEM de una guía de 1 µm.
- **Fig. 2(b):** autocorrelación con FWHM de 0.248 (eje "Time (s)" del barrido). **(d)** espectro a 350 pJ (600–2000 nm, 0 a −70 dB) frente a la referencia tras la fibra lensada.
- **Fig. 3:** espectros (b) medidos y (c) simulados a 600, 950, 1450 y 1700 pJ, de 500 a 2200 nm, de 0 a −60 dB. Buena concordancia en los bordes y en la onda dispersiva visible.
- **Fig. 4(a):** anchos a −20, −30 y −40 dB frente a energía (600–1700 pJ; 300–1600 nm). **(b)** evolución simulada en z (0–5.21 cm) de 500 a 2200 nm a 1700 pJ: compresión y fisión en ≈ 1.5 cm y luego onda dispersiva hacia ~600 nm.
- **Fig. 5:** (a) montaje del Michelson asimétrico; (b) franjas medidas de 1400 a 1700 nm; (c) |g₁₂| medida (cuadrados verdes, dispersos entre ≈ 0.6 y 1) y simulada (≈ 1) a 350 pJ con las 50 realizaciones; (d–f) zoom de franjas de 20 nm en 1.43, 1.55 y 1.66 µm; (g) |g₁₂| simulada a 1700 pJ, ≈ 0.05–0.1; (h) |g₁₂|(z) a 1700 pJ, de 1 a ≈ 0.2.

## Limitaciones y advertencias de los autores
- La coherencia solo se pudo medir en **1400–1700 nm** por la baja potencia y el acoplo espacio libre–fibra; los extremos ruidosos se excluyeron; el acoplador de 3 dB solo cubre 200 nm (Sec. 3).
- La |g₁₂| medida es algo menor que la simulada, atribuido al SNR bajo tras el acoplo espacio libre–fibra (Sec. 3).
- A 1700 pJ (N ≈ 38) la coherencia se degrada por MI y fisión de solitones de alto orden; el ruido de amplitud del láser también influye [31]. Proponen **acortar la guía** (|g₁₂| ≈ 1 para z < 1 cm) (Sec. 3, 4).
- A 350 pJ, L_MI y L_fis superan ligeramente la longitud de la guía, pero ya se ven onda dispersiva y MI, porque la ganancia de MI es acumulativa (Sec. 3).
- **Advertencias propias:**
  - El resumen y la conclusión dicen "500 fs", pero la autocorrelación y la simulación usan **400 fs**.
  - El "|g₁₂| > 0.81 across the measured spectrum" del resumen es en realidad un **promedio ponderado = 0.81** a **350 pJ** de entrada (150 pJ acoplados), no un mínimo, y solo en 1425–1675 nm.
  - Las energías citadas (350–1700 pJ) son **antes del acoplo**; en la guía hay 3.67 dB menos.
  - El n₂ es prestado (Ikeda 2008, PECVD), no medido en su material deuterado; γ incluye un factor S² no estándar.
  - Sin Raman, sin γ(ω), sin dispersión de A_eff; no se dan paso de integración ni rejilla.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Régimen distinto al del proyecto:** Wang es **anómalo** (β₂ = −53.5 ps²/km, fisión de solitones, N = 17–38), mientras que la guía de 400 nm del proyecto es **normal** (SPM + OWB). La validación sirve como **prueba del integrador GNLSE (paso 6)** en un régimen ruidoso, no como referencia física del SC del proyecto.
- **Caso de validación reproducible (paso 6):** β₂ = −5.35×10⁻²⁶ s²/m, β₃ = −3.5×10⁻⁴¹ s³/m, β₄ = 2.5×10⁻⁵⁵ s⁴/m, γ = 0.924 W⁻¹m⁻¹, α = 0.54 dB/cm, L = 5.21 cm, sech T₀ = 227 fs, P₀ = 330 W y 1606 W, λ₀ = 1555 nm, sin Raman, τ_shock = 1/ω₀. Debe reproducir: (i) los anchos de la Fig. 3c (587–1883 nm a −30 dB a 1606 W); (ii) la fisión en ≈ 1.5 cm (Fig. 4b); (iii) |g₁₂| ≈ 1 a 330 W y ≈ 0.05–0.1 a 1606 W con 50 realizaciones de ruido de medio fotón por modo; (iv) |g₁₂|(z) de la Fig. 5h.
- **Protocolo de coherencia para copiar:** 50 realizaciones, ruido en frecuencia con ½ħω por modo, g₁₂ promediado sobre pares i < j (ec. 4) y promedio ponderado (ec. 3). Es el mismo esquema que Rebolledo-Salgado 2022 (100 realizaciones, Wigner de medio fotón). En el régimen normal del proyecto se espera |g₁₂| ≈ 1.
- **Contraste con la guía:**
  - "587–1883 nm" a −30 dB: **confirmado**.
  - "500 fs, 1.7 nJ": confirmado como valores nominales, pero **la simulación usa 400 fs y la energía acoplada es ≈ 0.73 nJ** (1.7 nJ es antes del acoplo). La tabla de la guía debería decir "400 fs (500 fs nom.), 1.7 nJ antes del acoplo / 0.73 nJ en guía".
  - "an." (anómalo) en la tabla: **confirmado** (β₂ = −53.5 ps²/km).
  - "|g₁₂| > 0.81 (solo a energía baja)": **matizar** como "|g₁₂| medida = 0.81 (promedio ponderado, 1425–1675 nm) a 350 pJ antes del acoplo; a 1.7 nJ la |g₁₂| simulada cae a ≈ 0.1".
  - "GNLSE validada": confirmado, pero es una GNLSE **sin Raman**, con split-step Fourier y n₂ prestado de Ikeda (PECVD).

## Frases textuales útiles
- "In the simulations, we incorporate dispersion, linear loss, self-phase modulation (SPM), and self-steepening effects" (Sec. 3).
- "Here, n2 ≃ 2.4×10−19 m2/W reported in [27] is used due to a similar fabrication process applied for the SiN film fabrication" (Sec. 3).
- "Independent realizations of the optical field are obtained by seeding the input pulse with one-photon-per-mode (OPPM) quantum noise [2]" (Sec. 3).
- "Notably, for a propagation distance <1 cm, the coherence remains close to unity and is not significantly degraded by the modulation instability process" (Sec. 3).

## Referencias que vale la pena seguir
- [2] J. M. Dudley, S. Coen, Rev. Mod. Phys. 78, 1135 (2006): GNLSE, L_MI ≈ 16 L_NL, L_fis = L_D/N, ruido OPPM.
- [22] D. Bose et al., Light Sci. Appl. 13, 156 (2024): SiN de ultra baja pérdida sin recocido.
- [24] X. X. Chia, D. T. H. Tan, Nanophotonics 12, 1613 (2023): revisión del SiNx deuterado para óptica no lineal BEOL.
- [25] J. Chiles et al., Opt. Lett. 43, 1527 (2018): SiN deuterado para peines.
- [27] K. Ikeda et al., Opt. Express 16, 12987 (2008): fuente del n₂.
- [28] Y. Cao et al., Sci. Rep. 12, 9487 (2022): Michelson asimétrico para la coherencia del SC.
- [29] J. M. Dudley, S. Coen, Opt. Express 12, 2423 (2004); [30] G. Genty et al., JOSA B 28, 2301 (2011): coherencia global ponderada.
- [31] B. Sierro, A. Heidt, OSA Continuum 3, 2347 (2020): amplificación de ruido en ANDi.
