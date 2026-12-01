# Bitácora de sesiones de trabajo

Registro de cada sesión de trabajo en el repositorio: qué se hizo, qué decisiones se tomaron y
qué queda pendiente. La entrada más reciente va arriba.

## 2026-11-29 (domingo) — paso12: XPM y FWM estimulada con tres modos acoplados

### Hecho
- `anillo_nl_v1/pasos/paso12_xpm_fwm.py` (añadido a `main.py`). RK4 de bomba dinámica, señal e
  idler con todos los términos Kerr. VALIDACION OK:
  - coeficientes Kerr por FFT (error 7.6e-15);
  - η_FWM débil, 0.50 %;
  - solución lineal exacta, 6e-7;
  - XPM = 2× SPM, ±0.5 %;
  - tasa paramétrica, error ≤ 4e-4.
- Resultado nuevo: η_FWM = 4η²ρ²/[(1−ρ²)²+u²]. En dispersión normal η ≤ η² (−6 dB en acoplo crítico)
  y el Kerr estrecha la banda (×0.775 en ρ = 0.5).
- Óptimo de radio para la resonancia vecina con P_p = 30 mW: R ≈ 29 µm (W 1.5, −13.4 dB).
- Figura central `ancho_banda_fwm_vs_dispersion_y_radio`; detalle en `ESTADO.md` §3-bis.

### Pendiente
- Llevar la fórmula exacta, la cota y el óptimo de radio al PDF de teoría (§6).
- Lecturas O5 (Absil 2000, Turner 2008).
- Marcar O2–O4 como hechas en el plan corto.
- LLE (O8).
- Fecha de la exposición y commit (decide Juanes).

### Taller 3 (misma sesión)
- `talleres/taller-03-anisotropia-electrooptica-chi/`: `Tarea_3_ONL.pdf` (15 pp., redactó documentalista),
  `numeros.py`, `figuras_tarea3.py` y `figuras/`. Puntos: Saleh 6.3-3 (θ_o = 18.895°, θ_e = 18.786°,
  rayo e 18.658°), KDP con E en x (la condición correcta es tan 2θ; el enunciado imprime tan θ) y
  Boyd cap. 1, problemas 2, 4, 6 y 9.
- Pendiente: Juanes revisa el PDF; las páginas citadas de Boyd/Saleh salen de los apuntes, no del libro.

## 2026-11-27 (viernes) — Cierre de las órdenes 1–3: ajustes de validación y documentación

### Hecho
- **Validación del FSR refinada (paso10):** el FSR se interpola en 1553.66 nm (FSR local por diferencias entre resonancias vecinas), la misma λ del FDTD 3D de la tesis. Queda 10.268 nm frente a 10.264 nm, es decir **+0.04 %**. La cifra de +0.58 % que se había informado salía de comparar en la resonancia más cercana (1557.26 nm), y el FSR crece con λ². Se volvieron a correr paso10 y paso11 (`python3 main.py`), y los dos pasan la validación.
- **`anillo_nl_v1/ESTADO.md`:** se llenaron las casillas de realce de potencia (P_circ/P_in = 394, 143, 72 y 36) y se quitó la nota de casillas vacías. Todas sus cifras se comprobaron contra los `salida.json`.
- **Bitácora:** se revisó la de 2026-11-26 (ya tiene la cifra de +0.04 %) y se marcaron como obsoletos los pendientes de la línea de supercontinuo en la entrada de 2026-11-25.

### Pendiente
- **paso12** (núcleo del proyecto, hito R2 del 9 dic): XPM y FWM estimulada con 3 modos acoplados. Hay que validar η_FWM = 4η²ρ²/(1+(2Δ/κ)²), el factor 2 de la XPM y el ancho de banda frente a dispersión y radio. Se espera la confirmación de Juanes antes de arrancar.
- **O5:** lecturas de FWM y XPM en anillos (Absil 2000, Turner 2008; referencias por verificar), a cargo de documentalista. Si no son de acceso abierto, Juanes las descarga a `por-leer/`.
- **O6:** FDE curvo cuando el Lumerical esté libre de la tesis. **O8:** LLE (fase 2).
- **Confirmar la fecha de la exposición final** (el plan supone el 17 dic).
- **Correcciones de la línea anterior** (PDF explicativo y `seccion_v1/ESTADO.md`, vía documentalista): ancho de Dudley +27 %, error de escala de B 1–4 %, salida drop de la Fig. 3, entrada de B sin modelar y W = 0.85 µm del anillo de la tesis en la §1.
- **Commit:** nada posterior a `4b4b439` tiene commit (`proyecto-final/anillos-no-lineal/`, `proyecto-final/simulaciones/anillo_nl_v1/`, esta bitácora). Se hace cuando Juanes lo pida, y sin push.

## 2026-11-26 (jueves) — Órdenes 1–3 del plan de anillos: estudio anillo_nl_v1, paso10 y paso11

### Hecho
- **Estudio `proyecto-final/simulaciones/anillo_nl_v1/`** (nuevo): copia la infraestructura de `seccion_v1` (`comun/`, `main.py`); todo Python, sin Lumerical; usa las tablas FDE de la guía recta de `seccion_v1/paso02`. Estado completo en su `ESTADO.md`.
- **Arreglo de infraestructura:** `comun/almacen.py` lee/escribe JSON con `encoding="utf-8"` (el Python de Windows usaba cp1252 y reventaba con caracteres como ≈). `seccion_v1` conserva la versión antigua.
- **paso10_dispersion_anillo** (✔, ~10 s): resonancias por β(ω_μ)L = 2π(m₀+μ), D_k por ajuste en ±15 THz, 120 casos. Validación OK: FSR W 0.8 en agua, R 18.2372 µm = 10.268 nm en 1553.66 nm frente a 10.264 nm del FDTD 3D de la tesis (+0.04 %; la versión que comparaba en 1557.26 nm daba +0.58 % por el escalado del FSR con λ²); D₂ por resonancias frente a −(c/n_g)D₁²β₂: peor 0.86 %. 8 casos no confiables (TM0 en agua, W 1.8 y 2.2 µm, por cruces de modos). R = 100 µm, TE0: D₂/2π = −82.5 / −51.3 / −29.6 / −26.0 MHz en SiO₂ y −79.3 / −42.9 / −23.2 / −21.8 en agua (W 0.8 / 1.0 / 1.5 / 2.2 µm); semi-ancho de FWM con Q_L = 10⁵: ±6.5–11.5 nm (SiO₂) y ±6.5–12.4 nm (agua). Guías anchas y agua dan la dispersión menos normal; por encima de W ≈ 1.8 µm se satura. TM0 es 3–4 veces más normal.
- **paso11_spm_biestabilidad** (✔, ~33 s): cúbica estacionaria, estabilidad de un modo y RK4 con barrido lento ida y vuelta. Validación OK: f² crítico 1.5396 = 8/(3√3); saltos frente a pliegues con errores de −0.056 a +0.064 en ζ (tolerancia 0.08; retraso sistemático del barrido). Umbrales (P_th / biestabilidad mínima 1.54 P_th): sensor de la tesis en agua 16.3 W / 25.0 W (FWHM 162 pm, realce 19); SiO₂ crítico Q_L = 1.87e5: W 1.0 R 18.24 µm 45.2 / 69.5 mW; W 1.5 R 100 µm 297 / 457 mW; W 1.5 R 200 µm 593 / 912 mW.
- **Hito R1 (2 dic) cumplido por adelantado:** mapa D₂(W, cladding) ✔ y biestabilidad validada ✔.

