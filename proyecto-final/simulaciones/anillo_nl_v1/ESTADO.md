# ESTADO — `anillo_nl_v1` · fenómenos no lineales dentro de anillos de Si₃N₄

## 0. LÉEME PRIMERO

**Creado el 2026-11-26. Actualizado el 2026-11-26:** `paso10` y `paso11` corridos y validados
(órdenes 1–3 del plan de anillos). Hito R1 (2 dic): mapa D₂(W, cladding) ✔ y biestabilidad
validada ✔ → **R1 cumplido por adelantado**. **2026-11-29:** `paso12_xpm_fwm` corrido y validado (§3-bis);
es el núcleo del hito R2 (9 dic).

**Qué es.** Estudio de fenómenos no lineales dentro de anillos (cambio de enfoque del 2026-11-25,
pedido del profesor: SPM, XPM, FWM estimulada por debajo del umbral; fase 2: oscilación/peines en
dispersión normal). Teoría y plan: `proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf`.
Se creó copiando la infraestructura de `seccion_v1` (`comun/`, `main.py`).

**Todo es Python, sin Lumerical** (no aplica la regla de turno de la tesis). Usa las tablas FDE de la
guía RECTA de `seccion_v1/resultados/paso02_dispersion_h400` (HDF5; solo lectura).

**Modo de sensado: VOLUMEN (bulk)**, sin funcionalización (decisión vigente del proyecto).

**Arreglo de infraestructura.** `comun/almacen.py` ahora lee/escribe JSON con `encoding="utf-8"`
(el Python de Windows usaba cp1252 y reventaba con caracteres como ≈). `seccion_v1` conserva la
versión antigua.

## 1. Pasos

| paso | qué | herramienta | estado |
|---|---|---|---|
| `paso10_dispersion_anillo` | resonancias ω_μ por β(ω_μ)L = 2π(m₀+μ) con spline de n_eff(ω); D_k por ajuste polinómico en ±15 THz; 120 casos (SiO₂/agua × TE/TM × 8 anchos × R 18.24/50/100/200 µm); derivados de FWM para Q_L = 1e4, 1e5, 1.87e5 | Python | ✔ 26/11 (~10 s): VALIDACION OK; 8 casos `confiable=False` (§2) |
| `paso11_spm_biestabilidad` | cúbica ρ[1+(ζ−ρ)²] = f²; estabilidad de un modo 1+(ζ−ρ)(ζ−3ρ) ≥ 0; RK4 con barrido lento (dζ/dτ = 0.003) de ida y vuelta; tabla de umbrales | Python | ✔ 26/11 (~33 s): VALIDACION OK (§3) |
| `paso12_xpm_fwm` | 3 modos acoplados (bomba dinámica, señal, idler; todos los términos Kerr) con RK4; validaciones V0–V4; ancho de banda de FWM frente a W, cladding y R; compromiso radio–umbral–dispersión; espectro de conversión | Python | ✔ 29/11 (~17 s): VALIDACION OK (§3-bis) |
| FDE curvo | corrige la dispersión de la guía recta (orden O6) | FDE curvado | **pendiente** (necesita Lumerical libre) |

Contratos: `resultados/<paso>/<firma>/salida.json`. Figuras: `figuras/<paso>/`.

## 2. Resultados de paso10 (dispersión del anillo)

Convención: D₂ < 0 es dispersión normal. Semi-ancho de banda de FWM: μ₃dB = √(κ/(2|D₂|)),
Δλ₃dB = μ₃dB·FSR (no depende de R).

**Validación (OK):**
- FSR del anillo W 0.8 µm en agua, R = 18.2372 µm: **10.268 nm** en 1553.66 nm (FSR local interpolado a la λ de la tesis), frente a 10.264 nm
  del FDTD 3D de la tesis (W 0.85 µm): **+0.04 %** (tolerancia 1 %). La primera versión daba +0.58 % porque comparaba en la resonancia más cercana (1557.26 nm) y el FSR escala con λ².
