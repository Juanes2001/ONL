# ESTADO — `seccion_v1` · sección transversal de SiN para χ⁽³⁾ en un anillo add-drop refractómetro

## 0. LÉEME PRIMERO

**Creado el 2026-10-04. Actualizado el 2026-11-19:** `paso00` (VALIDACION OK) y `paso02`
(barrido completo, 70 min) corridos; `paso02b` (dispersión vs n_analito) en curso. Resultados
del Hito 1 en §1-bis. Plan vigente: `proyecto-final/plan-accion-sc-sensado.md`.
Primera apertura de sesión del 2026-11-19: cuelgue de apertura conocido (CPU congelada en 3 s,
29 MB, 3 h); matado con autorización de Juanes y relanzado: abrió normal (skill
`lumerical-arranque-simulaciones`, sección "El cuelgue de apertura").
Plan físico y criterios: `proyecto-final/plan-simulaciones-seccion.md`.

**Modo de sensado: VOLUMEN (bulk).** El anillo sensor es un **refractómetro**, sin foco en
sustancias específicas. El cladding superior es el analito líquido completo, n = 1.33 → 1.37,
**sin capa funcionalizada**. ⚠ La detección **superficial** (funcionalización) se
abordará **más adelante** en el proyecto; este estudio no la modela.

Antes de lanzar cualquier paso con Lumerical: skill `recursos-simulaciones`. ONL **solo**
corre si el Lumerical local está libre de la tesis (fotonica-integrada) y la RAM alcanza.
Para esperar sin tocar nada:

    scripts/esperar_lumerical_libre.sh --fde      # sale con 0 cuando se puede lanzar

## 1. Pasos

| paso | qué | herramienta | estado |
|---|---|---|---|
| `paso00_validacion` | reproduce la guía 800×400 de la tesis (n_eff 1.59673, n_g 1.97978; tolerancias 0.1 % y 0.3 %) + diferencia con la malla de producción | FDE | ✔ 19/11: n_eff 1.596725 (ref 1.596728), n_g 1.979776 (ref 1.979784); producción ±0.001 % · 38 s |
| `paso01_materiales` | Sellmeier SiN (Luke 2015) y SiO₂ (Malitson 1965) anclados a 1.99 / 1.4469; agua de Segelstein anclada a 1.33 | Python | ✔ 04/10: D_mat SiO₂ 21.9 ps/(nm·km) ✓, agua 47.05 dB/cm ✓, residuo del ajuste 9.6e-4 ✓; D_mat(1550): SiN −6.6, agua +189 |
| `paso02_dispersion_h400` | H = 400 nm: 8 anchos × 25 λ (1.0–2.2 µm) × {SiO₂, analito} × {TE0, TM0}; sensado n = 1.33–1.37 (5 puntos) | FDE (440 solves) | ✔ 19/11 (4215 s): **ninguna configuración anómala en 1550 nm**; ver §1-bis |
| `paso02b_dispersion_vs_analito` | W = 1.0/1.5/2.2 µm × n_analito 1.33–1.37 × 25 λ: β(ω; n), ∂β₂/∂n, γ(λ), q_clad(λ) para la GNLSE de la arquitectura B | FDE (375 solves) | ✔ 19/11 (3320 s): TE ∂β₂/∂n = +148 / +354 / +128 ps²/km/RIU (W 1.0/1.5/2.2); TM −3000 a −5800 (pero TM descartado) |
| `paso03_espesor_referencia` | H = 400–900 nm × 3 anchos, SiO₂: frontera normal/anómala (solo referencia) | FDE (~234 solves) | **pendiente** |
| `paso04_curvatura` | anchos finalistas × R 20–120 µm × 7 λ: α_bend (PML), n_g, β₂ del modo curvado, FSR, D1, D2 | FDE curvado | **pendiente** (necesita paso02) |
| `paso05_cifras_no_lineales` | Q_int, P_th del anillo (all-pass y add-drop), S_bulk, S/FWHM, L_D, L_NL, N; elige el candidato para la GNLSE | Python | pendiente (necesita paso02) |
| `paso06_gnlse` | primer espectro de SC (RK4IP, Taylor hasta β₄, self-steepening, sin Raman) | Python | pendiente (necesita paso05) |

## 1-bis. Resultados del Hito 1 (paso02, 2026-11-19)

β₂ ≈ −1.275·D a 1550 nm (β₂ en ps²/km, D en ps/(nm·km)).

| modo | W (µm) | cladding | D (ps/nm/km) | β₂ (ps²/km) | γ (W⁻¹m⁻¹) | A_eff (µm²) | Γ_abs clad | S_bulk (nm/RIU) |
|---|---|---|---|---|---|---|---|---|
| TE0 | 1.0 | analito 1.33 | −700 | +893 | 1.40 | 0.70 | 0.187 | 140 |
| TE0 | 1.5 | analito 1.33 | −374 | +477 | 1.14 | 0.86 | 0.127 | 94 |
| TE0 | 2.2 | analito 1.33 | −344 | +439 | 0.84 | 1.17 | 0.105 | 78 |
| TE0 | 1.0 | SiO₂ | −805 | +1027 | 1.25 | 0.79 | 0.239 | — |
| TE0 | 1.5 | SiO₂ | −465 | +593 | 1.05 | 0.94 | 0.168 | — |
| TE0 | 2.2 | SiO₂ | −402 | +512 | 0.78 | 1.26 | 0.140 | — |
| TM0 | 1.0–2.6 | ambos | −1140 a −1860 | +1450 a +2370 | 0.42–0.72 | 1.4–2.4 | 0.25–0.37 | 195–227 |

