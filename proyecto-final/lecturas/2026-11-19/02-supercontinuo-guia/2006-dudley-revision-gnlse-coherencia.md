---
titulo: "Supercontinuum generation in photonic crystal fiber"
autores: "Dudley, J. M.; Genty, G.; Coen, S."
anio: 2006
revista: "Rev. Mod. Phys. 78(4), 1135–1184"
doi: "10.1103/RevModPhys.78.1135"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/dudley2006.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [revisión, GNLSE, fisión de solitones, ondas dispersivas, coherencia g12, ruido de un fotón por modo, PCF, Raman, L_fiss, MI]
relevancia_proyecto: alta
---

# Dudley, Genty y Coen 2006: la revisión canónica del SC en fibra. GNLSE (ec. 2), |g₁₂| (ec. 6), caso de validación de la Fig. 3 y criterio de coherencia N ≲ 10

## Resumen (3–5 líneas)
Revisión de 50 páginas sobre la generación de supercontinuo (SC) en fibra de cristal fotónico (PCF). Escribe la GNLSE escalar con choque y Raman (ec. 2) y el modelo de ruido cuántico: un fotón por modo en la entrada más el Raman espontáneo (ec. 5). Define el grado de coherencia |g₁₂⁽¹⁾(λ)| (ec. 6) y su promedio espectral. Descompone la dinámica femtosegundo en fisión de solitones (L_fiss ≈ L_D/N), corrimiento Raman y ondas dispersivas. Luego estudia la dependencia con λ, duración, chirp y ruido; el régimen de pulsos largos (MI); las fibras con dos ZDW; y da guías prácticas. Concluye que bombear en **dispersión normal da SC coherente y sin estructura fina, pero más angosto** (Sec. VI.D.3 y IX.A).

## Pregunta y contexto
¿Qué mecanismos físicos producen el SC en PCF en todo el intervalo de parámetros publicado (de fs a CW)? ¿Cómo se modelan con precisión? ¿Qué regímenes dan un SC coherente? Sec. I–II repasan la historia, desde el medio masivo y la fibra convencional hasta la PCF desde Ranka 2000. Sec. IV presenta el modelo. Sec. V–VII cubren la dinámica según la duración del pulso, Sec. VIII otros casos y Sec. IX las conclusiones.

## Plataforma / dispositivo
- PCF de sílice de núcleo sólido, con diámetro de agujero φ = 1.4 µm y paso Λ = 1.6 µm. Es la fibra de Ranka et al. 2000a, con ZDW ≈ 780 nm (Sec. V.A; Fig. 2).
- La Fig. 2 compara β₂ y D de esa PCF con los de otra (Λ = 1 µm, φ = 0.6 µm, que tiene dos ZDW) y con la SMF28.
- Fibra de las simulaciones: L = 15 cm, γ = 0.11 W⁻¹m⁻¹ a 835 nm, sin pérdida (α = 0 "para aislar las interacciones no lineales y dispersivas", Sec. IV.A).

## Métodos
- **Ecuación**: GNLSE escalar, unidireccional y monomodo en el dominio del tiempo (Blow-Wood / Karasawa), ec. (2). Comprobaron que la formulación en frecuencia de François 1991 da resultados idénticos (Sec. IV.A).
- **Dispersión**: se recomienda aplicar β(ω) completo en frecuencia, sin aproximaciones. Para reproducibilidad dan la serie de Taylor hasta β₁₀ (Tabla I), que da "resultados casi idénticos".
- **Choque**: τ_shock = 1/ω₀ más la corrección por A_eff(ω) (ec. 3). En la Fig. 3 usan **τ_shock = 0.56 fs**, calculado con la ec. (3), en vez de 1/ω₀ = 0.443 fs.
- **Raman**: R(t) = (1−f_R)δ(t) + f_R h_R(t) con **f_R = 0.18**. Para h_R "es común usar la sección eficaz Raman experimental (Stolen et al., 1989)", aunque las formas analíticas de Blow y Wood 1989 o de Hollenbeck y Cantrell 2002 dan resultados "esencialmente idénticos". **La revisión no escribe la h_R analítica ni da τ₁ ni τ₂.**
- **Integrador**: split-step de Fourier "mejorado". El paso no lineal se integra con Runge-Kutta de 2.º orden, tratando la derivada temporal como perturbación (Blow y Wood; erratas corregidas en Cristiani 2004). La convolución Raman se hace como producto en frecuencia, con las partes real e imaginaria de la susceptibilidad Raman (Sec. IV.B).
- **Discretización**: T_span·F_span = N_p. Para el SC femtosegundo más ancho se necesita F_span ≈ 1000 THz y T_span ≈ 20 ps, es decir N_p ≈ 2¹⁵ (Sec. IV.B).
  - Hay que evitar el enrollamiento temporal con una ventana absorbente y comprobar la conservación del número de fotones.
  - El paso en z se elige con un **estudio de convergencia**; citan a Sinkin 2003 para la elección del paso.
