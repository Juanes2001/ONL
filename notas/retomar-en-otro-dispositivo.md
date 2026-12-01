# Retomar el trabajo en otro dispositivo

Estado al 2026-11-29. Este archivo basta para contextualizarse sin la conversación original ni la
memoria local de Claude Code, que **no viaja con el repo**. Lo esencial de esa memoria está aquí.

## 1. Traer el trabajo

```bash
git clone https://github.com/Juanes2001/ONL.git   # o git fetch origin, si ya existe
cd ONL
git switch taller-02-y-apuntes                    # si ya se fusionó en main: git switch main
```

Orden de lectura: `CLAUDE.md` → este archivo →
`proyecto-final/simulaciones/anillo_nl_v1/ESTADO.md` → primera entrada de `notas/bitacora-sesiones.md`.

Para arrancar una sesión de Claude Code:

> Lee `notas/retomar-en-otro-dispositivo.md` y continúa con `paso12` del estudio `anillo_nl_v1`.

## 2. Dónde estamos

- **Tarea 2** (`talleres/taller-02-dispersion-polarizacion/`): hecha; solo falta el dibujo a mano del
  punto 2 (lo hace Juanes: guardar el escaneo como `figuras/punto2_a_mano.jpg` y recompilar).
- **Examen 1:** presentado el 2026-11-18. Material en `notas/examen-1/`.
- **Apuntes completos:** Saleh & Teich, 2.ª ed. (`notas/saleh/`) y Boyd, 3.ª ed. (`notas/boyd/`,
  índice en su `README.md`).
- **Proyecto final:** ver §3.

## 3. Proyecto final: fenómenos no lineales en anillos de Si₃N₄

### Cambio de enfoque (2026-11-25)
Por pedido del profesor Rodrigo Acuña, se pasó del supercontinuo en guía para sensado a
**fenómenos no lineales dentro de anillos de Si₃N₄** (400 nm de espesor, 1550 nm), "jugando con la
dispersión".

- **Fase 1:** SPM, XPM y FWM estimulada por debajo del umbral.
- **Fase 2 (si alcanza):** oscilación y peines en dispersión normal con cruce de modos (reproducir
  Xue 2015).
- La línea de supercontinuo quedó cerrada en el commit local `4b4b439` (sin push). Su PDF
  explicativo es `proyecto-final/explicacion-simulaciones/explicacion-simulaciones-semanas-1-2.pdf`;
  ya no es foco y sus correcciones pendientes no se harán salvo que Juanes lo pida.

### Documentos
- **Rector:** `proyecto-final/anillos-no-lineal/teoria-y-plan-anillos-no-lineales.pdf` (18 pp.,
  teoría paso a paso y plan). Revisado el 2026-11-29: corregidos el signo de D2, la figura 1 (drop
  hacia atrás), el realce, la XPM y el comentario del 1.54; se añadió un recuadro que compara las
  estimaciones con las simulaciones (diferencias de 3–8 %).
- **Versión corta:** `proyecto-final/anillos-no-lineal/plan-accion-anillos-no-lineales.md`. Sus
  estados de las órdenes O2–O4 están desactualizados.

### Estudio activo: `proyecto-final/simulaciones/anillo_nl_v1/`
Todo Python, sin Lumerical. `python3 main.py` desde esa carpeta lanza los pasos con el Python de
Windows. Estado detallado en su `ESTADO.md`.

- **`paso10_dispersion_anillo` ✔:** resonancias por β(ω_μ)L = 2π(m0+μ) a partir de las tablas FDE de
  guía recta de `seccion_v1/paso02`; 120 casos. Validación: FSR del anillo de la tesis 10.268 nm
  frente a 10.264 nm del FDTD 3D (+0.04 %, en 1553.66 nm); D2 frente a la fórmula, peor caso 0.86 %.
  Todo es dispersión normal (D2 < 0). Con R = 100 µm, TE0, SiO₂: D2/2π = −82.5 / −51.3 / −29.6 /
  −26.0 MHz para W = 0.8 / 1.0 / 1.5 / 2.2 µm; semiancho de FWM con Q_L = 1e5: ±6.5 a ±11.5 nm.
- **`paso11_spm_biestabilidad` ✔:** f² crítico 1.5396 = 8/(3√3). Umbrales P_th: anillo sensor de la
  tesis en agua, 16.3 W (inviable); en SiO₂ con Q_L 1.87e5 (supuesto): W1.0 R18.24 µm 45.2 mW,
  W1.5 R18.24 µm 53.7 mW, W1.5 R100 µm 297 mW, W1.5 R200 µm 593 mW.
- **Hallazgo central:** compromiso radio–umbral–dispersión. R pequeño: umbral bajo pero μ_3dB < 1;
  R grande: 4–6 resonancias en banda pero umbral alto. En dispersión normal, con la bomba en lo alto
  de su resonancia, no hay oscilación paramétrica, así que la fase 2 necesita cruce de modos.