### Pendiente
- **paso12:** XPM y FWM con 3 modos acoplados; validar η_FWM = 4η²ρ²/(1+(2Δ/κ)²).
- Lecturas de FWM/XPM en anillos (O5).
- FDE curvo (O6) cuando el Lumerical esté libre.
- Supuestos abiertos: guía recta, n_g² en g, n₂ de Porcel (umbrales 3.6× mayores), Q_int y acoplo crítico supuestos, sin termo-óptico, estabilidad solo del mismo modo (LLE pendiente).

## 2026-11-25 (miércoles) — Agentes de apoyo: documentalista y archivista

- Se crearon `.claude/agents/documentalista.md` (Sonnet: lectura y redacción de documentos) y `.claude/agents/archivista.md` (Haiku: mover archivos, nunca borra).
- El reparto quedó en `CLAUDE.md` (sección "Reparto de trabajo entre modelos").
- Se corrigió el pie de la figura del canal diferencial del PDF explicativo de las semanas 1 y 2: el panel derecho es ilustrativo (error de escala exagerado de ±5 %); el valor calculado en el punto de operación es 0.5 %.
- **GDS conceptuales de A y B:** `proyecto-final/gds-arquitecturas/` (`generar_gds.py`, `figuras_gds.py`; capas genéricas, sin PDK). Hallazgos: en B la entrada (punta + divisor + brazos, 0.62 mm de óxido) acumula hasta ~8 rad de fase no lineal antes del analito, y eso no está en paso07/08; en A, paso09 usó el anillo con W = 0.8 µm y R = 18.35 µm, y el FDTD de la tesis es 850 nm y 18.2372 µm; la Fig. 3 del PDF dibuja mal la salida drop (sale hacia atrás).
- Por corregir en PDF y ESTADO.md: ancho de Dudley +27 % (no 10 %); error de escala de B 1–4 % (no 0.5 %).

- **Cambio de enfoque (pedido del profesor):** el proyecto pasa de supercontinuo en guía para sensado a **fenómenos no lineales dentro de anillos de Si₃N₄** (SPM, XPM, FWM estimulada por debajo del umbral; fase 2: oscilación/peines en dispersión normal con acoplo de modos). La línea anterior quedó cerrada en el commit `4b4b439`.
- Documentos nuevos en `proyecto-final/anillos-no-lineal/`: `teoria-y-plan-anillos-no-lineales.tex/.pdf` (18 pp., teoría con derivaciones, cifras de `codigo/estimaciones.py`, plan 26 nov – 17 dic), `plan-accion-anillos-no-lineales.md` (versión corta) y `codigo/figuras_teoria.py` (figuras ilustrativas en `figuras/`). Fecha de la exposición por confirmar.

- Se revisó el estado del arte de no linealidades en anillos y se propusieron tres opciones. Juanes eligió la **opción 3, empezando por la 1**: primero SPM, XPM y FWM por debajo del umbral, y después la fase 2.

### Pendiente
- ~~Semana 2: variante de dos tramos (generar en óxido + tramo corto con analito).~~ Obsoleto por el cambio de enfoque.
- ~~Semana 3 (ver pendientes de la entrada 2026-11-23).~~ Obsoleto por el cambio de enfoque.
- Los pendientes vigentes están en la entrada de 2026-11-27.

## 2026-11-23 (lunes) — Semana 2: mapa de diseño de B, robustez a la energía y arquitectura A

- **PDF explicativo de las semanas 1 y 2:** `proyecto-final/explicacion-simulaciones/explicacion-simulaciones-semanas-1-2.pdf` (15 pp.), con teoría, fórmulas, códigos y resultados con figuras. Se compila con Tectonic; los esquemas ilustrativos se generan con `codigo/esquemas.py` (Python de Windows). Incluye la corrección de la cifra de 4000× dada antes en el chat.
- **paso08_mapa_diseno_B** (nuevo, 396 corridas, 72 min):
  - **Canal solo: no robusto.** ±5 % de energía imita Δn ≈ 0.03 RIU, porque subir n y bajar la energía angostan el SC de forma casi igual.
  - **Con un canal de referencia de agua pura** (medida diferencial) queda un error de escala de 0.5–5 %, sin offset.
  - Punto de operación: TE₀ W = 1.5 µm, 1 nJ, z ≈ 4–6 mm, ancho −20 dB diferencial: S ≈ −485 nm/RIU, error de escala 0.5 %.
  - Se corrigió la figura (el eje log ocultaba las energías bajas) y la cifra de 7.6e-6 de la corrida rápida, que era una cancelación accidental.
- **paso09_arquitectura_A** (nuevo, adelanto de la semana 3): SC en óxido → anillo sensor.
  - Los κ de la tesis son de campo. Validación: FSR −0.5 %, Q_L −23 %.
  - S(λ) = 148–245 nm/RIU a lo ancho del SC, unas 60 resonancias; rompe la ambigüedad de FSR.
  - La lectura ratiométrica es inmune a la energía.
- Detalle en `seccion_v1/ESTADO.md` §1-quater y §1-quinquies.

### Pendiente
- Semana 2: variante de dos tramos (generar en óxido + tramo corto con analito).
- Semana 3: robustez a fabricación (FDE de W ± 10 nm, H ± 2 %), n₂ de Porcel (γ/3.6), temperatura (dn/dT del agua como falso analito; probar si S(λ) de A y la respuesta de B separan T de n); comparar A y B con un LOD común; |g₁₂| en el cluster.

## 2026-11-19 (jueves, tarde-noche) — Plan de acción y semana 1 de simulaciones (SC vs analito)

- **Plan de acción de 4 semanas** en `proyecto-final/plan-accion-sc-sensado.md`: arquitectura A (SC en guía con óxido → anillo add-drop en agua) y B (el analito como cladding de la guía del SC).
- **Protocolos:** se leyó `notas/Ficha_protocolos_simulacion_Lumerical_local_y_cluster.md`.
  - Skill nueva: `cluster-wegener-ordenes`.
  - Se ampliaron `lumerical-arranque-simulaciones` (cuelgue de apertura de MODE, colas, local o cluster) y `vigilancia-procesos-largos`.
  - Se trajeron de la tesis `scripts/entry_cluster` y `scripts/cluster/{vigia.sh, progreso.sh}`; el vigía viene con `MAX_REINICIOS=0` por defecto, porque la autorización no se hereda.
  - Plantillas en `proyecto-final/cluster/_plantilla/` (`run_python.slurm` para la GNLSE y el humo de FDTD).