Lectura:
- **Todo es dispersión normal** en 1550 nm, como predecía la literatura (Mbonde 2023, Fig. 1d).
  El estimado de +400 a +800 ps²/km de la guía del estado del arte queda confirmado para TE0.
- **El agua hace la dispersión menos normal** que el óxido (−20 % en D para W ≥ 1.2 µm), como
  indicaban Diakonov 2024 y Moille 2025.
- **TE0 ancho (W ≥ 1.5 µm) da la dispersión normal más pequeña y plana** (D entre −250 y −420
  ps/(nm·km) en 1.05–2.15 µm): el perfil ideal para un SC ANDi plano y coherente.
- **TM0 es 3–4× más normal** y con γ la mitad: descartado para el SC. En W = 2.2 y 2.6 µm la curva
  D(λ) del TM0 tiene saltos por cruces con otros modos (no confiable por encima de ~1.9 µm).
- W = 0.6 y 0.8 µm pierden el guiado por encima de ~1.7–2.0 µm: descartados.
- Finalistas para `paso02b` y la GNLSE: **TE0, W = 1.0 / 1.5 / 2.2 µm**.

## 1-ter. Arquitectura B: SC con el analito como cladding (paso07, 2026-11-19)

GNLSE (`comun/gnlse_v2.py`, validada) con β(ω; n) completo, γ(n) y α(ω; n) = 1 dB/cm + Γ_abs·α_agua
de paso02b; sech² 100 fs a 1550 nm; z = 2/5/10 mm; con y sin absorción del agua (control).
Sensibilidad a z = 5 mm (pendiente lineal sobre n = 1.33–1.37):

| W (µm) | E (pJ) | borde azul −20 dB, con agua / sin agua (nm/RIU) | borde rojo, con / sin (nm/RIU) | transmisión (dB/RIU) |
|---|---|---|---|---|
| 1.0 | 300 | +171 / +119 | −60 / −37 | −8.8 |
| 1.5 | 300 | +277 / +153 | −87 / −88 | −7.0 |
| **1.5** | **1000** | **+377 / +331** | **−143 / −117** | −7.8 |
| 2.2 | 1000 | +217 / +147 | −113 / −72 | −6.8 |

Lectura: al subir n, el SC **se angosta** (β₂ sube y γ baja con n) y pierde potencia (más Γ en el
agua). El mejor caso (TE W = 1.5 µm, 1 nJ) mueve el borde azul ~15 nm entre 1.33 y 1.37
(≈ +380 nm/RIU) y el ancho total ≈ −520 nm/RIU: del orden del corrimiento de resonancia del anillo
sensor (94–140 nm/RIU), pero sin resonador. La mayor parte es dispersiva (el control sin agua da
+331 nm/RIU); la absorción del agua suma en el flanco azul (pico de 1450 nm).
Cautelas: rejilla espectral ~1 nm (por eso alguna pendiente sale 0.0); el borde a −20 dB depende
también de la energía del pulso → falta la robustez (semana 3: ±5 % de energía, tolerancias, T).

## 1-quater. Semana 2: mapa de diseño de B y robustez a la energía (paso08, 2026-11-23)

396 corridas de la GNLSE (72 min): TE₀, W = 1.0/1.5/2.2 µm × E = 30–2000 pJ × z = 1–10 mm × n =
1.33–1.37, más E·(1 ± 5 %) en n = 1.33/1.35/1.37; bordes interpolados (sin cuantización).
Métrica de robustez: Δn_eq = cambio de índice que imita ±5 % de energía.

| métrica (con agua, mediana en z = 3–6 mm) | W, E | S_n | Δn_eq canal solo | Δn_eq diferencial | error de escala |
|---|---|---|---|---|---|
| ancho −20 dB | **1.5 µm, 1 nJ** | **−485 nm/RIU** | 3.1e-2 | 1.8e-4 | **0.5 %** |
| ancho −20 dB | 2.2 µm, 1 nJ | −334 nm/RIU | 4.4e-2 | 1.8e-4 | 0.4 % |
| borde azul −20 dB | 1.5 µm, 1 nJ | +370 nm/RIU | 2.8e-2 | 1.6e-3 | 3.9 % |
| cociente azul/rojo | 1.5 µm, 300 pJ | −13.8 dB/RIU | 5.2e-3 | 3.0e-4 | 0.8 % |
| ancho −20 dB | 1.5 µm, 2 nJ | −721 nm/RIU | 2.5e-2 | 1.0e-2 | 26 % |