- D₂ por resonancias frente a −(c/n_g)D₁²β₂: peor caso **0.86 %** (TE0, R ≥ 50 µm; tolerancia 2 %).
- 8 casos marcados `confiable=False`: TM0 en agua con W 1.8 y 2.2 µm (todas las R), diferencias de
  6–13 % por cruces de modos ya señalados en `seccion_v1/ESTADO.md` §1-bis. No usarlos.

**Resultados clave (R = 100 µm, TE0)**, D₂/2π en MHz y semi-ancho de FWM con Q_L = 1e5 en nm:

| W (µm) | D₂/2π SiO₂ | ±Δλ₃dB SiO₂ | D₂/2π agua | ±Δλ₃dB agua |
|---|---|---|---|---|
| 0.8 | −82.5 | 6.5 | −79.3 | 6.5 |
| 1.0 | −51.3 | 8.1 | −42.9 | 8.8 |
| 1.5 | −29.6 | 10.7 | −23.2 | 12.0 |
| 2.2 | −26.0 | 11.5 | −21.8 | 12.4 |

Lectura:
- Las guías anchas y el agua dan la dispersión **menos normal** (más ancho de banda de FWM); por
  encima de W ≈ 1.8 µm la ganancia se satura (agua: −21.7 en W 1.8, −21.8 en W 2.2).
- **TM0 es 3–4 veces más normal** (D₂ ≈ −81 a −190 MHz en SiO₂, R = 100 µm) y su semi-ancho de FWM
  es ≈ 4.7–6.7 nm.
- Todo sigue siendo normal: ninguna configuración anómala en 1550 nm (coherente con `seccion_v1`).
- Figuras: `figuras/paso10_dispersion_anillo/D2_y_ancho_fwm_vs_W` y `Dint_vs_lambda_sio2_te`
  (marcador hueco = no confiable).

## 3. Resultados de paso11 (SPM y biestabilidad)

Ecuación de un modo normalizada: dΨ/dτ = −(1+iζ)Ψ + i|Ψ|²Ψ + f; τ = κt/2, ζ = 2(ω₀−ω_p)/κ,
f² = P_in/P_th; P_th = κ² n_g² L/(8ηγc²); la potencia mínima de biestabilidad es 1.54 P_th.

**Validación (OK):**
- f² crítico numérico **1.5396** = 8/(3√3) = 1.5396.
- Saltos simulados frente a pliegues analíticos: errores entre **−0.056 y +0.064** en ζ (tolerancia
  0.08). Signo sistemático: la ida salta después del pliegue y la vuelta antes, por retraso del
  barrido finito y ralentización cerca del pliegue.
- Monoestables: f² = 0.5, sin histéresis (Δρ = 7e-3); f² = 1.0, Δρ = 0.047 (retraso del barrido, no
  biestabilidad).

**Tabla de umbrales** (P_th / potencia mínima de biestabilidad; η = 0.5 salvo el sensor):

| anillo | Q_L | FWHM | P_th / P_biest,mín | realce |
|---|---|---|---|---|
| sensor de la tesis, agua, W 0.8, R 18.24 µm (η 0.487) | 9536 | 162 pm | 16.3 W / 25.0 W | 19 |
| SiO₂ W 1.0, R 18.24 µm | 1.87e5 | 8.3 pm | 45.2 / 69.5 mW | 393 |
| SiO₂ W 1.5, R 18.24 µm | 1.87e5 | 8.3 pm | 53.7 / 82.6 mW | 394 |
| SiO₂ W 1.5, R 50 µm | 1.87e5 | 8.3 pm | 148 / 228 mW | 143 |
| SiO₂ W 1.5, R 100 µm | 1.87e5 | 8.3 pm | 297 / 457 mW | 72 |
| SiO₂ W 2.2, R 100 µm | 1.87e5 | 8.3 pm | 390 / 601 mW | 72 |
| SiO₂ W 1.5, R 200 µm | 1.87e5 | 8.3 pm | 593 / 912 mW | 36 |