- **Ruido** (Sec. IV.D):
  - en la entrada, ruido de disparo semiclásico: **un fotón por modo con fase aleatoria en cada bin espectral**. El equivalente temporal es una fluctuación de amplitud por bin con desviación √(número de fotones);
  - durante la propagación, Raman espontáneo con el término multiplicativo Γ_R (ec. 5);
  - el ruido asociado a la pérdida lineal se desprecia.
- **Estadística**: un ensamble de simulaciones con semillas distintas. En la Sec. VI.D usan **20 simulaciones, que "dieron 200 pares" de SC** (con 20 campos independientes salen 20·19/2 = 190 pares distintos; el texto dice 200).
- **Espectrograma**: ec. (4), con compuerta igual al pulso de entrada de 50 fs.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Caso Fig. 3: λ₀ | 835 | nm | Sec. V.A |
| β₂ | −11.830 | ps²/km | Tabla I |
| β₃ | 8.1038 × 10⁻² | ps³/km | Tabla I |
| β₄ | −9.5205 × 10⁻⁵ | ps⁴/km | Tabla I |
| β₅ | 2.0737 × 10⁻⁷ | ps⁵/km | Tabla I |
| β₆ | −5.3943 × 10⁻¹⁰ | ps⁶/km | Tabla I |
| β₇ | 1.3486 × 10⁻¹² | ps⁷/km | Tabla I |
| β₈ | −2.5495 × 10⁻¹⁵ | ps⁸/km | Tabla I |
| β₉ | 3.0524 × 10⁻¹⁸ | ps⁹/km | Tabla I |
| β₁₀ | −1.7140 × 10⁻²¹ | ps¹⁰/km | Tabla I |
| γ | 0.11 | W⁻¹m⁻¹ | Sec. V.A |
| Pulso | $A(0,T)=\sqrt{P_0}\,{\rm sech}(T/T_0)$ | — | Sec. V.A |
| P₀ | 10 | kW | Sec. V.A |
| T₀ | 28.4 (FWHM de intensidad 1.763 T₀ = 50 fs) | fs | Sec. V.A |
| L | 15 | cm | Sec. V.A |
| f_R | 0.18 | — | Sec. IV.A |
| τ_shock | 0.56 (con la corrección de A_eff(ω), ec. 3) | fs | Sec. V.A |
| Ruido en la Fig. 3 | incluido; una sola realización | — | Sec. V.A |
| Ancho de salida, Fig. 3 | más de una octava a −20 dB: 550–1100 nm | nm | Sec. V.A |
| Ensanchamiento inicial | casi simétrico, la mayor parte en los primeros 0.5 cm; asimétrico desde unos 1 cm | cm | Sec. V.A |
| N (Fig. 3) | ≈ 8.5 (cálculo propio: 8.66) | — | Sec. V.B.1 |
| Caso didáctico N = 3 | P₀ = 1.25 kW; L_D = 6.8 cm; z_sol = 10.6 cm; L_D/N ≈ 2.3 cm; 5L_D ≈ 34 cm | — | Sec. V.B.1 |
| Primer solitón expulsado (N = 3) | P₀ = 3.48 kW, FWHM 10 fs (T₀ = 5.67 fs) | — | Sec. V.B.2 |
| β₂ a 800 nm / 900 nm | −4.259 / −26.48 ps²/km (N ≈ 14.4 y 5L_D ≈ 94 cm / N ≈ 5.5 y 5L_D ≈ 15 cm) | ps²/km | Sec. VI.A |
| Bombeo normal (600–700 nm) | SPM + GVD normal, espectro y pulso casi simétricos, ancho limitado | — | Sec. VI.A, Figs. 13–14 |
| Coherencia (150 fs, 10 kW, 10 cm) | casi nula salvo junto a la bomba; la fase a 835 nm se dispersa > 4π | — | Sec. VI.D.1, Fig. 18 |
| Coherencia contra λ (150 fs, 4 kW, 10 cm) | ≈ 1 para bombeo normal (< 760 nm); cae cerca de la ZDW; se recupera por encima de 880 nm | — | Sec. VI.D.3, Fig. 21a |
| Pulsos ≤ 50 fs | coherentes en todo el intervalo de λ estudiado | — | Fig. 21b |
| Criterio en N | L_MI ≈ 16 L_NL, de donde N ≪ 16. Empíricamente, N ≲ 10 da coherencia alta y N ≳ 30 baja | — | Sec. VI.D.3, Fig. 22 |

