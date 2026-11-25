# Plan de acción (4 semanas): supercontinuo en SiN y su respuesta al índice del analito

Creado el 2026-11-19. Ventana: **2026-11-20 → 2026-12-17**.
Base: la guía del estado del arte (`guia-estado-del-arte/`), las 44 fichas (`lecturas/2026-11-19/`)
y el estudio `simulaciones/seccion_v1/` (código escrito, FDE sin correr).

## 1. Objetivo y resultado final

**Pregunta:** ¿cómo cambia el espectro de salida de un supercontinuo (SC) en Si₃N₄ de 400 nm cuando
cambia el índice del analito (n = 1.33 → 1.37, sensado de volumen)?

**Entregable del mes:** espectros simulados S(λ; n_analito) y una figura de mérito de sensado
(nm/RIU o dB/RIU, y límite de detección estimado) para **dos arquitecturas**, comparadas entre sí:

| | Arquitectura | Qué cambia con n | Riesgo |
|---|---|---|---|
| **A** | SC generado en guía con **óxido** → filtrado por el anillo add-drop **en agua** (el de la tesis) | Las resonancias del drop se corren a lo ancho de todo el SC (S ≈ 150–200 nm/RIU medido en la tesis) | Bajo: es física lineal sobre una fuente ancha. Resultado garantizado |
| **B** | El **analito es el cladding de la guía** donde se genera el SC (tramo corto, 2–5 mm) | Cambian β(ω), γ y α(ω) → cambian los bordes del espectro, su forma y (si existe) la posición de una onda dispersiva | Medio/alto: es lo novedoso (sin antecedente publicado), pero la sensibilidad puede ser pequeña en dispersión normal |

Por qué B es viable aunque el agua absorba 47 dB/cm: con Γ_agua ≈ 0.2 la guía pierde ~10 dB/cm,
pero el rompimiento de onda ocurre en ~2 mm (cálculo ilustrativo y Ren 2024), así que un tramo
de 2–5 mm con analito pierde solo 2–5 dB. Lo que no se sabe es cuánto se mueve el espectro con n:
eso lo decide el FDE (semana 1).

## 2. Cronograma

### Semana 1 (20–26 nov): parámetros lineales con FDE — **todo depende de esto**
1. `paso00_validacion` (minutos): reproducir n_eff = 1.5967 y n_g = 1.9798 de la tesis.
2. `paso02_dispersion_h400` (1–2 h, background): W = 0.6–2.6 µm, λ = 1.0–2.2 µm, TE₀ y TM₀,
   cladding SiO₂ y analito n = 1.33 / 1.35 / 1.37. Salidas: n_eff(λ), β₂…β₄, A_eff, γ, Γ_agua, α(λ).
   - Ampliación necesaria: añadir n = 1.34 y 1.36 (5 puntos de n) para derivar ∂β/∂n con confianza.
3. Mientras corre (Python, sin Lumerical): **mejorar la GNLSE**
   - dispersión completa β(ω) interpolada del FDE en lugar de Taylor hasta β₄;
   - pérdida α(ω) dependiente de la frecuencia (agua);
   - γ(ω) con la corrección de Lægsgaard 2007 (opcional; primero τ_sh efectivo).
4. **Validar la GNLSE contra dos casos publicados** (ya en las fichas):
   - Dudley 2006, Fig. 3 (835 nm, 10 kW, 15 cm; parámetros en `SCGBookCode`);
   - Rebolledo-Salgado 2022 (régimen normal: β₂ = 44 ps²/km, γ = 0.7 W⁻¹m⁻¹, 20 cm, ~50 fs, 328 pJ → 1010–2020 nm).

**Hito 1 (26 nov) — decisión:** tabla β₂(W, n, polarización) a 1550 nm y ∂β₂/∂n.
- ¿Alguna combinación (TM₀, o W particular, con agua) queda cerca de dispersión cero? Si sí → hay
  onda dispersiva sintonizable por n: B se vuelve la línea principal.