Q_L = 1.87e5 es el Q_int de la tesis (3.74e5) en acoplo crítico (supuesto). Realce = P_circulante/P_in.

**Anillo SiO₂ W 1.5, R 100 µm** (figura through frente a λ del láser, 10–800 mW): a 800 mW
(f² = 2.7) la resonancia se corre ≈ 11 pm y aparece histéresis; a 400 mW (f² = 1.35, monoestable) la
pequeña diferencia ida/vuelta es retraso del barrido. (El corrimiento de 11 pm se lee de la figura;
no está en el contrato.)

Figuras: `figuras/paso11_spm_biestabilidad/biestabilidad_normalizada` y
`through_vs_lambda_anillo_sio2_R100`.

## 3-bis. Resultados de paso12 (XPM y FWM estimulada, tres modos)

Modelo normalizado como paso11 (τ = κt/2, Ψ = √(2g/κ)a), mismo g para los tres modos, cada modo en el
marco de su láser con ω_i = 2ω_p − ω_s. Bomba en lo alto de su resonancia caliente (ζ_p = ρ, f_p² = ρ),
señal en su resonancia caliente (ζ_s = 2ρ) ⇒ desajuste del idler u = 2Δ/κ = d_μ − 2ρ, con
d_μ = 2(ω_μ + ω_−μ − 2ω₀)/κ ≈ 2D₂μ²/κ (en la física se usan las resonancias exactas de paso10).

**Resultado analítico nuevo (derivado en el docstring del paso):** con señal e idler lineales y la bomba
fija, la eficiencia exacta es **η_FWM = 4η²ρ² / [(1 − ρ²)² + u²]**; la fórmula del PDF,
4η²ρ²/(1 + u²), es su límite ρ ≪ 1. Consecuencia: en dispersión normal u ≤ −2ρ, y entonces
η_FWM ≤ 4η²ρ²/(1 + ρ²)² ≤ η² = −6 dB (acoplo crítico); la cota se alcanza en ρ = 1.

**Validación (OK):**
- V0: los coeficientes Kerr (XPM ×2, FWM ×1 en señal/idler, ×2 en la bomba) proyectando |A|²A por FFT:
  error 7.6e-15.
- V1: RK4 frente a 4η²ρ²/(1+u²) con ρ = 0.05, u ∈ [−6, 6]: **0.50 %** (tolerancia 2 %).
- V2: RK4 frente a la solución lineal exacta con ρ = 0.3 y 0.7: **6e-7** (tolerancia 0.5 %). La fórmula
  débil se equivoca 21 % (ρ = 0.3) y 284 % (ρ = 0.7): **no usarla por encima de ρ ≈ 0.1**.
- V3: XPM, pico de una sonda débil frente al corrimiento de la bomba: cocientes 2.0015 / 2.0030 / 2.0051
  para ρ = 0.3 / 0.6 / 1.0 (tolerancia 1 %; el residuo es la FWM con el idler lejano, d_μ = 200).
- V4: tasa de crecimiento sin entrada de señal frente a −1 + Re√(ρ² − (Δ/κ)²) (unidades de κ/2):
  error ≤ 4e-4 en los 12 casos. Con d_μ = +2 (anómala, de prueba) el umbral cae en ρ = 1; con d_μ = −2
  (normal) la tasa es −1 para todo ρ ≤ 3: **confirma que en dispersión normal no hay oscilación
  paramétrica con la bomba en lo alto de su resonancia.** Se evitó ρ = |Δ/κ| (punto excepcional:
  autovalor doble, el ajuste exponencial se sesga; primer intento con ρ = 0.5 daba −0.94 frente a −1).