- **Incidencia:** el primer `paso00` tuvo el cuelgue de apertura conocido (MODE con la CPU congelada en 3 s, 29 MB, 3 h). Se mató con orden de Juanes y se relanzó tras liberar RAM (cerrar Opera y Edge), y abrió normal.
- **GNLSE v2** (`seccion_v1/comun/gnlse_v2.py`): β(ω) completo, α(ω), choque y Raman.
  - Validada contra Rebolledo-Salgado 2022 (régimen normal, 328 pJ: 1090–2105 nm frente a 1010–2020 nm) y Dudley 2006 (fisión, solitón Raman y onda dispersiva; bordes ±10 %).
  - Script: `pruebas_gnlse_v2.py`.
- **paso00** OK (±0.001 %).
- **paso02** (70 min): ninguna configuración anómala en 1550 nm. TE₀ W ≥ 1.5 µm con agua da β₂ ≈ +440–480 ps²/km, plano en 1.05–2.15 µm. El agua da un D 20 % menos normal que el óxido. TM₀ queda descartado.
- **paso02b** (nuevo, 55 min): β(ω) para n = 1.33–1.37 en TE W = 1.0/1.5/2.2 µm. ∂β₂/∂n = +148/+354/+128 ps²/km/RIU.
- **paso07** (nuevo, arquitectura B): al subir n el SC se angosta y pierde potencia.
  - Mejor caso (TE W = 1.5 µm, 1 nJ, 5 mm): borde azul ≈ +380 nm/RIU (+331 sin absorción del agua) y ancho ≈ −520 nm/RIU.
  - Detalle en `seccion_v1/ESTADO.md` §1-bis y §1-ter.

### Pendiente
- Semana 2–3: mapa de diseño de B (L, energía), variante de dos tramos (óxido + analito), arquitectura A (transferencia del add-drop sobre el SC), robustez (energía ±5 %, fabricación, n₂ de Porcel, temperatura) y coherencia |g₁₂| (cluster).
- Commit, solo cuando Juanes lo pida.

## 2026-11-19 (jueves) — Proyecto final: guía impresa del estado del arte de SiN no lineal

- Se creó `proyecto-final/guia-estado-del-arte/estado-del-arte-SiN-no-lineal.tex` → `.pdf` (10 pp.).
  Sintetiza los tres informes de `proyecto-final/reports/`: propiedades no lineales SiN/Si,
  supercontinuo en anillos y simulación add-drop. Contenido:
  - resumen en cinco frases;
  - para cada tema, qué se sabe y una tabla de artículos representativos que dice qué sacar de cada uno;
  - herramientas: qué hace Lumerical y qué va en Python;
  - fórmulas para los primeros cálculos;
  - plan de arranque con los pasos de `seccion_v1`;
  - orden de lectura (los 15 primeros) y lo que falta verificar.
- `guia-estado-del-arte/codigo/primeros_numeros.py` usa la RK4IP de `seccion_v1/comun/no_lineal.py`
  y produce las figuras en `guia-estado-del-arte/figuras/`. Con los supuestos de la literatura
  (n₂ = 2.4e-19 m²/W, A_eff = 1 µm²):
  - γ = 0.973 W⁻¹m⁻¹;
  - escalas L_D, L_NL, N y z_WB para β₂ = +200, +500 y +800 ps²/km;
  - P_th del anillo en Q_L = 1e4: 117 W (all-pass crítico) y 176 W (add-drop simétrico). El informe
    previo daba 130 W porque usaba n = 1.8 en lugar de n_g = 2.1;
  - GNLSE en dispersión normal (β₂ = +500 ps²/km, 2 cm): ancho a −30 dB de 182, 269 y 415 nm con
    30, 100 y 300 pJ, saturado por el rompimiento de onda a ~2 mm.
- **Lectura web de los 44 artículos de la guía** (4 agentes en paralelo, uno por tema): **35 leídos** (19 completos en el editor, PMC o un repositorio institucional, 16 vía arXiv) y **9 no accesibles**. Optica bloquea con CAPTCHA incluso sus artículos de acceso abierto.
  - Una ficha `.md` por artículo, con plantilla fija y metadatos YAML, en `proyecto-final/lecturas/2026-11-19/<NN-tema>/`. Cada tema tiene su `_resumen-grupo.md`. El índice de la fecha está en `INDICE.md` y el general en `proyecto-final/lecturas/README.md`, que explica también cómo dar contexto a agentes futuros.
  - La guía PDF (ahora 11 pp.) **solo lista los 9 por descargar** (sección 8) y quedó corregida con lo leído:
    - Mbonde 2023 es anómalo gracias al TeO₂ (la guía de 400 nm sin recubrir es normal, su Fig. 1d).
    - Rebolledo-Salgado 2022 usa una guía de 2700 × 690 nm, con β₂ = 44 ps²/km y una octava con ~50 fs y 328 pJ.
    - El umbral de la guía (inicio de la MI) está verificado; el OPO estable pide ×1.54 (≈180 W en all-pass con Q = 1e4).
    - γ vectorial: Ec. 39 de Afshar–Monro.
    - z_WB: Brès ec. 13, válida para pulsos gaussianos.
    - Hult usa paso fijo; Lægsgaard recomienda la M-GNLSE.
    - Lihachev da 4 % de eficiencia de punta a punta y ~40 % en el chip.
    - El β₂ de 400 nm es 2.5–5× el de los pulsos oscuros publicados.
    - Ikeda midió SiN PECVD.
    - Constantes del Si: corregidas según Lin 2007.
    - El agua vuelve la dispersión menos normal (Diakonov, Moille).
    - Para el anillo con finesse ≈ 12 hay que implementar el mapa de Ikeda.
- **Flujo de papers:** se creó `bibliografia/papers/` con `por-leer/` (la cola, siempre vacía al terminar) y `leidos/AAAA-MM-DD/`. El `.gitignore` pasó de `bibliografia/*.pdf` a `bibliografia/**/*.pdf`, porque antes no cubría las subcarpetas.
- Juanes descargó los 9 papers no accesibles y 3 agentes completaron sus fichas: **44/44 leídos**. Los PDF están en `bibliografia/papers/leidos/2026-11-19/`. Hallazgos:
  - **Luke 2015:** el Sellmeier coincide exactamente con `n_sin_sellmeier` del repo (n(1.55 µm) = 1.996280). No hay que cambiar nada.
  - **Tian 2026:** pares (n₀, n₂) confirmados; regla de Miller n₂ ∝ (n₀²−1)⁴/n₀².
  - **Ikeda 2008:** el n₂ se midió en el all-pass (Q = 35 600), en SiN PECVD de 500 nm.
  - **Porcel 2017** infiere para el LPCVD un n₂ 3.6 veces menor (≈ 6.7e-20 m²/W), en discrepancia con Gao y Tian. Se agrega una prueba de sensibilidad con γ/3.6.
  - **Heidt 2010** no trae las fórmulas de z_WB ni del ancho máximo (se citan a Finot 2008 o Brès 2023).
  - **Wang 2026** es anómalo (β₂ = −53.5 ps²/km), con 0.73 nJ en la guía; |g₁₂| = 0.81 solo a 350 pJ.
  - **Halir 2012:** 1100 × 720 nm, 4.3 cm, bomba a 1335 nm, 0.8 dB/cm.
  - **Dudley 2006:** GNLSE ec. 2 y g₁₂ ec. 6; su Fig. 3 coincide con SCGBookCode.
