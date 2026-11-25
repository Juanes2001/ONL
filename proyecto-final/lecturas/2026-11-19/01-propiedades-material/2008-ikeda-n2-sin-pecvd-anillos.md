---
titulo: "Thermal and Kerr nonlinear properties of plasma-deposited silicon nitride/silicon dioxide waveguides"
autores: "Ikeda, K.; Saperstein, R. E.; Alic, N.; Fainman, Y."
anio: 2008
revista: "Opt. Express 16(17), 12987–12994"
doi: "10.1364/OE.16.012987"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/ikeda2008.pdf"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [n2, SiN, PECVD, doble frecuencia, anillo add-drop, all-pass, efecto térmico, Kerr, pump-probe, factor de intensificación, Q]
relevancia_proyecto: alta
---

# Ikeda et al. 2008: primer n₂ del SiN (2.4×10⁻¹⁹ m²/W, sin incertidumbre declarada) en un anillo **all-pass** de SiN **PECVD**, separando térmico y Kerr por la frecuencia de modulación del bombeo

## Resumen (3–5 líneas)
Guías y anillos de SiN/SiO₂ depositados por **PECVD de doble frecuencia** (13.56 MHz / 100 kHz alternados, 350 °C), núcleo de **500 nm × 1 µm**, pérdida de **4 dB/cm** (TE). Un anillo **add-drop** (r = 20 µm, g = 700 nm, **Q = 12 900**) muestra corrimiento y biestabilidad con bombeo CW; un pump-probe modulado a 100 kHz (sí responde) y a 4 GHz (no responde) demuestra que esa no linealidad es **térmica**. Un anillo **all-pass** mejorado (r = 20 µm, g = 600 nm, **Q = 35 600**) sí responde a un bombeo modulado a **1 GHz**, con fase opuesta en sondas a cada lado de la resonancia: eso es **Kerr**. Con M = 11.4, 2.6 W en el anillo y Δλ = 0.001 nm (Δn = 1.2×10⁻⁶) obtienen **n₂ = 2.4×10⁻¹⁵ cm²/W = 2.4×10⁻¹⁹ m²/W**, ~10 veces el del SiO₂.

## Pregunta y contexto
- Los conmutadores no lineales en anillos de Si están dominados por portadores libres generados por TPA, con tiempos > 100 ps (Sec. 1). Se busca un material sin TPA (gap ancho) y compatible con CMOS: el SiN.
- El SiN se deposita por LPCVD (~800 °C) o PECVD (~400 °C). La PECVD es atractiva por la baja temperatura (integración multicapa 3D), pero el estrés tensil agrieta las películas; el reactor de doble frecuencia lo controla (Sec. 1–2, ref. [12]).
- En 2008 el n₂ del SiN era desconocido ("unknown in the literature", resumen y Sec. 4).

## Plataforma / dispositivo
- **Proceso (Sec. 2):** Oxford Plasmalab PECVD.
  - SiO₂ inferior: **3 µm**; 5 % SiH₄ en N₂ (170 sccm) + NO₂ (710 sccm), 1000 mT, 350 °C, 13.56 MHz a 20 W.
  - SiN: **500 nm**; 5 % SiH₄ en N₂ (400 sccm) + NH₃ (22 sccm) + N₂ (600 sccm), 650 mT, 350 °C, plasma alternado **13.56 MHz (20 W, 13 s) / 100 kHz (20 W, 7 s)** para controlar el estrés.
  - Índices: **n(SiN) ≈ 1.99**, **n(SiO₂) ≈ 1.46**.
  - Litografía e-beam 30 kV, lift-off de PMMA, máscara de Ni; RIE con CHF₃ (16 sccm) + O₂ (3 sccm), 30 mT, 100 W. **Ancho: 1 µm**.
  - SiO₂ superior: **2 µm**, mismo proceso.
