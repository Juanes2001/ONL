# Handoff 2026-11-29 18:28 — Anillos no lineales: órdenes 1–3 cerradas y teoría revisada

Rama: `taller-02-y-apuntes` · Último commit: `4b4b439 Proyecto final: cierre de la línea de supercontinuo para sensado (semanas 1-2)` · Handoff anterior: ninguno (este es el primero)

## 1. Objetivo

**Proyecto final de Óptica No Lineal (UNAL 2026-II).** El 2026-11-25 el profesor pidió cambiar el enfoque. Ahora se estudian **fenómenos no lineales dentro de anillos resonadores de Si₃N₄** (400 nm de espesor, 1550 nm) y se usa la dispersión del anillo como perilla.
- **Fase 1:** SPM, XPM y FWM estimulada por debajo del umbral.
- **Fase 2, si alcanza el tiempo:** oscilación en dispersión normal con cruce de modos, reproduciendo Xue 2015.
- **Exposición:** el plan supone el 17 de diciembre; la fecha está por confirmar.

**Sesión (25–29 nov):**
- cerrar la línea de supercontinuo;
- escribir la teoría y el plan;
- crear el estudio `anillo_nl_v1` y correr dispersión (paso10) y SPM (paso11);
- revisar el documento de teoría;
- dejar la contextualización y esta skill de handoffs.

## 2. En qué estado terminó todo

- **Estudio activo:** `proyecto-final/simulaciones/anillo_nl_v1/`. Es todo Python y no usa Lumerical. Se corre con `python3 main.py` desde esa carpeta; el orquestador lanza los pasos con el Python de Windows.
- **`paso10_dispersion_anillo` ✔ (validación OK).**
  - Método: resonancias por β(ω_μ)L = 2π(m₀+μ), a partir de las tablas FDE de guía recta de `seccion_v1/paso02`; 120 casos.
  - FSR del anillo de la tesis: 10.268 nm frente a 10.264 nm del FDTD 3D, **+0.04 %** en 1553.66 nm.
  - D₂ frente a −(c/n_g)D₁²β₂: peor diferencia 0.86 %.
  - 8 casos marcados `confiable=False`: TM0 en agua con W de 1.8 y 2.2 µm.
  - Todo es dispersión normal. Con R = 100 µm, TE0 y SiO₂, D₂/2π = −82.5 / −51.3 / −29.6 / −26.0 MHz para W = 0.8 / 1.0 / 1.5 / 2.2 µm. El semi-ancho de FWM con Q_L = 1e5 va de ±6.5 a ±11.5 nm.
- **`paso11_spm_biestabilidad` ✔ (validación OK).**
  - f² crítico = 1.5396 = 8/(3√3).
  - Los saltos del RK4 frente a los pliegues analíticos quedan dentro de ±0.064 en ζ (tolerancia 0.08).
  - Umbrales P_th:

    | Anillo | P_th |
    |---|---|
    | Sensor de la tesis en agua | 16.3 W (inviable) |
    | SiO₂, W 1.0, R 18.24 µm | 45.2 mW |
    | SiO₂, W 1.5, R 18.24 µm | 53.7 mW |
    | SiO₂, W 1.5, R 100 µm | 297 mW |
    | SiO₂, W 1.5, R 200 µm | 593 mW |

    En SiO₂ se usa Q_L = 1.87e5, un valor supuesto.
- **Hallazgos:**
  - Hay un compromiso radio–umbral–dispersión. Con R pequeño el umbral es bajo pero μ_3dB < 1; con R grande caben 4–6 resonancias en banda, pero el umbral es alto.
  - En dispersión normal, con la bomba en lo alto de su resonancia, no hay oscilación paramétrica. Por eso la fase 2 necesita cruce de modos.
- **Hito R1 (2 dic):** cumplido el 26 nov.
- **Documento rector:** `proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf` (18 pp.). Se revisó y corrigió el 2026-11-29; ver §3.
- **Pendiente de Juanes:**
  - la fecha de la exposición;
  - si se hace commit (nada tiene commit desde `4b4b439`).
- **Procesos corriendo:** ninguno.

## 3. Qué archivos se cambiaron y qué se tocó