- La guía PDF quedó actualizada (sección 8: "Lecturas: todas completas").
- Siguen sin correr los pasos FDE.

### Pendiente
- Correr `paso00` y `paso02` cuando el Lumerical local esté libre de la tesis.
- Commit, solo cuando Juanes lo pida.

## 2026-11-18 (miércoles) — Resumen, Parte II: temas de la clase 9

### Hecho
- Se leyó la clase 9 del profesor (`notas/examen-1/Classes9.pdf`, escaneada, pp. 10–23 = pp. 37–50 del
  cuaderno). Cubre:
  - ondas acopladas de SFG y ajuste de fase (tipos I/II, sintonía por ángulo);
  - cuasi-ajuste de fase y Manley–Rowe;
  - SFG y SHG con agotamiento (sech/tanh, curvas con $\Delta s$);
  - DFG, amplificación paramétrica y OPO (umbral DRO/SRO);
  - armónicos con haces gaussianos ($J_q$);
  - $\chi^{(3)}$ isótropo (casos THG y Kerr), $n_2$ y $\bar n_2$;
  - autoenfoque y autoatrapamiento ($P_{\rm cr}$, $z_{\rm sf}$, solitón espacial);
  - conjugación de fase por mezcla degenerada de cuatro ondas.
- `notas/examen-1/resumen-examen-1-parte2.tex` → `.pdf` (13 pp., PDF aparte para imprimir). Desarrolla
  esos temas con las ecuaciones del Boyd (caps. 2, 4 y 7) y sigue la numeración del resumen de la
  Parte I.
- A pedido de Juanes se añadió la §18: la derivación paso a paso de la ecuación de la envolvente
  $A(z,\tau)$ (Boyd §7.5), desde la ecuación de onda en frecuencia, el desarrollo de $k(\omega)$ y el
  paso al dominio del tiempo, hasta el tiempo retardado y la NLSE. Incluye los casos límite: pulso
  gaussiano con solo GVD (y su conexión con la forma de Saleh de la Tarea 2), solo SPM y solitón
  temporal.
- Juanes aclaró que lo que quería era la ecuación **lineal** de la envolvente temporal y su
  solución gaussiana, no la NLSE. Se añadió la §19 (Saleh §22.3), con lo que el PDF quedó en 16 pp.:
  - deducción de $\partial_z\mathcal A=j(D_\nu/4\pi)\partial_t^2\mathcal A$: Helmholtz en frecuencia,
    SVEA, Taylor de $\beta$, la regla $j2\pi f\leftrightarrow\partial_t$ y el marco móvil;
  - solución por Fourier del pulso gaussiano, con las integrales gaussianas y la comprobación directa;
  - módulo y fase: $\tau(z)$, $a(z)=z/z_0$, $z_0=\pi\tau_0^2/D_\nu$, intensidad y frecuencia
    instantánea;
  - interpretación, pulso con chirp inicial, analogía con el haz gaussiano, ejemplo numérico y la
    equivalencia con Boyd.
- `Classes9.pdf` no se sube al repo: es material del profesor.

### Pendiente
- Hacer commit y push del resumen Parte II. Aún no se hizo; ver el resumen de la conversación.

## 2026-11-15 (domingo) — Solucionario completo del taller de repaso del Examen 1

### Hecho
- `notas/examen-1/solucionario-taller-examen-1.tex` → `.pdf`: 104 pp., las soluciones completas de
  los 39 problemas.
  - Cada solución trae la derivación paso a paso con citas al libro, los resultados en recuadro y
    una "idea clave" para el examen.
  - Lo escribieron 5 agentes en paralelo: tema 1, tema 2, tema 3, tema 4 (28–33) y tema 4 (34–39).
  - Cada tema es un fragmento en `notas/examen-1/solucionario/temaN.tex`, con el preámbulo común en
    `preambulo.tex` y su prueba de compilación en `prueba_temaN.tex`.
  - El código está en `solucionario/codigo/` (29 scripts en Python) y las figuras, en PNG y PDF, en
    `solucionario/figuras/`.
  - La simulación del oscilador (p32) tarda unos 4 min; su salida queda en `t4a_p32_salida.txt`.
- Correcciones al taller (`taller-repaso-examen-1.tex`), encontradas al resolverlo:
  - **Respuesta 9:** hay una segunda solución, con la cintura entre los planos ($W_0=66.5$ µm a 3.34 cm del primero).
  - **Respuesta 17(d):** con $a=-3$ y la convención $e^{j\omega t}$ el pulso tiene up-chirp y se
    comprime en dispersión **anómala**. Los valores $0.3z_0$ y $0.316\tau_0$ no cambian.
  - **Respuesta 23(a):** faltaban los espesores de $\lambda/4$ de 52.8 y 123 µm.
  - **Respuesta 35(b):** todos los $\phi=30^\circ+60^\circ q$ dan el mismo $|d_{\rm eff}|$.
  - **Respuesta 39(d):** se aclara que usa $n=1.459$ (con $n=2$ daría $5.2\times10^{-12}$ C/m²).
  - **Enunciado 22(b):** la fórmula del Saleh 6.2-8 corresponde al coeficiente del campo $H$; para
    $E$ el signo es el opuesto, y $\mathcal R$ no cambia.
- Erratas nuevas de los libros:
  - Saleh (5.5-13), Kramers–Kronig, p. 175: está escrita con el signo de la convención $\chi''>0$;
    con el $\chi''<0$ del propio libro da $-\chi'$.
  - Saleh: el cero de dispersión de la sílice, con sus coeficientes, es 1.273 µm, no 1.276.
  - Saleh (6.2-13): queda confirmado que da $-\pi-\varphi$.
- Corregido `notas/boyd/cap01`: $n_2^{\rm circ}/n_2^{\rm lin}=A/(A+B/2)$ (decía $A/(A+B)$).

### Pendiente
- Resolver el taller usando el solucionario solo como apoyo; el examen es el miércoles 2026-11-18.

## 2026-11-14 (sábado) → 2026-11-15 (domingo) — Preparación del Examen 1 (temas 1–4) y lectura completa del Boyd

El resumen detallado para retomar está en `notas/resumen-sesion-2026-11-15-examen-1.md`.

### Hecho
- **Programa del curso leído.** El Examen 1 es el miércoles 2026-11-18 y cubre los temas 1–4
  (Saleh 5.1, 5.2, 5.4, 2.2; 3.1, 5.5, 5.6; cap. 6; Boyd cap. 1). Se repasaron los apuntes del
  Saleh de esos temas: caps. 2, 3, 5 y 6.
- **Boyd, 3.ª ed., leído completo.**
  - 632 pp. de escaneo; PDF = libro + 18.
  - Lo leyeron 9 agentes en paralelo, uno por tramo.
  - Apuntes en `notas/boyd/`: 13 capítulos más `apendices.md` (front matter, tabla de contenido,
    unidades SI y gaussianas, conversión $\chi^{(n)}$, constantes), unas 10 000 líneas.
  - Llevan las ecuaciones numeradas, todos los problemas transcritos (104) y las erratas marcadas.
  - El índice está en `notas/boyd/README.md`, con el mapa de páginas reales y las erratas clave.