- **Guías:** longitudes hasta 5 mm; pérdida **4 dB/cm** (TE) por recorte (Fig. 1c: ajuste y = −0.0004x − 10.241, con x en µm y pérdida en dB; la ordenada da ≈ 10.2 dB de acoplo total, ≈ 5 dB por faceta).
- **Anillos add-drop (Sec. 2):** r = 10, 15, 20 µm; gaps g = 300, 500, 700 nm. Con g = 700 nm: **Q = 460, 8500 y 12 900** para r = 10, 15, 20 µm (la pérdida por curvatura domina por el contraste moderado). Gaps menores dan Q menor.
- **Anillo add-drop usado para lo térmico:** r = 20 µm, g = 700 nm, resonancia a **1548 nm**, **Δλ = 0.12 nm**, Q = 12 900 (Fig. 2c). FSR (cálculo propio con n_g = 1.91, L = 2π·20 µm): ≈ 10 nm, coherente con la Fig. 2b.
- **Anillo all-pass usado para el Kerr (Sec. 4):** r = 20 µm, g = 600 nm, sin puerto drop, máscara de resina negativa (HSQ, ref. [16]) para paredes más lisas, tapers inversos. **Δλ = 0.044 nm, Q = 35 600** (resonancia cerca de 1567 nm, Fig. 5a). Acoplo fibra–guía: **2.5 dB**.

## Métodos
**Procedimiento completo de separación térmico/Kerr (el que usaría el proyecto):**
1. **Barrido CW de potencia** (Sec. 3, Fig. 3a): la resonancia se corre al rojo al subir la potencia (1548.85 → 1549.17 nm entre ~5 y 23 dBm). A 23 dBm, el barrido de λ de corto a largo da la respuesta triangular asimétrica de la biestabilidad (Fig. 3b). Esto no distingue entre Kerr y térmico (ambos suben n).
2. **Pump-probe con dos frecuencias de modulación** (Sec. 3): sonda CW ≈ 0 dBm en **1558 nm** (en otra resonancia), bombeo de **23 dBm en 1548 nm** modulado a **100 kHz** y a **4 GHz**.
   - 100 kHz: modulación clara de la sonda (Fig. 3c), con subida lenta (> 5 µs).
   - 4 GHz: ninguna modulación.
   - Conclusión: la respuesta del add-drop es **térmica acumulada** (tiempo de respuesta µs).
3. **Modelo térmico** (Sec. 3):
   - Ajuste del espectro a la fórmula analítica de un Fabry-Perot: **n_g = 1.91, α = 1.2 dB/mm, κ = 0.006**.
   - Factor de intensificación ec. (1): **M = 7.2**. Potencia en el anillo: 7.2 × (26 dBm − 5 dB de acoplo) ≈ **0.9 W**.
   - La modulación de la sonda de **5.4 dB** equivale a **Δn = 1.5×10⁻⁴**.
   - Ecuación de tasa (2) con acumulación lineal Δn_a (3) y tiempo de disipación t_c (4). Usan **α = 4 dB/cm** en (3) (el 1.2 dB/mm incluye la pérdida por curvatura, que no calienta) y constantes térmicas del **SiO₂ fundido**, porque el dn/dT del SiN era desconocido: **dn/dT ≈ 1×10⁻⁵ K⁻¹, ρ ≈ 2.2 g/cm³, C_p ≈ 0.76 J/(g·K), k ≈ 0.014 W/(cm·K)**. No dan el valor de R_m.
   - Resultado (Fig. 4): el modelo da acumulación < 1 µs y Δn estacionario menor que 1.5×10⁻⁴. Para reproducir la medida hace falta **t_c 8 veces mayor** y **0.45 de la potencia pico en resonancia** (la resonancia se desplaza al calentarse, así que la intensidad real es menor). Atribuyen el t_c largo al **alto contenido de hidrógeno del SiO₂ PECVD**, que disipa peor. La incertidumbre en dn/dT del SiN solo afecta al Δn estacionario, no a t_c.
4. **Medida Kerr** (Sec. 4):
   - Bombeo modulado a **1 GHz** (más rápido que cualquier respuesta térmica), sonda CW. Se observa una modulación de la sonda a 1 GHz (Fig. 5b).
   - **Prueba de signo:** sonda 1 ligeramente por debajo y sonda 2 ligeramente por encima de la resonancia; sus modulaciones están **en contrafase**, como corresponde a un corrimiento de la resonancia (y no a una modulación de la pérdida). Concluyen que es Kerr.
   - Ajuste del espectro all-pass (ref. [17], Stokes 1982): **n_g = 1.91, α = 1.6 dB/mm, κ = 0.009** (la pérdida no mejoró: domina la curvatura).
   - Ec. (5): **M = 11.4**. Potencia pico de entrada **26 dBm** − 2.5 dB de acoplo → **2.6 W** en el anillo.
   - Profundidad de modulación **1.4 %** ⇒ corrimiento **0.001 nm** ⇒ **Δn = 1.2×10⁻⁶**.
   - **n₂ = Δn/I = 2.4×10⁻¹⁵ cm²/W.** La intensidad implícita es I = Δn/n₂ = 5×10⁸ W/cm², es decir, un área efectiva implícita de ≈ 0.52 µm² (cálculo propio; el artículo no da A_eff).
