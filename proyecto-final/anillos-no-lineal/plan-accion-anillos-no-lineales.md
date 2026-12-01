# Plan de acción: fenómenos no lineales en anillos de Si₃N₄ (2026-11-25)

Versión corta (consulta rápida) de las secciones 9 y 10 de `teoria-y-plan-anillos-no-lineales.pdf`.
Cambio de enfoque pedido por el profesor el 2026-11-25: de supercontinuo para sensado (cerrado en el
commit `4b4b439`) a **SPM, XPM y FWM estimulada dentro de anillos** de Si₃N₄ (400 nm, 1550 nm),
jugando con la dispersión. Ruta: fase 1 = SPM, XPM, FWM por debajo del umbral; fase 2 (si alcanza
el tiempo) = oscilación paramétrica/peines en dispersión normal con acoplo de modos.

**Ventana:** 26 nov – 17 dic 2026. **La fecha exacta de la exposición está POR CONFIRMAR con Juanes.**

## Cronograma e hitos

| Semana | Fechas | Tareas |
|---|---|---|
| 1 | 26 nov – 2 dic | PDF de teoría; lecturas de FWM/XPM en anillos que faltan en las fichas; estudio `simulaciones/anillo_nl_v1`; dispersión del anillo ω_μ y D_int desde las tablas FDE (3 anchos × óxido/agua); SPM (cúbica + integración temporal). |
| 2 | 3 – 9 dic | XPM; FWM (eficiencia frente a μ, potencia, W, cladding, radio); LLE y validaciones; FDE curvo en Lumerical si está libre. |
| 3 | 10 – 17 dic | Fase 2 (oscilación en dispersión normal con cruce de modos, primero reproduciendo Xue 2015); figuras finales, informe y diapositivas; colchón. |

- **R1 (2 dic):** mapa D₂(W, cladding) y curva de biestabilidad validada.
- **R2 (9 dic):** figura central "ancho de banda de FWM frente a dispersión" y compromiso radio–umbral.
- **R3:** exposición (fecha por confirmar).

## Alcance mínimo para una buena exposición

1. Dispersión del anillo y sus perillas.
2. SPM: resonancia inclinada, biestabilidad y tabla de umbrales agua frente a óxido.
3. XPM: factor 2 demostrado numéricamente.
4. FWM: eficiencia y ancho de banda controlados por la dispersión, con modos acoplados validados contra la LLE.
5. Límites declarados: efecto térmico, incertidumbre de n₂, β₂ de guía recta.

Extensión si hay tiempo: fase 2.

## Riesgos

- Lumerical ocupado por la tesis: el plan no depende de él (hay tablas n_eff(λ)).
- n₂ incierto (Porcel da un γ 3.6 veces menor que el valor central 2.4e-19 m²/W).
- Q del óxido y acoplos supuestos (Q_int = 3.74e5 de la tesis; la tabla de estimaciones usa acoplos supuestos).

## Primeras órdenes de ejecución

| # | Orden | Quién |
|---|---|---|
| O1 | `anillos-no-lineal/codigo/estimaciones.py` (primeras cifras) | **hecha** (Opus) |
| O2 | Crear el estudio `anillo_nl_v1` desde `_plantilla` | Opus |
| O3 | `paso10`: dispersión del anillo desde las tablas FDE (Python) | Opus |
| O4 | `paso11`: SPM y biestabilidad (Python) | Opus |
| O5 | Lecturas de FWM/XPM en anillos (Juanes descarga los PDF a `bibliografia/papers/por-leer` si no hay acceso) | documentalista |
| O6 | FDE curvo (Lumerical), solo con turno libre y RAM suficiente | Opus (tras `recursos-simulaciones`) |
| O7 | `paso12`: XPM y FWM | Opus |
| O8 | LLE (split-step) y sus validaciones | Opus |

## Cifras clave de las primeras estimaciones (de `estimaciones.py`; guía recta, acoplos supuestos)

- Anillo sensor en agua (Q_L ≈ 9.5e3): P_th ≈ 15.8 W → los fenómenos no lineales se estudian en anillos con óxido.
- Óxido, R = 18 µm: P_th ≈ 43–69 mW según W, pero μ_3dB = 0.6–0.8 (dispersión normal fuerte).
- Óxido, R = 100 µm: P_th ≈ 0.24–0.38 W, μ_3dB = 3.1–4.3: compromiso radio–umbral–dispersión.