### Plan (26 nov – 17 dic)
- Hito R1 (2 dic): ✔ cumplido el 26 nov.
- **Siguiente: `paso12`**, XPM + FWM con 3 modos acoplados (validar η_FWM = 4η²ρ²/(1+(2Δ/κ)²) y el
  factor 2 de la XPM) → Hito R2 (9 dic).
- Luego: LLE (O8); FDE curvo en Lumerical (O6, solo si está libre de la tesis); lecturas de FWM/XPM
  en anillos (O5; Absil 2000 y Turner 2008, por verificar).
- R3, exposición: **fecha por confirmar** (se supone 17 dic).

### Supuestos abiertos
β2 y γ de guía recta (curvatura sin calcular); n_g² en g (factor ≈ 1.54 frente a n_eff²);
n2 = 2.4e-19 m²/W con incertidumbre ×3.6 (Porcel 2017); Q_int y acoplos supuestos; sin efecto
termo-óptico.

### Sin commit desde `4b4b439`
`proyecto-final/anillos-no-lineal/`, `proyecto-final/simulaciones/anillo_nl_v1/`,
`notas/bitacora-sesiones.md` y las notas de contexto.

### Agentes (`.claude/agents/`)
`documentalista` (Sonnet: lee y redacta) y `archivista` (Haiku: mueve archivos, nunca borra). Opus
piensa, programa y lanza simulaciones (ver `CLAUDE.md`).

## 4. Lo que NO está en git

Hay que copiarlo a mano (repo público; material con derechos, de terceros o con datos del cluster):

- `bibliografia/*.pdf|djvu|epub`, entre ellos el Saleh escaneado.
- `notas/*.pdf`: programa, `class1`, `class2`, `nlo_presentation`, notas de Hagan, Kik & Van Stryland.
- PDF de terceros: `notas/examen-1/Classes9.pdf` y `talleres/Tarea*.pdf` (enunciados).
- Con datos del cluster (ignorados por git):
  - `.claude/rules/fdtd-cluster.md` (IP, cuenta y licencia).
  - `notas/Ficha_protocolos_simulacion_Lumerical_local_y_cluster.md`
  - `.claude/skills/cluster-wegener-ordenes/SKILL.md`
  - `scripts/entry_cluster`
  - `scripts/cluster/vigia.sh` y `scripts/cluster/progreso.sh`
  - `proyecto-final/cluster/_plantilla/run_lumerical_smoke.slurm`
- `tectonic` y `t.tar.gz`: el binario para compilar LaTeX.

No volver a subir nada de esto sin que Juanes lo decida (`notas/contexto-proyecto.md` §6.2).

## 5. Entorno

Compilar con Tectonic (`talleres/taller-02-dispersion-polarizacion/tectonic`, ruta desde la raíz;
el aviso de Fontconfig es inofensivo; los errores empiezan por `error:`) o con XeLaTeX
(dos pasadas; enlace en `notas/contexto-proyecto.md` §2):

```bash
cd talleres/taller-02-dispersion-polarizacion && xelatex Tarea_2_ONL.tex
```

Con babel en español, `\%` en modo matemático y `\max` dentro de un pie de figura rompen la
compilación (en modo matemático escribir `\%`, no `\,\%`).

Las rutas de esta máquina (WSL) cambian en otro dispositivo; hay que ajustarlas:

- Python con numpy, scipy, sympy, matplotlib y PyMuPDF (el Python de Windows es el único que ve
  `lumapi`): `/mnt/c/Users/*/AppData/Local/Programs/Python/Python311/python.exe`.
- Lumerical v202 en Windows (`C:\Program Files\Lumerical\v202`); protocolo y skills en `CLAUDE.md`.
- MATLAB: la orden de uso está en el encabezado de cada `.m`, con la ruta UNC de la máquina.

Figuras de la Tarea 2: `punto4_pulso_dispersion_py.py` y `figuras_puntos_2_7_8.py` escriben en
`figuras/`.

Saleh: el PDF no tiene capa de texto y página PDF = página del libro + 22. Consultar primero
`notas/saleh/` (índice, erratas y convenciones Saleh ↔ Boyd en su `README.md`; buscar con grep por
número de ecuación) y renderizar la página solo para confirmar un detalle. En los apuntes,
"cálculo propio" y "[sic]" marcan lo que no es del libro.

## 6. Reglas que no se rompen

- No hacer commit ni push sin orden de Juanes.
- La tesis tiene prioridad en Lumerical y en el cluster: si están ocupados, no se lanza nada.
- No matar procesos sin preguntar.
- Sensado de volumen, sin funcionalización (decisión vigente del repo; hoy el foco son los
  fenómenos no lineales en anillos).
- Al cerrar cada sesión, registrar lo hecho en `notas/bitacora-sesiones.md`.