- No se reporta incertidumbre del n₂ ni el número de repeticiones.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Espesor × ancho del núcleo SiN | 500 × 1000 | nm | Sec. 2, Fig. 1 |
| n(SiN), n(SiO₂) | ≈ 1.99, ≈ 1.46 | — | Sec. 2 |
| Pérdida de la guía (TE) | 4 | dB/cm | Sec. 2, Fig. 1c |
| Q add-drop (r = 10/15/20 µm, g = 700 nm) | 460 / 8500 / 12 900 | — | Sec. 2 |
| Δλ add-drop (r = 20 µm) | 0.12 a 1548 nm | nm | Fig. 2c |
| Ajuste add-drop: n_g, α, κ | 1.91; 1.2 dB/mm; 0.006 | — | Sec. 3 |
| M add-drop | 7.2 | — | Ec. (1) |
| Potencia en el anillo (térmico) | ≈ 0.9 | W | Sec. 3 |
| Δn térmico medido | 1.5×10⁻⁴ (modulación de 5.4 dB) | — | Sec. 3 |
| Tiempo de respuesta térmico medido | > 5 | µs | Fig. 3c |
| Ajuste del modelo térmico | t_c × 8 respecto al SiO₂ fundido; 0.45 P_pico | — | Fig. 4 |
| dn/dT usado (SiO₂, no SiN) | ≈ 1×10⁻⁵ | K⁻¹ | Sec. 3 |
| ρ, C_p, k usados (SiO₂) | 2.2 g/cm³; 0.76 J/(g·K); 0.014 W/(cm·K) | — | Sec. 3 |
| Q all-pass (r = 20 µm, g = 600 nm) | 35 600 (Δλ = 0.044 nm) | — | Fig. 5a |
| Ajuste all-pass: n_g, α, κ | 1.91; 1.6 dB/mm; 0.009 | — | Sec. 4 |
| M all-pass | 11.4 | — | Ec. (5) |
| Potencia pico en el anillo (Kerr) | 2.6 | W | Sec. 4 |
| Modulación de la sonda → corrimiento | 1.4 % → 0.001 nm | — | Sec. 4, Fig. 5b |
| Δn Kerr | 1.2×10⁻⁶ | — | Sec. 4 |
| **n₂ (SiN PECVD, ~1550–1567 nm)** | **2.4×10⁻¹⁵ cm²/W = 2.4×10⁻¹⁹ m²/W**, sin incertidumbre declarada | — | Resumen, Sec. 4 |
| n₂(SiN)/n₂(SiO₂) | ≈ 10 | — | Sec. 4 [18] |

## Ecuaciones clave
- **Ec. (1)**, factor de intensificación del anillo add-drop (forma impresa):
  $$M=\frac{\kappa\,e^{-\alpha L/2}}{2\left(1-\sqrt{1-\kappa}\,e^{-\alpha L/2}\right)^2}=7.2$$
  κ: coeficiente de acoplo en potencia bus–anillo (el mismo en ambos buses); α: pérdida en potencia; L = 2πr. Cálculo propio con α = 1.2 dB/mm, L = 125.7 µm, κ = 0.006: M = 7.25 ✔.
- **Ec. (2)**, ecuación de tasa térmica: $\dfrac{d\Delta n}{dt}=\Delta n_a-\dfrac{\Delta n}{t_c}$.
- **Ec. (3)**, acumulación: $\Delta n_a=\dfrac{(dn/dT)\,I\,\alpha}{2\rho C_p}$ (I: intensidad; α: absorción, 4 dB/cm; ρ: densidad; C_p: calor específico).
- **Ec. (4)**, constante de tiempo: $t_c=\dfrac{\rho\,C_p\,R_m^2}{4k}$ (R_m: radio del modo; k: conductividad térmica). Con las constantes del SiO₂ y R_m = 1 µm (supuesto propio) da t_c ≈ 0.3 µs, coherente con el "< 1 µs" del artículo.
- **Ec. (5)**, factor de intensificación all-pass (forma impresa):
  $$M=\frac{(1-\kappa)\,e^{-\alpha L}}{\left(1-\sqrt{\kappa}\,e^{-\alpha L/2}\right)^2}$$
  **Ojo (cálculo propio):** con κ = 0.009 y α = 1.6 dB/mm, la forma impresa da M ≈ 1.15, no 11.4. Intercambiando κ ↔ 1 − κ, $M=\kappa e^{-\alpha L}/(1-\sqrt{1-\kappa}e^{-\alpha L/2})^2$ da **11.5**, que reproduce el 11.4 del texto. La ec. (5) impresa tiene κ y 1 − κ intercambiados (o usa κ como transmisión directa, contradiciendo la ec. (1)). Usar la forma corregida.