**Ojo: el "L_D/N ≈ 2.3 cm" de la revisión es para el caso didáctico N = 3**, no para la Fig. 3. Con los parámetros de la Fig. 3, L_D = 6.8 cm y N ≈ 8.7, así que L_fiss ≈ 0.8 cm (cálculo propio). Eso cuadra con el "a partir de unos 1 cm" de la Fig. 3.

## Ecuaciones clave
**Convención de campo y de Fourier** (Sec. IV.A):
- campo $\mathbf E(\mathbf r,t)=\tfrac12\hat{\mathbf x}\{E(x,y,z,t)\,e^{-i\omega_0 t}+{\rm c.c.}\}$, es decir, **convención $e^{-i\omega t}$** (física);
- $\tilde E(x,y,z,\omega)=F(x,y,\omega)\tilde A(z,\omega-\omega_0)e^{i\beta_0 z}$;
- $A(z,t)=\frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde A(z,\omega-\omega_0)\,e^{-i(\omega-\omega_0)t}\,d\omega$. La transformada directa es, por tanto, $\tilde A=\int A\,e^{+i(\omega-\omega_0)t}dt$;
- |A|² está en W. Marco comóvil: T = t − β₁z.

**Área efectiva**, ec. (1):
$$A_{\rm eff}(\omega)=\frac{\left(\iint|F(x,y,\omega)|^2dxdy\right)^2}{\iint|F(x,y,\omega)|^4dxdy}\qquad(1)$$