**Ancho de banda (TE₀, Q_L = 1.87e5 supuesto también en agua para comparar dispersión):**
- Baja potencia: coincide con paso10 (SiO₂ W 1.5: ±7.80 nm). Agua da 7–12 % más ancho que SiO₂ en
  W ≥ 1.0 µm (W 1.5: ±8.74 frente a ±7.80 nm). No depende de R (marcadores superpuestos).
- **Con Kerr** (u = −(|d₂|μ² + 2ρ), mitad del máximo de la fórmula exacta): μ₃dB se multiplica por
  √(√(2(1+ρ²)² − (1−ρ²)²) − 2ρ) = **0.775 en ρ = 0.5** (SiO₂ W 1.5: ±7.80 → ±6.05 nm). En dispersión
  normal el Kerr estrecha la banda.

**Compromiso radio–umbral–dispersión** (SiO₂, P_p = 30 mW, η = 0.5, escalado D₂ ∝ 1/R², P_th ∝ R,
contrastado con las 4 radios de paso10): η_FWM en la resonancia vecina (μ = 1) tiene un **óptimo en R**:

| W (µm) | R óptimo (µm) | η(μ=1) máx. | ρ en el óptimo |
|---|---|---|---|
| 1.0 | ≈ 37 | −14.0 dB | 0.33 |
| 1.5 | ≈ 29 | −13.4 dB | 0.35 |
| 2.2 | ≈ 26 | −14.8 dB | 0.30 |

Con R pequeño la resonancia vecina cae fuera de banda (η ∝ R²); con R grande sube P_th (η ∝ 1/R²).

**Espectro, SiO₂ W 1.5 µm, R = 100 µm** (P_th = 297 mW): RK4 en μ = 1…15 frente a la solución lineal
exacta, error 5e-8. η(μ=1) = −29.5 / −15.9 / −8.2 dB y η(μ=10) = −44.8 / −31.2 / −22.5 dB para
P_p = 10 / 50 / 150 mW. Corrimiento XPM de la sonda: 0.28 / 1.40 / 4.19 pm.

Figuras (`figuras/paso12_xpm_fwm/`): `validacion_tres_modos`, `ancho_banda_fwm_vs_dispersion_y_radio`
(figura central), `espectro_conversion_sio2_W1500_R100`.

## 4. Cómo correr

Desde `proyecto-final/simulaciones/anillo_nl_v1/`, con el Python de Linux (`main.py` lanza cada
paso con el Python de Windows):

    python3 main.py                              # todos los pasos
    python3 main.py --solo paso10_dispersion_anillo
    python3 main.py --desde paso11_spm_biestabilidad
    python3 main.py --listar

`paso10` lee la firma vigente de `seccion_v1/resultados/paso02_dispersion_h400/_actual.json`;
`paso11` y `paso12` leen el contrato de `paso10`. Correr `paso10` antes que los demás.

## 5. Supuestos abiertos

1. Dispersión de guía **RECTA**: falta el FDE curvo (orden O6); con R ≥ 18 µm el efecto es pequeño
   pero puede mover D₂ algunos %.
2. n_g² en g (la literatura usa n_eff² o n₀²).
3. n₂ = 2.4e-19 m²/W: con el de Porcel, γ es 3.6× menor y los umbrales 3.6× mayores.
4. Q_int = 3.74e5 de la tesis y acoplo crítico, supuestos.
5. Sin efecto termo-óptico (en CW suele dominar).
6. Estabilidad solo frente al mismo modo; MI/FWM hacia otros modos queda para la LLE (pendiente).

## 6. Siguientes

- Llevar a la teoría (PDF §6) la fórmula exacta η = 4η²ρ²/[(1−ρ²)²+u²], la cota −6 dB en dispersión
  normal y el óptimo de radio de paso12.
- LLE con split-step (O8): reproducir paso12 a baja potencia y el umbral de MI.
- Lecturas de FWM/XPM en anillos (O5).
- FDE curvo cuando el Lumerical esté libre.