- **Definición de n₂:** $n_2=\Delta n/I$, con $\Delta n\approx n\,\Delta\lambda/\lambda$ (0.001 nm a ~1550 nm con n ≈ 1.9 da 1.2×10⁻⁶ ✔). I = P_anillo/A, con A no declarada.

## Figuras clave
- **Fig. 1(c):** pérdida (dB, de −20 a 0) frente a longitud (0–6000 µm); recta de pendiente −0.0004 dB/µm = 4 dB/cm.
- **Fig. 2(b, c):** espectro del add-drop de 1530 a 1570 nm (pérdida de −60 a −20 dB) y zoom de la resonancia en 1548.6–1548.9 nm con Δλ = 0.12 nm, Q = 12 900.
- **Fig. 3(a):** pico de resonancia (1548.8–1549.2 nm) frente a potencia de entrada (0–23 dBm), con curvatura creciente. **(b)** potencia de salida (0–500 µW) frente a λ (1549–1549.2 nm) a 23 dBm, triangular con caída abrupta en 1549.16 nm. **(c)** bombeo cuadrado de 100 kHz y sonda con subidas exponenciales de varios µs (eje de −25 a 25 µs).
- **Fig. 4:** Δn(t) del modelo (0–5 µs, 0–2×10⁻⁴): curva roja con t_c del SiO₂ fundido (rápida, Δn bajo) y azul con 8 t_c y 0.45 P_pico (se ajusta a la medida).
- **Fig. 5(a):** espectro all-pass de 1530 a 1570 nm (−10 a −3 dB), resonancias de ~3–4 dB de profundidad, Δλ = 0.044 nm, Q = 35 600. **(b)** sondas 1 y 2 en contrafase y bombeo a 1 GHz, de 0 a 10 ns.

## Limitaciones y advertencias de los autores
- La no linealidad térmica es mayor de lo esperado; se atribuye a la disipación lenta del SiO₂ PECVD rico en hidrógeno (Sec. 3, 5).
- El dn/dT del SiN se desconocía; usaron el del SiO₂. Esto solo afecta al Δn térmico estacionario (Sec. 3).
- La pérdida dentro del anillo (1.2–1.6 dB/mm) está dominada por la curvatura (r = 20 µm con contraste 1.99/1.46) (Sec. 4).
- El modelo térmico solo cuadra con un factor 0.45 en la potencia pico, justificado por el desplazamiento de la resonancia.
- **Advertencias propias (no de los autores):**
  - No hay incertidumbre en n₂. La cadena M (ajuste) × acoplo (2.5 dB) × A (no declarada) × Δλ (0.001 nm, en el límite de resolución de una modulación del 1.4 %) hace razonable una incertidumbre de decenas de %.
  - Con α = 1.6 dB/mm y n_g = 1.91, el Q intrínseco sería ≈ 2.1×10⁴, menor que el Q cargado medido (35 600). Ambos no pueden ser ciertos a la vez; probablemente α del ajuste está sobreestimado, lo que afecta a M y, por tanto, a n₂.
  - La "potencia pico de entrada 26 dBm" del experimento a 1 GHz es la de una modulación sinusoidal; no se aclara si I es pico o promedio.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Método (para el anillo add-drop sensor):** el procedimiento es directamente trasladable:
  1. medir el corrimiento CW frente a potencia;
  2. pump-probe con bombeo modulado lento (≈ 100 kHz, respuesta térmica) y rápido (≥ 1 GHz, solo Kerr);
  3. comprobar la contrafase de dos sondas a ambos lados de la resonancia;
  4. ajustar n_g, α, κ del espectro lineal, calcular M y la potencia intracavidad;
  5. n₂ = Δn/I con Δn = n Δλ/λ y A_eff del FDE.
  
  Con Q_L ≈ 10⁴ (como el add-drop de Ikeda, 12 900), el Kerr a 1 GHz solo se vio cuando subieron a Q = 35 600 y 2.6 W en el anillo. En agua (Q_L ≈ 10⁴) es probable que el Kerr quede enmascarado; un método más moderno es el de Tian 2026 (comparar SPM y XPM de dos modos) o el de Gao 2022 (fototérmico).
