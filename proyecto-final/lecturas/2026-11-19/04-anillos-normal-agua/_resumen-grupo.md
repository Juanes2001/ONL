# Grupo 4: anillos en dispersión normal, bombeo pulsado, add-drop y agua (lecturas del 2026-11-19)

Los 11 artículos se pudieron leer completos de forma legal: en la página del editor, en PMC/Europe PMC, en arXiv o en el PDF que el grupo de los autores tiene en su sitio. **No hay ningún NO ACCESIBLE.**

## Tabla

| # | Archivo | Cita corta | Acceso | Una línea de por qué importa |
|---|---|---|---|---|
| 1 | `2025-moille-sin-aire-visible.md` | Moille et al., *Laser Photon. Rev.* 19, 2401746 (2025) | LEÍDO VÍA arXiv (2404.01577) | SiN de 410–430 nm con aire: el TE₀ es anómalo hasta > 500 THz, el TM₀ hasta ≈ 390 THz y con SiO₂ solo hasta ≈ 315 THz. Q_L ≈ 10⁵. |
| 2 | `2015-xue-pulsos-oscuros-normal.md` | Xue et al., *Nat. Photon.* 9, 594 (2015) | LEÍDO VÍA arXiv (1404.2865) | Pulsos oscuros con β₂ ≈ +190 ps²/km (550 nm × 2 µm). La LLE con split-step y desfases por modo para el cruce es la plantilla del paso 7. |
| 3 | `2017-obrzud-bombeo-pulsado-solitones.md` | Obrzud, Lecomte & Herr, *Nat. Photon.* 11, 600 (2017) | LEÍDO VÍA arXiv (1612.08993) | DKS determinista con bombeo pulsado y solo 3 mW de potencia media, en un Fabry–Pérot de fibra (no en un chip). |
| 4 | `2017-kim-anillos-concentricos-300nm.md` | Kim, S. et al., *Nat. Commun.* 8, 372 (2017) | LEÍDO COMPLETO (PMC5575100) | El D ≈ −1200 ps/(nm·km) es el del TE₁ de una guía de 2750 × 300 nm. Usaron Lumerical para los n_eff. |
| 5 | `2022-lihachev-platicones-self-injection.md` | Lihachev et al., *Nat. Commun.* 13, 1771 (2022) | LEÍDO COMPLETO (PMC8975808) | D₂/2π = −59.9 kHz (β₂ ≈ +94 ps²/km), Q₀ = 10⁷. Frases textuales sobre el espesor > 600 nm y las fundiciones < 400 nm. Eficiencia del 40 % en el chip. |
| 6 | `2024-diakonov-peine-anillo-objetivo-agua.md` | Diakonov et al., *npj Nanophotonics* 1, 47 (2024) | LEÍDO COMPLETO (nature.com, OA) | Peine + anillo objetivo. El caso con agua es solo numérico y lineal (FEM de Lumerical, n_eff complejo); el agua hace la D_int más cóncava. |
| 7 | `2021-castello-pedrero-anillo-sin-agua-tm1310.md` | Castelló-Pedrero et al., *Biomed. Opt. Express* 12, 7244 (2021) | LEÍDO COMPLETO (PMC8606153) | SiN de 300 × 1100 nm en agua: Q = 2575 (TE, 1550 nm), S = 164.8 nm/RIU, iLOD = 3.65 × 10⁻³ RIU. |
| 8 | `2013-wang-puerto-drop-peines.md` | Wang, P.-H. et al., *Opt. Express* 21, 22441 (2013) | LEÍDO COMPLETO (PDF de Purdue; arXiv 1305.7420) | Por el drop se ve el peine intracavidad. Modelo lineal de acoplo por vuelta (δ_e², δ_d², δ_p²) con números de prueba. |
| 9 | `2022-choi-peine-agua-toroide.md` | Choi, Gin & Su, *Opt. Express* 30, 8690 (2022) | LEÍDO COMPLETO (PMC8970704) | El único peine en agua: toroide de SiO₂ a 780 nm, Q ~ 5 × 10⁷, 20 mW, D₂/2π ≈ −0.5 a −1.2 MHz. |
| 10 | `2019-kim-anillos-acoplados-normal.md` | Kim, B. Y. et al., *Opt. Lett.* 44, 4475 (2019) | LEÍDO VÍA arXiv (1907.07164) | Arranque determinista en dispersión normal con anillos acoplados y calefactores: 40.6 % de eficiencia, 180 mW, SiN de 730 nm. |
| 11 | `2021-anderson-supercontinuo-resonante.md` | Anderson et al., *Optica* 8, 771 (2021) | LEÍDO VÍA arXiv (1909.00022) | Supercontinuo resonante: DKS con bombeo pulsado, 64 THz y ~2300 líneas a 27.88 GHz. Escribe la LLE con bombeo pulsado (ecs. 2–3). |