- **Resumen para el examen:** `notas/examen-1/resumen-examen-1.tex` → `.pdf`.
  - 4 pp., dos columnas.
  - Abre con las constantes y la tabla de convenciones Saleh ↔ Boyd.
  - Sigue con las fórmulas y la teoría de cada tema, citando ecuación y página.
- **Taller de repaso:** `notas/examen-1/taller-repaso-examen-1.tex` → `.pdf`.
  - 10 pp., 39 problemas (7, 10, 10 y 12 por tema), con fuente y objetivo.
  - Incluye problemas numéricos y de programación al estilo de las tareas 1 y 2: oscilador
    anarmónico con FFT, Kramers–Kronig numérico, Sellmeier, compresión de pulsos con chirp,
    rombo de Fresnel, nemático torcido.
  - Al final van las respuestas numéricas.
  - No repite los problemas ya resueltos en las tareas 1 y 2.
- **Erratas clave:**
  - Boyd (1.2.14b): sobra un factor 2 en $n_2$; lo correcto es la (4.1.19).
  - Boyd, Tabla 1.5.3: KDP es de la clase $\bar42m$, y en LiNbO₃ el coeficiente es $d_{33}$, no $d_{32}$.
  - Saleh (6.2-13): da $\varphi_y=0$ en $\theta_c$, mientras que la Fig. 6.2-5 muestra $\pi$ (verificado en la página).
- Se actualizaron `bibliografia/README.md` (Boyd leído completo) y la memoria local de Claude Code.

### Pendiente
- Resolver el taller de repaso antes del examen y verificar las respuestas, que Claude calculó con
  scripts no guardados.
- Decidir si se hace commit de `notas/boyd/`, `notas/examen-1/` y los resúmenes de sesión. Nada se
  ha subido a git todavía.
- Después del examen: caps. 2, 4 y 7 del Boyd para los temas 5–6.
- Siguen los pendientes del proyecto final (entrada siguiente).

## 2026-11-12 (jueves) → 2026-11-14 (sábado) — Proyecto final: estado del arte, propiedades no lineales de SiN y Si, referencias

Resumen detallado para retomar: `notas/resumen-sesion-2026-11-14-proyecto-final.md`.

### Hecho
- Recontextualización del proyecto final (supercontinuo en anillos de SiN, add-drop sensor de
  volumen). Lista de lectura por bloques: `proyecto-final/lectura-estado-del-arte.md`.
- Supercontinuo en el Agrawal local (4.ª ed., PDF = libro + 4): §12.3 pp. 469–477 y §12.4
  pp. 477–495; requisitos §2.3, §3.3, §4.1–4.2, §5.2, §5.5, §11.1.
- Repaso de Lumerical para no lineal: sin LLE en ninguna versión; v202 tiene χ⁽³⁾ en FDTD/varFDTD
  y FDE; v261 añade `NLSE_WGD` y `NL_RING` (Kerr solo con R1.3+, sin comprobar en el cluster).
- Búsqueda profunda nov-2021 → nov-2026 (4 frentes): `proyecto-final/reports/Propiedades no
  lineales SiN y Si.md` + notas en `research_notes/`. n₂(Si₃N₄) = 2.2–2.4×10⁻¹⁹ m²/W (Gao 2022,
  Tian 2026), sin TPA; Si: n₂ = 5.2×10⁻¹⁸ m²/W, β_TPA = 0.76 cm/GW (Sinclair 2019); única octava en
  SiN de 400 nm con TeO₂ (Mbonde 2023); ningún supercontinuo en SiN con agua.
- 10 DOI pendientes cotejados en Crossref (todos bien). Corregida la autoría de *Opt. Express* 21,
  32192 (2013): T. Wang et al., no "Gai".
- Lista única de descargas: `proyecto-final/referencias-a-descargar.md` (67 refs, 22 ★, enlaces y
  acceso) y su PDF `proyecto-final/referencias-a-descargar.pdf`.

### Pendiente
- Descargar las 22 referencias ★ (ninguna bajada aún) y registrarlas en `bibliografia/README.md`.
- Escribir el protocolo de cálculo de supercontinuo en SiN (FDE → β(ω), γ escalar/vectorial → GNLSE)
  y su versión para Si (TPA, portadores).
- Correr `seccion_v1` cuando el Lumerical local esté libre de la tesis.
- Cotejar los valores [NV] del informe; extraer tablas de Lafforgue 2022 y Brès 2023.
- Confirmar el service pack de la v261 del cluster.
- Commit de todo lo de esta sesión cuando Juanes lo pida.

## 2026-11-06 (viernes) — Tarea 2: dudas de los puntos 2 y 3; commit de la revisión

### Hecho
- Se aclaró por qué el punto 2 parte del punto 1 (la ec. 5.5-27 es su resultado), por qué τ_d = z/v
  (Saleh, pp. 184–185 y 962–963, cotejadas en el escaneo) y por qué en la Tabla 2 los anchos se
  combinan en cuadratura: 100 ps y σ_τ = 0.723 ps dan 100.0026 ps, no 100.72 ps.
- Commit y push de la revisión del 2026-11-05 en `taller-02-y-apuntes`, por orden de Juanes.

### Pendiente
- **Redacción del punto 3 (propuesta, sin aplicar):** en "Solución exacta" y "Resultado", cambiar
  "ensanchamiento añadido" por "término de dispersión σ_τ" y añadir que el aumento real es 0.0026 ps.
- **Dibujo a mano del punto 2:** sigue pendiente; el PDF del commit todavía no lo incluye.
- Decidir si se fusiona la rama en `main` y si se suben los PDF sin seguimiento de `notas/` y `talleres/`.

## 2026-11-05 (jueves, noche) — Tarea 2: revisión final contra el enunciado y el libro

### Hecho
- Equipo Ubuntu original, rama `taller-02-y-apuntes`. Juanes copió el enunciado a `talleres/`.
- **`punto4_pulso_dispersion.m` ejecutado por primera vez** (MATLAB R2024b, sin error de licencia):
  los 20 valores de la Tabla 3 coinciden con el documento y con la solución analítica. Las figuras
  de los puntos 3 y 4 ya salen de MATLAB. Se quitó del documento la nota de la licencia.
- Recálculo independiente de los 8 puntos (Sellmeier con derivadas analíticas, FFT con otra malla,
  Jones, Brewster, walk-off, cadena de polarizadores, sympy): ningún resultado cambió.
- Cotejo de unas 85 citas contra el escaneo, incluidas Fig. 6.3-12(a) y §6.5: ningún número de
  ecuación, figura o página mal. Se corrigió un error (resonancias del vidrio, no solo UV) y 9 matices.
- Enunciados de los puntos 2, 3 y 4 transcritos literalmente; "distancia" pasó a "longitud de
  dispersión". Figuras de los puntos 2, 7 y 8 corregidas (etiquetas, ejes, leyenda, ρ).