Lectura:
- **Canal solo: NO robusto.** Subir n angosta el SC igual que bajar la energía (los dos efectos son
  casi degenerados): ±5 % de energía imita Δn ≈ 0.03 RIU, casi todo el rango.
- **Diferencial** (canal de referencia con agua pura, mismo pulso): mejora 10–30× en general. La
  fluctuación de energía deja de producir offset (a Δn = 0 no hay error) y se vuelve un **error de
  escala** de 0.5–5 %. ⚠ Corrección: el 7.6e-6 de la corrida rápida y algunas celdas de 1e-5 son
  cancelaciones accidentales (cruces por cero de la derivada mixta); usar las medianas.
- **Punto de operación de B:** TE₀, W = 1.5 µm, E = 1 nJ, z ≈ 4–6 mm, ancho −20 dB diferencial.
  Respaldo: W = 2.2 µm, 1 nJ. A 2 nJ empeora (el SC entra en la absorción del agua).
- Límite práctico de lectura: con S ≈ 485 nm/RIU, un OSA de 20 pm da ~4e-5 RIU por muestra.
- Figuras: `figuras/paso08_mapa_diseno_B/mapa_{anchom20,azulm20,cociente_az_rojo_dB}` (corregidas
  el 23/11: el eje log de energía ocultaba las energías < 1 nJ; regenerables con
  `pasos/paso08_mapa_diseno_B.py --solo-figuras`).

## 1-quinquies. Adelanto de la semana 3: arquitectura A (paso09, 2026-11-23)

SC en guía de SiO₂ (TE₀, W = 1.5 µm, 1 nJ, 5 mm → 1226–1843 nm a −20 dB) filtrado por el anillo
add-drop sensor (analítico; n_eff(λ; n) del FDE de W = 0.8 µm en agua; R = 18.35 µm; pérdida
Γ·α_agua + 7.8 dB/cm).
- **κ de la tesis son coeficientes de CAMPO** (0.22 y 0.17): con ellos FSR = 10.216 nm (tesis
  10.264, −0.5 %), FWHM = 212 pm (163, +30 %), Q_L = 7348 (9536, −23 %). No se ajustó nada.
- El SC ilumina ~60 resonancias; **S crece con λ**: 148 (1250 nm) → 190 (1550) → 245 nm/RIU (1856).
- Una resonancia sola es ambigua cada 0.054 RIU (S·Δn = FSR); la dispersión de S(λ) entre
  resonancias rompe esa ambigüedad: ventaja propia del SC.
- Lectura ratiométrica drop/through en la misma λ: inmune a la energía del pulso por construcción.

## 2. Cómo correr (cuando el Lumerical esté libre)

Desde `proyecto-final/simulaciones/seccion_v1/`, con el Python de Linux (`main.py` lanza
cada paso con el Python de Windows, que es el que ve lumapi):

    python3 main.py --solo paso00_validacion                  # 1) DEBE dar VALIDACION OK
    python3 main.py --perfil rapido --desde paso02_dispersion_h400   # 2) humo end-to-end, minutos
    python3 main.py --desde paso02_dispersion_h400            # 3) producción (horas: en background)

- Barridos interrumpidos: relanzar el MISMO comando con `--reanudar`. Conserva lo ya
  calculado (`flags/computed`); sin esa opción, la carpeta de la firma se borra.
- Correr en background y vigilar con `vigilancia-procesos-largos`: marcadores = stdout
  (una línea por solve) y `flags/computed` del HDF5.
- La sesión MODE abre una vez por paso y se cierra en `finally`.

## 3. Verificaciones hechas sin Lumerical (2026-10-04)

- `pruebas_sin_lumerical.py` (Python de Windows): 6/6 OK. β₂ de un n_eff sintético
  (error 0.09 %), signo de D, solitón N = 1 tras 5 L_D (error 1e-11), fase de SPM γP₀L
  exacta, ensanchamiento lineal de un gaussiano √10 exacto, energía conservada a 5e-4.
- Cadena completa paso02 → 04 → 05 → 06 con un `app` de Lumerical SIMULADO (perfil
  rápido, en el scratchpad): corre de punta a punta, escribe HDF5, contratos y figuras.
  Las cifras del simulacro no son física.
- No verificado (solo se sabrá con Lumerical): nombres de propiedades del FDE curvado
  con PML (`y min bc` … = "PML"; si fallan, lanzan error) y la selección TE0/TM0 en
  guías anchas multimodo.

## 4. Supuestos abiertos

1. n₂ del agua (2.7e-20 m²/W) sin verificar; su peso en γ es pequeño.
2. Pérdida extra: SiO₂ 1.0 dB/cm; analito 7.0 dB/cm (curva + acopladores de la tesis,
   job 3247). El agua se calcula aparte con Γ_abs.
3. P_th usa n_g en lugar de "n" (orden de magnitud).
4. Coeficientes del Sellmeier de Luke tomados de refractiveindex.info: confirmarlos con el
   artículo (DOI verificado).
5. La dispersión del analito es la del agua desplazada a n = 1.33 (la del analito real puede
   diferir).