## NO ACCESIBLES
Ninguno.

Notas sobre el acceso:
- El sitio de Optica (opg.optica.org) bloqueó la descarga automática. Los artículos de BOE y OE se leyeron en PMC, y Wang 2013 en el PDF del grupo de Weiner.
- Moille 2025, Xue 2015, Obrzud 2017, Kim B. Y. 2019 y Anderson 2021 se leyeron en sus versiones de arXiv.
- De Xue 2015 y Wang 2013, los símbolos de las ecuaciones no se pudieron extraer del PDF. Las ecuaciones de sus fichas están reconstruidas y validadas contra los números del artículo, y así se indica en cada una.

## Contradicciones y correcciones respecto a la guía (`estado-del-arte-SiN-no-lineal.tex`)

1. **Lihachev 2022, eficiencia** (guía, l. 248: "≈30 % de eficiencia"). El artículo da **4 % medido de punta a punta** (de láser a peine fuera del chip, con 10 % de transmisión) y **≈40 % deducido en el chip**. Debe decir "≈40 % en el chip".
2. **Cociente de β₂ frente a los dispositivos de pulsos oscuros y platicones** (guía, l. 214: "entre cuatro y diez veces"). Con β₂ ≈ +500 ps²/km, el cociente es **≈2.6× frente a Xue** (β₂ = 190.7 ± 8.4 ps²/km) y **≈5× frente a Lihachev** (≈ +94 ps²/km, calculado de D₂/2π = −59.9 kHz). El rango correcto es de 2.5 a 5 veces.
3. **Potencia y Q de los pulsos oscuros** (guía, l. 214: "Q ≥ 10⁶, 20–200 mW"). Xue usó **≈0.85–1 W en el bus** (1.7 W fuera del chip) con **Q_L = 7.7–8.6 × 10⁵**. Kim B. Y. usó 115–200 mW; Lihachev ≤ 20 mW en el bus con Q₀ = 10⁷. Debe decir "Q_L ≳ 10⁶; de 20 mW a 1 W".
4. **Kim S. 2017, D ≈ −1200 ps/(nm·km)**. El valor existe, pero es el **D medido del modo TE₁ᵢₙ de una guía de 2750 nm × 300 nm**, no el del TE₀ de una strip de 300 nm. Equivale a β₂ ≈ +1530 ps²/km. Los n_eff se calcularon con **Lumerical** (lo dice en Resultados, no en Métodos).
5. **Wang 2013 y el puerto drop** (guía, l. 217 y ec. de la l. 344). Wang 2013 **no escribe** s_drop = √κ_ex2 A ni una LLE: usa un modelo lineal de potencia por vuelta (ecs. 1–3, con δ_e², δ_d², δ_p²). Es equivalente (δ² ≈ κ t_R), pero la ecuación conviene citarla de Wang 2016 o Herr 2014.
6. **Obrzud 2017** (guía, l. 215). Correcto, pero la demostración es en un **Fabry–Pérot de fibra** (FSR = 9.77 GHz, β₂ = −20 ps²/km, Q ≈ 3 × 10⁷), no en un chip.
7. **Moille 2025** (guía, l. 213 y 251). Correcto ("anómalo en 780–1060 nm"). Precisiones: también bombean en ≈980 nm, con una octava y H = 410 nm; Q_L ≈ 8 × 10⁴; el artículo no da datos de 1550 nm con agua.
8. **Confirmados:**
   - Castelló Q = 2575 (el valor bajo del rango de 2.6 × 10³ a 1.3 × 10⁴);
   - Choi: toroide de SiO₂ a 780 nm, Q ~ 5 × 10⁷, 20 mW;
   - Diakonov: el agua es solo numérica;
   - Kim B. Y.: 40.6 %;
   - Anderson: 64 THz, ~2200 líneas, 28 GHz;
   - el espesor > 600 nm para dispersión anómala (Lihachev; Wang 2013 dice > ~700 nm).

## Implicaciones para el anillo de 400 nm en agua