- El apéndice usa `fancyvrb` en vez de `listings`, porque TinyTeX no trae `listings` y descargar
  Tectonic quedó bloqueado. Ahora compila con `xelatex` (20 pp., sin desbordes ni referencias rotas).

### Pendiente
- **Dibujo a mano del punto 2:** solo lo puede hacer Juanes. Guardar el escaneo como
  `talleres/taller-02-dispersion-polarizacion/figuras/punto2_a_mano.jpg` y recompilar: aparece solo.
- Decidir si se fusiona la rama en `main`.
- Errores hallados en `notas/saleh/` y en `seccion_v1` (`paso05`, `main.py`) sin corregir.

## 2026-11-05 (jueves) — Tarea 2: PDF compilado y revisado; lectura completa del Saleh

### Hecho
- **Cierre:** `notas/retomar-en-otro-dispositivo.md` resume el estado para otro dispositivo. Todo se
  subió a la rama `taller-02-y-apuntes`; PDF de terceros y enunciado de la Tarea 2 quedaron fuera.
- **Tarea 2 compilada**: Juanes descargó Tectonic a la carpeta del taller; `Tarea_2_ONL.tex`
  tenía dos errores de compilación (un `\cdot` dentro de `\texttt` y un `\%` en modo
  matemático, el fallo conocido de babel). Corregidos → `Tarea_2_ONL.pdf` (20 pp.).
  `tectonic` y `t.tar.gz` se añadieron a `.gitignore` (51 MB de binarios).
- **Revisión de la Tarea 2 (corrección de este registro).** Una versión anterior de esta entrada
  decía que se habían recalculado todos los números y que el `.m` era consistente con la réplica
  Python. No era cierto: esa primera pasada fue solo de lectura del texto y del PDF, más el cotejo
  de los enunciados 6.1-8, 6.2-5, 6.3-2 y 6.6-2 (pp. 241–242), de parte del 5.5-1 (p. 173) y de
  (5.5-23)/(5.5-24) (p. 178). La verificación real se hizo después, a pedido de Juanes; ver el
  apartado "Verificación punto por punto" de esta misma entrada. Ajustes hechos en esa primera
  pasada: pie de la Fig. 1 con la cita de la p. 187, nota del "problema 5.6-3" redactada con
  cautela, ecuación de los z₀ partida en dos líneas, cita de (22.3-10) y (22.3-12).
- **Verificación punto por punto de la Tarea 2** (scripts en el scratchpad de la sesión, sin
  importar nada del taller): Sellmeier con derivadas analíticas, FFT propia con otra malla y otro
  estimador de ancho, Jones y cadena de polarizadores por producto directo, sympy para las
  derivaciones de los puntos 1, 2, 4 y 7, y citas cotejadas contra el libro. Resultados numéricos
  y derivaciones principales correctos. Se encontraron 5 errores: inflexiones mal identificadas en
  el punto 2 (dos frases), unidad de D_ν, arcos de la Fig. 5 y la afirmación de que el `.m` daba lo
  mismo que la réplica.
- **Segunda ronda, con lectura independiente de cada frase cualitativa** (un revisor sin mis
  conclusiones, hallazgos comprobados antes de aplicarlos). Halló errores de interpretación que el
  recálculo no detecta, porque ningún resultado cambia: en el punto 5 la lámina (c) completa el
  retardo, no lo deshace; el punto 8 no es "exactamente" el mecanismo nemático, es un análogo
  disipativo; la calcita en prismas no se justifica por walk-off; el 1/n₀ del punto 1 tenía mal el
  argumento; la Fig. 6.6-2 es una lámina, no una pila; v "mínima" era solo mínimo local y faltaban
  los polos de v. Además unas 15 precisiones menores. **Todo corregido** en `Tarea_2_ONL.tex`,
  `Tarea_2_ONL.pdf` (20 pp., compila sin referencias rotas ni desbordes), `figuras_puntos_2_7_8.py`,
  figura del punto 2 y encabezados de consola de `.m` y `.py`.
- El `.m` sigue sin ejecutarse (error 5201, 2026-11-05); el documento ya lo declara en el punto 4.

- **Lectura completa del Saleh** (pedido de Juanes). El PDF (1201 pp., escaneado, sin texto ni
  OCR disponible) se renderizó entero a PNG (100 dpi, escala de grises, scratchpad de la sesión)
  y se repartió por capítulos entre agentes lectores, uno por capítulo, que escriben apuntes en
  `notas/saleh/capNN-<tema>.md` (índice y mapa de páginas en `notas/saleh/README.md`;
  página PDF = página libro + 22). **Terminado: los 24 capítulos y los apéndices A–C +
  Símbolos** (25 archivos, ≈25 000 líneas). Ninguna página resultó ilegible; cada apunte marca
  las erratas del libro y los cálculos propios (lista resumida en el README). Muestreo de
  calidad, limitado: Tabla 5.5-1 (p. 180) y ecs. (3.1-14)/(3.1-15) (p. 78) coinciden con el escaneo. Con los apuntes del
  cap. 22 se añadieron a la Tarea 2 las citas exactas (22.3-10) y (22.3-12) para τ(z) y z₀.
- Juanes pidió parar el proceso (límite de uso de 5 h); al restablecerse se reanudaron los
  agentes detenidos sin perder lo leído. Hubo una segunda interrupción por el mismo límite
  (restablecido a las 8:10) con los caps. 17, 18, 20–24 y apéndices en curso; también se
  reanudaron. Cada agente conserva su contexto, así que una interrupción no pierde páginas leídas.

### Pendiente
- Control de calidad más amplio de los apuntes del Saleh si se van a usar para citar en un
  entregable (se muestrearon solo los caps. 3 y 5). `bibliografia/README.md` ya tiene los tres libros.
- Revisión de Juanes del PDF de la Tarea 2; MATLAB con licencia para regenerar las figuras.
- Commit (esperar orden): Tarea 2 completa, apuntes del Saleh, notas.

## 2026-11-04 (miércoles) — Tarea 2: dispersión, pulsos y polarización

### Hecho
- Proyecto final pausado por decisión de Juanes (estado guardado en memoria y en la entrada del
  2026-10-30). Enunciado nuevo: `talleres/Tarea2-OpticaNoLineal (1).pdf` (8 puntos).