- Si todo es normal y ∂β₂/∂n es pequeño → B se hace igual (como resultado, aunque sea "sensibilidad
  baja"), y A pasa a ser la línea principal.

### Semana 2 (27 nov–3 dic): arquitectura B — SC con el analito como cladding
1. GNLSE con β(ω; n), γ(n), α(ω; n) para n = 1.33…1.37, en las 2–3 secciones finalistas.
   Bomba: sech² de 100 fs a 1550 nm; energías de 30, 100, 300 pJ y 1 nJ; L = 1–10 mm.
2. Métricas por caso:
   - corrimiento de los bordes del espectro a −20 dB [nm/RIU];
   - cambio de potencia en bandas fijas [dB/RIU] (lectura "power-only", compatible con la tesis);
   - posición de la onda dispersiva, si la hay [nm/RIU];
   - centroide y ancho RMS.
3. Mapa de diseño: sensibilidad frente a (W, L, energía). Elegir el punto de operación.
4. Variante de dos tramos: SC generado con óxido (L₁) + tramo con analito (L₂), para separar
   "generar" de "sensar".

**Hito 2 (3 dic):** figura S(λ; n) de la arquitectura B y su sensibilidad.

### Semana 3 (4–10 dic): arquitectura A y robustez
1. **A:** función de transferencia analítica del add-drop (drop y through) con n_eff(λ; n) y α(λ; n)
   del FDE y los acoplos de la tesis (κ ≈ 0.2, Q_L ≈ 9.5×10³). Entrada: el SC de la guía con óxido.
   Salida: espectro del drop frente a n; corrimiento de cada resonancia y su dispersión a lo ancho
   del SC (S(λ)); lectura power-only con la cascada de espectrómetros de la tesis.
2. **Robustez** (decide si un cambio de n se distingue del ruido):
   - energía del pulso ±5 %; ancho de la guía ±10 nm; espesor ±2 %;
   - n₂: valor central 2.4×10⁻¹⁹ y el de Porcel (γ/3.6);
   - temperatura: dn/dT del agua (−1×10⁻⁴ K⁻¹) como "falso analito".
3. **Coherencia** |g₁₂|: ensamble de 20–50 realizaciones con ruido de un fotón por modo
   (Dudley ec. 6). Trivialmente paralelo → cluster si no hay jobs de la tesis; si no, local de noche.
4. Opcional si sobra tiempo: `paso04` (FDE curvo) para el n_g(λ) real del anillo, y FDTD 3D lineal
   del anillo en el cluster para validar la transferencia analítica.

**Hito 3 (10 dic):** comparación A frente a B con la misma métrica (LOD estimado en RIU).

### Semana 4 (11–17 dic): colchón, figuras e informe
- Rehacer lo que haya fallado; barridos finales en el cluster si hacen falta.
- Figuras finales (PNG + PDF, ejes con unidades) e informe: estado del arte → método → resultados →
  límites. Bitácora y `ESTADO.md` al día.

## 3. Recursos y reglas

- **Lumerical local (v202), FDE:** solo si no hay sesión de la tesis viva y hay ≥ 1 GB de RAM libre.
  Comprobación del 2026-11-19: ningún proceso de Lumerical vivo (turno libre), pero solo 0.72 GB
  de RAM disponibles → **hay que cerrar aplicaciones en Windows antes de lanzar**.
  `python3 scripts/ram_lumerical.py --fde` antes de cada corrida.
- **Cluster (v261):** no hace falta para el FDE. Se usa para los ensambles de ruido y los barridos
  de la GNLSE (solo numpy/scipy, salida `.npz`) y, opcional, el FDTD 3D lineal del anillo. Misma
  regla: solo si no hay jobs de la tesis.
- **Todo lo no lineal va en Python** (GNLSE). Lumerical no simula el SC de forma útil aquí; su papel
  es dar β(ω), A_eff, Γ y α.
- Procesos > 5 min: en background con la skill `vigilancia-procesos-largos`. No se mata nada de la tesis.

## 4. Riesgos y planes B

| Riesgo | Señal | Respuesta |
|---|---|---|
| Lumerical local ocupado o sin RAM toda la semana 1 | `ram_lumerical.py` da OCUPADO / NO CABE | FDE en el cluster (v261), o el solver semivectorial de la tesis (`modos_fd.py`) para tendencias; las semanas 2–3 arrancan con β₂ supuesto y se rehacen después |
| La sensibilidad de B es muy baja (dispersión normal fuerte) | corrimiento de bordes < ~1 nm por 10⁻² RIU | Reportarlo como resultado; probar TM₀, anchos cerca de dispersión cero y bombeo a 1064 nm (agua casi transparente); A sigue en pie |
| El SC es demasiado angosto con energías realistas | < 100 nm a −20 dB con 100 pJ | Subir energía (hasta 1 nJ), pulsos más cortos (50 fs), o guía de óxido más larga en A |
| La GNLSE no reproduce los casos de validación | error en el ancho > 10 % | No avanzar a la semana 2 hasta resolverlo; contrastar con `gnlse-python` |

## 5. Lo primero que hay que hacer

1. Liberar RAM en Windows (≥ 1 GB libre) y correr `paso00` y `paso02`.
2. En paralelo: GNLSE con β(ω) completo + los dos casos de validación (no necesita Lumerical).