**Dispersión (FDE, paso02)**
- La guía de 400 nm a 1550 nm es normal con óxido; lo confirman tres fuentes independientes:
  - Lihachev: "film thickness exceeding 600 nm" para dispersión anómala;
  - Wang 2013: anómala solo por encima de ~700 nm con n = 2.07 y SiO₂;
  - Kim S.: 300 nm da D ≈ −1200 ps/(nm·km) en un modo de orden superior de una guía ancha.
- **El agua puede reducir la dispersión normal.** Diakonov (800 nm) encuentra que con agua "the concavity of the second-order dispersion is significantly increased" frente al óxido, y Moille muestra que bajar el índice del cladding (aire) extiende la anomalía. El rango de +400 a +800 ps²/km de la guía, interpolado con óxido, podría ser menor con agua. **El FDE debe calcular TE₀ y TM₀ con óxido y con agua** antes de fijar el β₂ de la LLE.
- Moille: con aire, el TE₀ es más anómalo que el TM₀ (límites de > 500 frente a ≈ 390 THz). Con H = 400 nm, el único par publicado es {RW = 600 nm, H = 400 nm} en aire (Fig. 6, solo γ).
- Usar las definiciones $D_{\rm int}=\sum_{k\ge2}D_k\mu^k/k!$, $D=-\partial^2(\omega n_{\rm eff})/\partial\omega^2$ (Moille) y $\beta_2=-2\pi D_2/(LD_1^3)=-n_gD_2/(cD_1^2)$ (Anderson).

**Q en agua y umbral**
- Q medido en agua:
  - **2575** para SiN de 300 nm, TE, 1550 nm (Castelló);
  - **4965** para TM a 1310 nm (Castelló);
  - FDTD 3D del proyecto: **9536**.
- Los dispositivos de dispersión normal que generan peines usan Q de **7.7 × 10⁵** (Xue) a **10⁷** (Lihachev). Es decir, de 80 a 1000 veces el del anillo en agua. Con P_th ∝ 1/Q², la potencia necesaria de 0.3–1 W en Xue pasaría a ~10³–10⁴ W con Q = 10⁴, aun con un β₂ parecido.
  - **Confirma que el anillo en agua no generará peine con bombeo CW.**
  - **Confirma la arquitectura de "separar funciones"**, la misma de Diakonov: el peine se genera con óxido y el anillo con agua es el sensor lineal.
- El único peine en agua (Choi) requirió Q ~ 5 × 10⁷ y 780 nm, donde el agua absorbe ~0.1 dB/cm.

**Arranque en dispersión normal (si se simula un anillo con óxido y Q alto)**
- Xue: el cruce de modos se modela como un desfase extra $\phi_\mu=2\pi\Delta f_\mu/\mathrm{FSR}$ en μ = 1, 2 en el paso lineal del split-step. Valores de prueba: Δf = 80–230 MHz, desintonía de 0.012–0.0215 rad, 0.3–0.4 W, γ = 0.89 W⁻¹m⁻¹, Q_L ≈ 8 × 10⁵.
- Kim B. Y.: el AMX controlado tiene un desdoblamiento de 7.1 GHz con FSR de 200/206 GHz.
- Lihachev: el self-injection locking estabiliza el platicón sin AMX.

**Bombeo pulsado**
- Obrzud y Anderson reducen la potencia media en un factor del orden del ciclo de trabajo, pero exigen f_rep = FSR o FSR/N.
- Con R ≈ 18–19 µm, el FSR es ≈ 1.2 THz: no hay fuente pulsada directa a esa tasa, y bombear cada N vueltas diluye la ventaja.
- La LLE con bombeo pulsado (Anderson, ecs. 2–3) queda documentada para un anillo con óxido de FSR de decenas de GHz.

**Puerto drop**
- Wang 2013 da una prueba lineal para el código add-drop: con δ_e² = δ_d² = 1.49 × 10⁻⁴ y δ_p² = 1.57 × 10⁻³ deben salir T_thru = 0.70 y T_drop = 0.028.
- Por encima del umbral, el bombeo en el drop satura.
- En el drop el bombeo queda al nivel de las líneas (−1.7 a +5.5 dB) y el ASE se filtra. Es el puerto natural para comparar el espectro intracavidad simulado.

**Sensor (régimen lineal)**
- Cifras de comparación (Castelló, 300 nm, TE, 1550 nm): S ≈ 165 nm/RIU, iLOD = λ/(Q·S) ≈ 3.7 × 10⁻³ RIU.
- Con el Q_L ≈ 9.5 × 10³ del proyecto y una S parecida, el iLOD bajaría a ~1 × 10⁻³ RIU. Hay que verificar la S con el FDE (∂n_eff/∂n_clad).