- Lectura del Saleh 2.ª ed. (PDF escaneado, renderizado con PyMuPDF): §5.4–5.7 (pp. 164–196,
  con problemas) y todo el cap. 6 (pp. 197–242). Confirmado: página PDF = página del libro + 22.
  Aviso: el "problema 5.6-3" del punto 3 es el de la 1.ª edición (en la 2.ª, 5.6-3 es "Group
  velocity in a metal"); se resolvió con el enunciado del taller.
- Carpeta `talleres/taller-02-dispersion-polarizacion/`:
  - `Tarea_2_ONL.tex`: solución completa de los 8 puntos (5.5-1; velocidad de grupo del medio
    resonante con regiones normal/anómala por los dos criterios; pulso de 100 ps en 1 km:
    τ_d ≈ 4.88 µs y ensanchamiento despreciable, z₀ > 100 km; método FFT con
    H = exp(−jπD_ν ν² z) y solución analítica τ(z) = τ₀√(1+(z/z₀)²); 6.1-8 (rotador de 90°,
    orden inverso = −90°, misma polarización); 6.2-5 (Brewster, θ₁+θ₂ = 90°, dipolos); 6.3-2
    (tan θ_max = n_e/n_o, θ_max = 45.17°, ρ_max = 0.333°); 6.6-2 (cos^N(π/2N) → 1).
  - `punto4_pulso_dispersion.m` (entregable MATLAB) y réplica `punto4_pulso_dispersion_py.py`;
    `figuras_puntos_2_7_8.py`; 9 figuras PNG+PDF en `figuras/`.
- `notas/contexto-proyecto.md`: sección del segundo dispositivo (distro kali-linux, MATLAB
  R2026b, Python de Windows con numpy/matplotlib/fitz, sin LaTeX).

### Pendiente
- **Compilar el PDF**: no hay LaTeX y el agente no puede descargar Tectonic. Juanes debe bajarlo
  (comando en `contexto-proyecto.md` §2) y correr `./tectonic Tarea_2_ONL.tex`; luego revisar
  el PDF.
- MATLAB R2026b falla con error de licencia 5201 en modo batch: iniciar sesión en MathWorks y
  relanzar `punto4_pulso_dispersion` para regenerar las figuras del punto 4 desde MATLAB (hoy
  salen de la réplica en Python, con resultados idénticos).
- Revisión de Juanes del documento; decidir si se sube el enunciado escaneado al repo.
- Proyecto final: ver entrada del 2026-10-30.

## 2026-10-30 (viernes) — Verificación de referencias y opciones no lineales de Lumerical

### Hecho
- `scripts/verificar_referencias.py` (Python de Linux, solo stdlib): coteja cada referencia de un
  informe Markdown contra Crossref, OpenAlex, Semantic Scholar, PubMed y arXiv; compara título,
  primer autor y año; propone DOI para las entradas sin él. Salida: tabla
  `research_notes/<informe>/verificacion_referencias.md`. Uso:
  `python3 scripts/verificar_referencias.py INFORME.md SALIDA.md [--json x.json]`.
  Semantic Scholar limita a ~100 consultas / 5 min sin clave → muchas ✘ en esa columna no
  significan que falte la referencia. Scopus y Web of Science no se consultan (clave institucional).
- Estado del arte (118 refs): los 108 DOI resuelven en Crossref y OpenAlex; los 5 preprints
  existen en arXiv; ningún DOI apuntaba a otro artículo. Se corrigieron 4 títulos descriptivos
  (Li 2025, Ou 2025, Maier 2023, Yu 2022) por los canónicos y se cerraron 5 "DOI sin verificar"
  (Sabouri 2019, Elshaari 2016, Kendir & Yaltkaya 2022, Chen 2019, Ren 2024). Sin DOI quedan solo
  la tesis de Segelstein y los 4 preprints arXiv.
- Informe de simulación (51 DOI): todos resuelven; los "revisar" eran falsos positivos del parser
  (texto del enlace = revista o año). Corregidos en el script: DOI con paréntesis (Haelterman 1992,
  Ikeda 1979), autor en texto de enlace, æ/ø en la normalización.
- Opciones no lineales de Lumerical (dos páginas de Ansys): materiales "Chi2", "Chi3/Chi2",
  "Chi3 Raman Kerr" (con material base) y "Kerr nonlinear" (sin base, sin dispersión) en
  FDTD/varFDTD; FDE es lineal. Ejemplo de SC en PCF = FDE (A_eff, n_g, D, pendiente) →
  INTERCONNECT `NLSE_WGD`; mismo flujo que `seccion_v1` (FDE → GNLSE propia). `NLSE_WGD` no está
  en v202 local; sí en v261 del cluster (sirve de contraste, solo β₂–β₃, un solo paso).

### Pendiente
- Correr `seccion_v1` (paso00 → 06) cuando el Lumerical local esté libre y haya RAM.
- Decidir si se abre la línea LLE propia (numpy, puerto drop) y los barridos en el cluster.
- Commit de informes, notas y `verificar_referencias.py` (esperar orden).

## 2026-10-29 (jueves) — Búsquedas profundas: simulación no lineal y estado del arte

### Hecho
- Informe `proyecto-final/reports/Simulación no lineal anillos add drop.md`: qué puede y qué
  no puede hacer Lumerical en no lineal (sin LLE; χ⁽³⁾ en FDTD/varFDTD; NLSE_WGD y NL_RING
  solo en versiones nuevas), flujo FDE → LLE propia con puerto drop, umbral ~130 W con agua.
- Informe `proyecto-final/reports/Estado del arte supercontinuo en anillos.md` (118 refs con
  DOI): en microanillo "supercontinuo" = solitón disipativo + ondas dispersivas; octava en
  Si₃N₄ solo con 740–800 nm; no hay peine publicado en Si₃N₄ de 400 nm a 1550 nm; con 400 nm
  la ruta es pulsos oscuros (35–90 nm) o bombeo pulsado; un solo peine Kerr en agua
  (toroide de sílice a 780 nm); ningún refractómetro de volumen con microcomb.
- Notas de ambas búsquedas en `proyecto-final/research_notes/`.

### Pendiente
- Correr `seccion_v1` (paso00 → 06) cuando el Lumerical local esté libre y haya RAM.
- Decidir si se abre la línea LLE propia (numpy, puerto drop) y los barridos en el cluster.
- Commit de informes y notas (no se ha hecho; esperar orden).

## 2026-10-04 (domingo) — Arranque del proyecto final

### Hecho
- Tema propuesto: efectos no lineales en Si₃N₄ sobre un anillo add-drop; viabilidad de
  supercontinuo aplicado a sensado de índice de refracción.
- Lectura (solo lectura) del repo de tesis `../fotonica-integrada`; resumen en
  `proyecto-final/contexto-fotonica-integrada.md`.
- Copiadas de la tesis las 4 skills de Lumerical (`.claude/skills/`), la regla de cluster y la
  infraestructura de código local (plantilla `proyecto-final/simulaciones/_plantilla/`:
  entorno lumapi, motor FDTD por subproceso, almacén HDF5/contratos, modos FDE, figuras).
  Protocolo resumido en `CLAUDE.md` § Simulaciones Lumerical.
- Regla de prioridad (Juanes): ONL solo corre si el Lumerical local está libre de la tesis; lo
  pesado va al cluster con la misma regla. Skill `recursos-simulaciones` + `scripts/ram_lumerical.py`
  (código 4 = OCUPADO): mide la RAM de Windows,
  atribuye procesos de Lumerical a ONL o a la tesis y da veredicto CABE/AJUSTADO/NO CABE
  (calibración 40 B/celda en FDTD 3D). Medida de prueba: 0.4 GB disponibles de 7.4 GB y una
  sesión `fdtd-solutions` huérfana (PID 2568, creada 11:15).

- Búsqueda bibliográfica (3 subagentes, DOI verificados en Crossref): 48 referencias (47 DOI + libro de Boyd) sobre χ⁽³⁾
  del SiN, supercontinuo, microcombs, χ⁽²⁾ del SiN y sensado, en
  `proyecto-final/referencias-no-lineal-SiN.txt`. Conclusión: el SC no requiere χ⁽²⁾ (es χ⁽³⁾);
  con 400 nm de espesor la guía es de dispersión normal → rutas: SC ANDi (Rebolledo-Salgado
  2022), pulsos oscuros (Xue 2015) o acoplamiento de modos (Kim 2017).

- Decisión: sensado de VOLUMEN (refractómetro, n 1.33→1.37); superficial más adelante.
- Estudio `proyecto-final/simulaciones/seccion_v1/` escrito (7 pasos: validación, materiales,
  dispersión H=400, espesor de referencia, curvatura, cifras no lineales, GNLSE). paso01 corrido
  (controles OK). Pruebas analíticas 6/6 OK y cadena completa probada con Lumerical simulado.
  `scripts/esperar_lumerical_libre.sh` espera a que el Lumerical local quede libre.

### Pendiente
- Correr seccion_v1 (paso00 → paso06) cuando el Lumerical local esté libre de la tesis.
- Definir alcance del proyecto (fuente SC en guía vs. efectos en el anillo).

## 2026-09-30 (miércoles, tarde) — Tarea 1: documento final

### Hecho
- Lectura del manuscrito del usuario (`talleres/Tarea1.pdf`, 16 pp.): punto 1 y punto 4
  (3.1-4, 5.2-1 a, 5.3-1, 5.4-1). Enunciados verificados en Saleh (pp. 195 y 84 del libro).
- El punto 1 es Saleh 5.1-1: f(t) = exp(−t²/τ²)·exp(j2πν₀t) (con portadora; la transcripción
  anterior de este repo la omitía).
- Documento final `talleres/taller-01-fundamentos/Tarea_1_ONL.tex` / `.pdf` (22 pp.) con el
  formato de `talleres/Homework_3_PIC.pdf`: puntos 1–4 (a pedido del usuario, sin sección de
  referencias ni apéndice de código; las fuentes se citan en línea).
  Compila con Tectonic.
- Redactados en el estilo del inciso (a): Saleh 5.2-1 (b) no lineal/no dispersivo/local/homogéneo,
  (c) lineal/dispersivo (oscilador de Lorentz)/local/homogéneo, (d) lineal/no dispersivo/local/
  inhomogéneo.
- Verificación del manuscrito: punto 1, 3.1-4 y 5.4-1 correctos. **Errores corregidos en 5.3-1**:
  (a) β = k₀/√2 (no 2π/λ₀: el campo no es onda plana y debe cumplir Helmholtz); (b) H tiene además
  componente H_z = −j(E₀/√2η₀)cos(βy)e^{−jβz} (el reemplazo ∇ → −jk solo vale para ondas planas).
  (c) y (d) quedan igual (la potencia promedio va en +z; la parte en y es reactiva).
- En 2b se incluyó la nota sobre el "−1" del enunciado (se mantiene Shockley; §6.1 del contexto).

### Pendiente
- Revisión del usuario del documento final; decidir si se sube `Tarea1.pdf`/`Homework_3_PIC.pdf`
  al repo (PDF de terceros sin versionar).

## 2026-09-30 (miércoles) — Tarea 1, punto 4: Saleh 5.2-1 (a)

### Hecho
- `git pull`: llegó `talleres/taller-01-fundamentos/punto4_cintura_haz.py` (cálculo de la cintura
  w₀ de un haz gaussiano, trabajado por el usuario en el otro dispositivo).
- Lectura completa del cap. 5 de Saleh & Teich (§5.1–5.7, pp. 149–195 del libro = pp. 171–217 del
  PDF). El PDF es escaneado y no tiene texto extraíble: se leyó renderizando las páginas con
  PyMuPDF. Desfase de páginas: página del PDF = página del libro + 22.
- Saleh 5.2-1 (a), 𝒫 = ε₀χℰ − a∇×ℰ: lineal, homogéneo, no dispersivo en el tiempo,
  **espacialmente dispersivo** (P = ε₀χE + j a k×E) e isótropo (supuesto; medio quiral u
  ópticamente activo). Solución en
  `talleres/taller-01-fundamentos/solucion-punto4-saleh-5.2-1a.md`.
- Se comparó con el razonamiento del usuario: coincide en lineal, homogéneo y no dispersivo.
  Le faltaba la dispersión espacial, y su justificación de la linealidad (que "∇×ℰ es un campo
  independiente") no era correcta: la linealidad se debe a que ∇× es un operador lineal.

### Pendiente
- Saleh 5.2-1 (b)–(d), 5.3-1, 5.4-1 y 3.1-4 (este último ya tiene `punto4_cintura_haz.py`).
- Punto 1 de la Tarea 1; decisiones pendientes de `notas/contexto-proyecto.md` §6.

## 2026-09-27 (domingo) — Tarea 1, punto 2

### Hecho
- Revisión de `notas/`: programa del curso, clases 1 y 2, `nlo_presentation.pdf` (unidades
  gaussianas) y notas OSE5312 de Hagan, Kik & Van Stryland (SI; cap. 15–16 no lineal).
- Se verificó que MATLAB R2024b (Windows) se ejecuta desde WSL en modo `-batch`.
- `talleres/taller-01-fundamentos/punto2a.m` (i = v²) y `punto2b.m` (diodo mezclador):
  espectros de amplitud por FFT (fs = 10 kHz, T = 1 s, Δf = 1 Hz), validados contra la
  solución analítica (expansión trigonométrica y funciones de Bessel modificadas Iₙ(x),
  x = 0.2/0.026). Figuras en `talleres/taller-01-fundamentos/figuras/`.
- Punto 3: `punto3.m` y `solucion-punto3.md`. Razón I₂f/I₃f por Taylor (alrededor de V₀)
  = 6V_T/V₁ = 0.78 vs. exacta I₂(x)/I₃(x) = 1.4065 (error −44.5 %); Taylor válido (<10 %)
  solo para V₁ < 63 mV.
- Documento `solucion-puntos-2-3.pdf` (20 pp., fuente `solucion-puntos-2-3.tex`) con la
  derivación completa de los puntos 2 y 3, figuras, verificaciones y código. Se compila con
  Tectonic (`tectonic solucion-puntos-2-3.tex`); no hay LaTeX instalado en el sistema.

### Pendiente
- Puntos 1 y 4 (Saleh 5.2-1, 5.3-1, 5.4-1, 3.1-4).
- Registrar la bibliografía en `bibliografia/README.md`; crear `notas/generalidades-del-curso.md`.

## 2026-09-26 (sábado) — Creación del repositorio

### Hecho
- Se creó el repositorio `ONL` con la estructura inicial: `bibliografia/`, `talleres/`,
  `proyecto-final/`, `notas/`, `scripts/`, `datos/` y `figuras/`.
- Los PDF de `bibliografia/` quedan fuera del repo (`.gitignore`) por derechos de autor.

### Pendiente
- Agregar el programa y calendario del curso en `notas/generalidades-del-curso.md`.
- Cargar la bibliografía del curso y registrarla en `bibliografia/README.md`.