**GNLSE**, ec. (2), copiada del PDF:
$$\frac{\partial A}{\partial z}+\frac{\alpha}{2}A-\sum_{k\ge2}\frac{i^{k+1}}{k!}\beta_k\frac{\partial^kA}{\partial T^k}=i\gamma\left(1+i\tau_{\rm shock}\frac{\partial}{\partial T}\right)\left(A(z,T)\int_{-\infty}^{+\infty}R(T')\,|A(z,T-T')|^2dT'+i\Gamma_R(z,T)\right)\qquad(2)$$
- El PDF escribe $A(z,t)$ delante de la integral; se entiende $A(z,T)$.
- α: pérdida lineal (se toma 0).
- β_k: coeficientes de Taylor de β(ω) en ω₀. En frecuencia, el operador exacto es $\beta(\omega)-\omega\beta_1-\beta_0$, con ω medida desde ω₀.
- $\gamma=\omega_0n_2(\omega_0)/[c\,A_{\rm eff}(\omega_0)]$.
- $R(t)=(1-f_R)\delta(t)+f_Rh_R(t)$, con f_R = 0.18.
- $\tau_{\rm shock}=\tau_0=1/\omega_0$ sin la corrección.
- Γ_R: ruido Raman espontáneo (0 si no se incluye ruido).

**Choque corregido**, ec. (3):
$$\tau_{\rm shock}=\tau_0-\left[\frac{d}{d\omega}\ln\!\left(\frac{1}{n_{\rm eff}(\omega)A_{\rm eff}(\omega)}\right)\right]_{\omega_0}=\tau_0-\left[\frac{1}{n_{\rm eff}}\frac{dn_{\rm eff}}{d\omega}\right]_{\omega_0}-\left[\frac{1}{A_{\rm eff}}\frac{dA_{\rm eff}}{d\omega}\right]_{\omega_0}\qquad(3)$$
- El término en n_eff suele ser despreciable.
- Como dA_eff/dω < 0, la corrección aumenta τ_shock.
- Se supone que n₂ no depende de la frecuencia.

**Espectrograma**, ec. (4): $\Sigma(\omega,\tau)=\left|\int E(t)g(t-\tau)e^{-i\omega t}dt\right|^2$.

**Ruido Raman espontáneo**, ec. (5):
$$\langle\Gamma_R(\Omega,z)\Gamma_R^*(\Omega',z')\rangle=\frac{2f_R\hbar\omega_0}{\gamma}\,|{\rm Im}[h_R(\Omega)]|\,[n_{\rm th}(|\Omega|)+U(-\Omega)]\,\delta(z-z')\delta(\Omega-\Omega')\qquad(5)$$
con Ω = ω − ω₀, $n_{\rm th}=[\exp(\hbar\Omega/k_BT)-1]^{-1}$ y U el escalón de Heaviside.

**Grado de coherencia de primer orden**, ec. (6):
$$|g_{12}^{(1)}(\lambda,t_1-t_2)|=\left|\frac{\langle E_1^*(\lambda,t_1)E_2(\lambda,t_2)\rangle}{\sqrt{\langle|E_1(\lambda,t_1)|^2\rangle\langle|E_2(\lambda,t_2)|^2\rangle}}\right|\qquad(6)$$
- ⟨·⟩ es el promedio sobre **pares de espectros generados de forma independiente**, es decir, simulaciones con ruido distinto.
- Se evalúa en t₁ − t₂ = 0, que es la visibilidad de franjas a diferencia de camino nula en el experimento de Young con dos fuentes.
- **Promedio espectral** (Sec. IV.D, sin número): $\langle|g_{12}^{(1)}|\rangle=\int|g_{12}^{(1)}(\lambda,0)|\,|E(\lambda)|^2d\lambda\big/\int|E(\lambda)|^2d\lambda$. El espectro medio es $S_{\rm avg}=\langle|E(\lambda)|^2\rangle$.
- |g₁₂| mide sobre todo la estabilidad de fase. Un campo de amplitud aleatoria uniforme con fase perfecta da |g₁₂| = 0.75.
- El valor se calcula sobre el ancho de banda de un bin de la simulación, es decir, es un promedio sobre muchos modos longitudinales.

**Escalas y fisión** (Sec. V.B, sin número):
- $N^2=L_D/L_{NL}$, con $L_D=T_0^2/|\beta_2|$ y $L_{NL}=1/(\gamma P_0)$;
- $z_{\rm sol}=\frac{\pi}{2}L_D$;
- $L_{\rm fiss}\sim L_D/N$, que es la distancia de ancho de banda máximo; los solitones se separan hacia 5L_D;
- solitones expulsados (Kodama y Hasegawa 1987): $P_j=P_0(2N-2j+1)^2/N^2$ y $T_j=T_0/(2N-2j+1)$, con j = 1…N;
- autocorrimiento Raman: $d\omega_R/dz\propto|\beta_2|/T_0^4$ (Gordon 1986);
- conservación de área: $N=(\gamma\Theta^2/|\beta_2|)^{1/2}$, con $\Theta=\sqrt{P_0}T_0$ (nota 12).

**Onda dispersiva** (Sec. V.B.2): $\beta(\omega_s)-\omega_s/v_{g,s}+(1-f_R)\gamma P_s=\beta(\omega_{DW})-\omega_{DW}/v_{g,s}$.

**MI / FWM con onda continua** (Sec. VII.A.2):
- ganancia de amplitud $g=[(\gamma P_0)^2-(\kappa/2)^2]^{1/2}$;
- desajuste $\kappa=2\gamma P_0+2\sum_{m\ge1}\frac{\beta_{2m}}{(2m)!}\Omega^{2m}$;
- longitud de MI estimada $L_{MI}\approx16L_{NL}$ (Sec. VI.D.3).

## Figuras clave
- **Fig. 2**: β₂ (ps²/km) y D (ps/nm/km) contra λ para dos PCF y la SMF28. La PCF de la Fig. 3 tiene ZDW ≈ 780 nm.
- **Fig. 3**: evolución espectral (400–1300 nm, 20 dB/div) y temporal (0–4 ps, 10 kW/div) en z = 0, 0.5, 1, 2, 5, 10 y 15 cm.
  - Abajo, mapas de densidad con escala logarítmica de 40 dB.
  - Pulso sech² de 835 nm, 10 kW y 50 fs FWHM. Salida: 550–1100 nm a −20 dB.
  - El pico de solitón más fuerte llega a unos 2.5 ps con 15 cm.
- **Fig. 4**: salida detallada.
  - Picos temporales A y B ↔ picos Raman del lado rojo.
  - C ≈ 550 nm (onda dispersiva normal) ↔ pedestal en el flanco trasero.
- **Figs. 5–7**: solitón N = 3 ideal, periódico con z_sol = 10.6 cm (Fig. 5); fisión inducida por Raman a lo largo de 0.5 m (Fig. 6); inicio de la fisión hacia L_D/N ≈ 2.3 cm y comparación con Kodama-Hasegawa (Fig. 7).
- **Figs. 8–9**: onda dispersiva del primer solitón expulsado (3.48 kW, 10 fs), sin Raman y con Raman. El Raman reduce la energía transferida a la onda dispersiva.
- **Fig. 10**: espectrograma de la salida de la Fig. 3. Batido de 165 THz entre la onda dispersiva y el solitón.
- **Fig. 11**: comparación con Corwin 2003: 22 fs, 0.9 nJ, 15 cm, ZDW de 770 nm; más de 400 THz a −20 dB.
- **Figs. 13–14**: dependencia con λ de bombeo, de 600 a 900 nm (10 kW, 50 fs, 15 cm).
  - A 600 nm (normal, lejos de la ZDW): SPM pura y simétrica.
  - 650–700 nm: transferencia a través de la ZDW.
  - Desde 780 nm: dinámica de solitones.
- **Fig. 18**: cinco realizaciones (150 fs, 10 kW, 10 cm), espectro medio de 20, |g₁₂(λ)| y fase a 835 nm.
- **Fig. 20**: evolución de |g₁₂| para 100 fs y 150 fs. Con 100 fs se mantiene coherente hasta 1–2 cm en 500–1200 nm.
- **Fig. 21**: ⟨|g₁₂|⟩ contra λ (150 fs, 4 kW, 10 cm) y mapa contra λ y duración.
- **Fig. 22**: ⟨|g₁₂|⟩ contra N para 790–900 nm, 30–200 fs, 3–30 kW y 10 cm.

## Limitaciones y advertencias de los autores
- Modelo escalar y monomodo. Las envolventes valen hasta el ciclo único (Brabec-Krausz), pero hay regímenes en discusión (Sec. IV.A).
- La pérdida lineal se omite en las simulaciones mostradas. Se desprecian el ruido asociado a la pérdida y el ruido técnico de baja frecuencia (Sec. IV.D).
- |g₁₂| es un promedio sobre muchos modos longitudinales (ancho de un bin ≫ 80 MHz).
- El criterio N ≪ 16 no es una ley universal. Hay que verificar cada caso con simulación (Sec. VI.D.3).
- Siempre hace falta un estudio de convergencia en z y en la malla.
- El rompimiento de onda óptico (*optical wave breaking*, OWB) **no se trata explícitamente en ninguna parte de la revisión**. La búsqueda de "wave breaking" en el texto no da resultados. El régimen normal se describe solo como "SPM + GVD normal" (Agrawal 2001): ensanchamiento temporal rápido, caída de la potencia pico y ancho limitado (Sec. VI.A). El único "breaking" es el de simetría en la fisión de solitones (Sec. II.B).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Ecuación para `paso06` (GNLSE)**: la ec. (2), con α ≠ 0 (pérdida de la guía de SiN) y f_R = 0 en el caso base. Aplicar β(ω) completo del FDE en frecuencia, como recomienda la revisión, no la serie de Taylor. τ_shock con la ec. (3), que necesita A_eff(ω) y n_eff(ω) del FDE.
- **Ruido para |g₁₂|**: un fotón por modo con fase aleatoria en cada bin; ensamble de unas 20 realizaciones (cuidado: 20 realizaciones dan 190 pares distintos). Reportar la ec. (6) y su promedio espectral ponderado por |E(λ)|².
- **Régimen normal**: la revisión confirma que el bombeo normal da coherencia ≈ 1 y espectro sin estructura fina, a costa de ancho (Sec. VI.D.3 y IX.A). Es la justificación cualitativa del ANDi. **No trae fórmulas de OWB**; para L_WB hay que citar a Brès 2023 (ec. 13), Heidt 2010 o Finot 2008, no a Dudley.
- **Caso de validación (verificación c)**: **SCGBookCode/test_Dudley.m coincide con la Fig. 3 en todos los parámetros físicos.**
  - Coinciden λ₀ = 835 nm, P₀ = 10 kW, T₀ = 28.4 fs (sech), L = 0.15 m, γ = 0.11 W⁻¹m⁻¹ y f_R = 0.18.
  - β₂…β₁₀ coinciden en las cinco cifras tras pasar de ps^k/km a s^k/m (factor 10^(−12k−3)). Por ejemplo, −11.830 ps²/km = −1.1830 × 10⁻²⁶ s²/m y 8.1038 × 10⁻² ps³/km = 8.1038 × 10⁻⁴¹ s³/m.
  - **Diferencias que hay que declarar** si se usa como prueba:
    1. **τ_shock**: la RMP usa 0.56 fs (corregido con A_eff(ω)); el código usa W = ω, es decir, 1/ω₀ = 0.443 fs.
    2. **h_R**: la RMP usa la sección eficaz experimental de Stolen 1989; el código usa la forma de Blow-Wood con τ₁ = 12.2 fs y τ₂ = 32 fs. **Estos τ₁ y τ₂ no aparecen en la RMP.** La revisión dice que las dos opciones dan resultados esencialmente idénticos.
    3. **Ruido**: la Fig. 3 incluye ruido (una realización).
    4. **Malla**: la RMP no da la malla de la Fig. 3, solo la regla general N_p ≈ 2¹⁵ y T_span ≈ 20 ps; el código usa 2¹³ puntos y 12.5 ps.
    5. **Integrador**: la RMP usa split-step con RK2 en el paso no lineal; el código usa la imagen de interacción con ode45.
  - La comparación debe ser cualitativa y de bordes: 550–1100 nm a −20 dB y onda dispersiva hacia 550 nm. No se puede esperar una coincidencia punto a punto con la figura.
- **Contra la guía**:
  - La ec. de la GNLSE de la guía (sección del protocolo, línea 261) es la ec. (2) con el signo de α pasado al lado derecho; **confirmada**.
  - La guía atribuye a esta revisión "el caso de validación estándar"; **confirmado**, con los matices de τ_shock y h_R de arriba.
  - "L_fiss ≈ L_D/N" está **confirmado** (Sec. V.B.1), pero es una definición empírica de los autores.

## Frases textuales útiles
- "the dispersion operator can be applied directly and in an approximation-free manner in the frequency domain […] and this is the approach to be recommended" (Sec. IV.A).
- "input pulse shot noise is modeled semiclassically through the addition of a noise seed of one photon per mode with random phase on each spectral discretization bin" (Sec. IV.D).
- "this fission distance can be usefully and simply defined as L_fiss ∼ L_D/N" (Sec. V.B.1).
- "Pumping a PCF in the normal GVD regime is thus a simple method to ensure coherent SC generation. However […] the SC spectral width is comparatively much smaller due to the rapid initial temporal spreading of the pump pulses" (Sec. VI.D.3).
- "input pulses where N ≲ 10 possess high coherence, and input pulses where N ≳ 30 possess low coherence" (Sec. VI.D.3).
- "An advantage of normal GVD pumping, however, is that the SC spectrum generated will generally be free of fine structure" (Sec. IX.A).
- "it is essential always to test the simulation fidelity through a convergence study" (Sec. IV.B).

## Referencias que vale la pena seguir
- Blow y Wood, IEEE JQE 25, 2665 (1989): GNLSE y h_R analítica; erratas en Cristiani et al. 2004.
- Drummond y Corney, JOSA B 18, 139 (2001): modelo cuántico del ruido.
- Dudley y Coen, Opt. Lett. 27, 1180 (2002) e IEEE JSTQE 8, 651 (2002): coherencia; caso de Hult 2007.
- Kibler et al. 2005: τ_shock con A_eff(ω).
- Sinkin et al., JLT 21, 61 (2003): elección del paso.
- Stolen et al., JOSA B 6, 1159 (1989): h_R experimental de la sílice.
- Akhmediev y Karlsson, PRA 51, 2602 (1995): ondas dispersivas como radiación de Cherenkov.
- Nakazawa et al. 1998: SC coherente con bombeo normal.
- J. M. Dudley y J. R. Taylor (eds.), *Supercontinuum Generation in Optical Fibers* (CUP 2010): código SCGBookCode.