- **Para la LLE térmica del anillo:** ecs. (2)–(4) dan un modelo de primer orden del Δn térmico, con t_c ∝ R_m²·ρC_p/k. En agua (k ≈ 0.006 W/(cm·K), ρC_p ≈ 4.2 J/(cm³·K)) t_c cambia respecto al SiO₂; hay que recalcularlo.
- **Para la GNLSE y la LLE:** el n₂ = 2.4×10⁻¹⁹ m²/W es de **SiN PECVD con n ≈ 1.99**, no de LPCVD estequiométrico. Es compatible con Gao 2022 (LPCVD, (2.2 ± 0.1)×10⁻¹⁹) y con Tian 2026 (2.35–2.44×10⁻¹⁹ para n₀ = 1.988–1.995). Para la plataforma de 400 nm LPCVD, usar 2.2–2.4×10⁻¹⁹ m²/W como intervalo.
- **Contraste con la guía:**
  - La guía dice "n₂ = 2.4×10⁻¹⁹ medido en anillos add-drop, separando el efecto térmico del Kerr". **Corrección:** el anillo add-drop (Q = 12 900) solo se usó para la parte térmica; **el n₂ se midió en el anillo all-pass (Q = 35 600)**.
  - La guía ya advierte que la película es PECVD: **confirmado** (Sec. 2, 350 °C, doble frecuencia).
  - El n₂ **no tiene incertidumbre publicada**; no debe citarse como "2.4 ± …".
  - El dato de Moss 2013 ("700 nm thick SiN ring resonators") es incorrecto: el espesor es **500 nm** y el ancho 1 µm.
  - Wang 2026 (SiN deuterado) usa este n₂ "por un proceso de fabricación similar": confirmado que es de baja temperatura (PECVD a 350 °C).

## Frases textuales útiles
- "we conclude that the nonlinearity we observed in these experiments corresponds to accumulated thermal nonlinearity" (Sec. 3, tras ver respuesta a 100 kHz y ninguna a 4 GHz).
- "Probe 1 and Probe 2 indicate the cases with the probe wavelength slightly shorter and slightly longer than that of the resonant transmission peak, respectively. Therefore, the modulation phases for these probes should be opposite to each other" (Sec. 4).
- "Therefore, n2 of our SiN film is estimated as n2=Δn/I=2.4×10-15cm2/W, which is 10 times larger than that for SiO2" (Sec. 4).
- "Note that the uncertainty of the dn/dT of SiN only affects the steady state Δn but not the time constant tc" (Sec. 3).

## Referencias que vale la pena seguir
- [4] K. Ikeda, Y. Fainman, Solid-State Electron. 51, 1376 (2007): criterios de material para conmutación Kerr en cavidades; escalado de n₂ con el índice.
- [12] E. P. van de Ven et al., Proc. IEEE VMIC, 194 (1990): PECVD de doble frecuencia.
- [13] M. Notomi et al., Opt. Express 13, 2678 (2005): biestabilidad en nanocavidades de Si.
- [14] M. Sheik-Bahae et al., IEEE J. Quantum Electron. 26, 760 (1990): z-scan.
- [15] C. A. Carter, J. M. Harris, Appl. Opt. 23, 476 (1984): modelos de lente térmica (origen de las ecs. 3–4).
- [17] L. F. Stokes, M. Chodorow, H. J. Shaw, Opt. Lett. 7, 288 (1982): fórmula del resonador all-pass.
- [18] A. Boskovic et al., Opt. Lett. 21, 1966 (1996): n₂ de fibras de telecomunicaciones a 1.55 µm (referencia del SiO₂).
- Posteriores: D. T. H. Tan et al., Appl. Phys. Lett. 96, 061101 (2010), GVD y SPM en SiN del mismo grupo; M. Gao et al., Nat. Commun. 13, 3323 (2022), remedición en LPCVD.