| archivo | qué cambió | ¿commit? |
|---|---|---|
| `proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.tex/.pdf` | Teoría y plan (lo redactó documentalista el 25 nov). El 29 nov se corrigió: signo de D₂ (§2.2), realce de "pocos mW" a "decenas de mW" (§1.4), signo intermedio de la XPM (§5), afirmación sin fuente del "otro 1.54" (§7.2), cota f² > 2 en dispersión normal (§7.2). También se añadió el recuadro "Actualización con las simulaciones" tras la tabla 1 (diferencias del 3–8 %) y se marcaron O2–O4 como hechas, R1 como cumplido y paso12 como siguiente. | no |
| `proyecto-final/anillos-no-lineal/codigo/figuras_teoria.py` + `figuras/fig_a…fig_f` | En la figura 1 el drop ahora sale hacia atrás. Las figuras están regeneradas. | no |
| `proyecto-final/anillos-no-lineal/codigo/estimaciones.py` | Primeras cifras analíticas; corresponden a la tabla 1 del PDF. | no |
| `proyecto-final/anillos-no-lineal/plan-accion-anillos-no-lineales.md` | Versión corta del plan. **Desactualizada:** O2–O4 aparecen sin marcar como hechas. | no |
| `proyecto-final/simulaciones/anillo_nl_v1/` (todo) | Estudio nuevo: `main.py`, `comun/` copiado de `seccion_v1` (`almacen.py` ahora usa `encoding="utf-8"`), `pasos/paso10_dispersion_anillo.py`, `pasos/paso11_spm_biestabilidad.py`, `ESTADO.md`, `resultados/` y `figuras/`. | no |
| `notas/bitacora-sesiones.md` | Entradas del 25, 26 y 27 nov. En la del 25, los pendientes de supercontinuo están tachados como obsoletos. | no |
| `notas/retomar-en-otro-dispositivo.md` | Reescrito con el estado al 29 nov. | no |
| `notas/contexto-proyecto.md` | Añadido el aviso de vigencia y la sección "0. Estado actual"; el cuerpo es histórico. | no |
| `CLAUDE.md` | "Proyecto final: decisiones vigentes" apunta ahora al enfoque de anillos y a `anillo_nl_v1`. | no |
| `.claude/skills/genera-contextualizacion/SKILL.md` | Skill nueva, que genera este tipo de handoff. | no |
| `notas/handoffs/` | Carpeta nueva con este handoff y su `README.md`. | no |

Fuentes clave que se leyeron:
- `proyecto-final/simulaciones/seccion_v1/ESTADO.md` §1-bis (tablas FDE);
- `proyecto-final/lecturas/2026-11-19/03-teoria-microanillos/` y `04-anillos-normal-agua/` (fichas de lectura).

## 4. Qué intentos fallaron

- **Validación de paso10 (primer intento).** Falló con un 13.5 % de diferencia en D₂ para TM0 en guías anchas con agua; la causa son los cruces de modos de las tablas FDE. Se restringió la validación a TE0 y se añadió la bandera `confiable` (≤ 2 %).
- **Comparación del FSR en la λ equivocada.** Se comparaba en la resonancia más cercana (1557.26 nm) y daba +0.58 %. Ahora el FSR local se interpola en 1553.66 nm y da +0.04 %.
- **`almacen.py` con el Python de Windows.** Daba `UnicodeEncodeError` (cp1252) al escribir JSON con caracteres como ≈. Se resolvió con `encoding="utf-8"` en todas las lecturas y escrituras.
- **f² crítico en paso11.** Con una rejilla salía 1.5435 y luego 1.5400, por falta de resolución. Ahora se biseca sobre el máximo continuo del discriminante (`minimize_scalar`) y da 1.5396.
- **LaTeX.**
  - `\ng` ya estaba definido; se renombró a `\ngr`.
  - Con babel en español, `\,\%` en modo matemático da "Incompatible glue units"; hay que escribir `\%`.
- **Permisos.** Un `rm` con `$S/*` lo bloqueó el control de seguridad. No se insistió: se usó una carpeta nueva.
- **Agentes.** Los agentes personalizados no se cargan a mitad de sesión; hay que reiniciar Claude Code.
- **archivista (Haiku)** afirmó que un `.tex` estaba versionado y no lo estaba. Hay que verificar sus afirmaciones sobre git.

## 5. Próximos pasos

1. **`paso12_xpm_fwm`** en `proyecto-final/simulaciones/anillo_nl_v1/pasos/`, añadido a `ORDEN` y `DESCRIPCION` de `main.py`. Es el núcleo del proyecto y lleva al hito R2 (9 dic). Integra 3 modos acoplados (bomba dinámica, señal e idler) con RK4. Debe validar:
   - η_FWM = 4η²ρ²/(1+(2Δ/κ)²) para ρ ≪ 1 (error < 2 %);
   - el corrimiento XPM = 2 × el de la SPM;
   - el umbral ρ² > 1+(Δ/κ)².

   Debe producir la figura central "ancho de banda de FWM frente a dispersión (W, cladding) y radio", usando los D₂ de paso10. Está terminado cuando `python3 main.py` muestre ✔ en paso12 y `ESTADO.md` esté actualizado.
2. **Lecturas O5** (documentalista): Absil 2000 y Turner 2008, conversión por FWM en microanillos. Las referencias están citadas de memoria y hay que verificarlas. Si no hay acceso abierto, Juanes descarga los PDF a `bibliografia/papers/por-leer/`.
3. **Actualizar `plan-accion-anillos-no-lineales.md`:** marcar O2–O4 como hechas.
4. **LLE con split-step (O8).** Debe reproducir paso12 a baja potencia y el umbral de MI f² = 1 en ζ₀ = 1 con un D₂ > 0 de prueba. Después viene la fase 2 con Xue 2015.
5. **FDE curvo en Lumerical (O6),** solo si está libre de la tesis. Antes se usa la skill `recursos-simulaciones` y `python3 scripts/ram_lumerical.py --fde`.
6. **Preguntar a Juanes** la fecha de la exposición y si hace commit.

**Reglas para estos pasos:**
- No hacer commit ni push sin orden de Juanes.
- La tesis tiene prioridad en Lumerical y en el cluster; nunca se mata nada sin preguntar.
- Antes de importar `h5py`, poner `HDF5_USE_FILE_LOCKING=FALSE`.
- Figuras en PNG y PDF, con ejes con magnitud y unidades.
- Las cifras se verifican contra `salida.json` antes de informarlas.
- documentalista redacta los documentos largos y archivista mueve archivos.
