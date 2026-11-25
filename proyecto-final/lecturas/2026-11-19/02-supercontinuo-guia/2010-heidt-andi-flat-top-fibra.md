---
titulo: "Pulse preserving flat-top supercontinuum generation in all-normal dispersion photonic crystal fibers"
autores: "Heidt, A. M."
anio: 2010
revista: "J. Opt. Soc. Am. B 27(3), 550–559"
doi: "10.1364/JOSAB.27.000550"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/heidt2010.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [ANDi, dispersión totalmente normal, PCF, SPM, optical wave breaking, FWM, autoempinamiento, coherencia g12, espectro plano, RK4IP, CQE, compresión de pulsos]
relevancia_proyecto: alta
---

# Heidt 2010: estudio numérico (GNLSE, RK4IP) del SC plano y coherente en PCF ANDi a 1080 nm. Explica la dinámica SPM → autoempinamiento → OWB → FWM, pero **no da ninguna fórmula de z_WB ni del ancho máximo**

## Resumen (3–5 líneas)
Estudio **puramente numérico** del SC en fibras de cristal fotónico (PCF) con dispersión totalmente normal (ANDi) bombeadas a **1080 nm** con pulsos de fs de alta potencia (hasta 270 kW). Con la PCF óptima (Λ = 1.55 µm, d/Λ = 0.37; pico de D ≈ −15 ps/(nm·km)) y un pulso gaussiano de **50 fs, 5 nJ y 90 kW**, en **10 cm** se obtiene un espectro de más de una octava (**700–1400 nm**) con planitud de **±1 dB**, **|g₁₂⁽¹⁾| = 1 en toda la banda** y un único pulso de unos 800 fs, comprimible a menos de 10 fs eliminando solo el chirp lineal (5 fs y 1.5 ciclos con compensación total de fase). Explica que la división del espectro en dos picos ocurre ya en ANDi cuando el pico de D se acerca a cero, por el empinamiento del flanco trasero (autoempinamiento + γ(ω)) seguido de OWB y FWM. El ancho y la coherencia no dependen de la duración del pulso (50–300 fs a 90 kW).

## Pregunta y contexto
- En dispersión anómala (fisión de solitones) el SC es ancho pero tiene estructura fina, varios pulsos en el tiempo y poca coherencia con pulsos de más de 100 fs, porque la MI amplifica el ruido (sec. 1).
- Las alternativas previas (PCF con dos ZDW, fibras DF-DDF con un tramo anómalo inicial) dejan huecos espectrales o necesitan ese tramo anómalo porque se usaban unos 1 kW de pico.
- Con osciladores de Yb a 1080 nm de más de 200 kW de pico, basta una fibra ANDi plana. El objetivo (sec. 1): (i) mantener un único pulso; (ii) que sea recomprimible por medios simples; (iii) obtener un espectro ancho, estable y plano con alta densidad espectral de potencia.

## Plataforma / dispositivo
- **PCF de sílice** de núcleo sólido, red hexagonal de agujeros: Λ = 1.45–1.70 µm y d/Λ = 0.30–0.43 (sec. 2). Todas son monomodo para cualquier λ (endlessly single-mode).
- Dispersión y A_eff calculadas con el método analítico empírico de Saitoh y Koshiba [21], validado con un solver multipolar [22].
- Fibra mantenedora de polarización bombeada por un eje (sec. 2). **Por construcción excluye la MI de polarización.**
- **ANDi para d/Λ ≤ 0.395** con Λ = 1.55 µm (Fig. 1a). Con Λ variable y d/Λ = 0.37, ANDi para Λ ≤ 1.68 µm (Fig. 7a).
- **Fibra elegida: Λ = 1.55 µm, d/Λ = 0.37**, con pico de D ≈ −15 ps/(nm·km) (sec. 3; el signo menos se lee en la Fig. 1a, porque la extracción del texto lo pierde). Para d/Λ = 0.39, el pico es ≈ −3 ps/(nm·km).
- MFD de unos 1.3–3.3 µm entre 800 y 1400 nm (Fig. 1b). Varía poco con d/Λ.
- Longitud: **10 cm**, elegida para que el espectro llegue a un estado estacionario. Pérdida despreciada (α = 0).

## Métodos
- **GNLSE** completa, ec. (1), integrada con **RK4IP** (Hult 2007 [23]) y paso adaptativo **CQE** (conservation quantity error, basado en la conservación del número de fotones; Heidt, JLT 27, 3984 (2009) [25]).
- Dispersión en el dominio de la frecuencia, con el operador completo β(ω) − β₁ω − β₀ obtenido de la simulación de la PCF (no truncado en Taylor).
- **Toda la parte no lineal se evalúa en frecuencia**, para evitar derivadas numéricas e incluir γ(ω) = n₂ω₀/(cA_eff(ω)).
- Incluye autoempinamiento (τ_shock = 1/ω₀) y **Raman** de la sílice: f_R = 0.18, h_R(t) de Stolen et al. [24].
- n₂ ≈ 3 × 10⁻²⁰ m²/W (sílice).
- **Ruido** (solo cuando se calcula la coherencia): un fotón por modo con fase aleatoria en cada bin espectral, más el Raman espontáneo Γ_R, ec. (2). En las demás simulaciones Γ_R = 0.
- **Coherencia**: |g₁₂⁽¹⁾(λ, t₁ − t₂ = 0)|, ec. (3), con un conjunto de **20 simulaciones**.
- Resolución temporal de menos de 1 fs. Tasa de repetición supuesta de 80 MHz para las potencias medias.
- Bomba gaussiana (sec. 3–4); con sech² los resultados son similares, y el gaussiano da un espectro algo más liso (sec. 4).
- Experimentos de aislamiento de efectos (Fig. 5): (a) solo SPM + GVD, sin choque ni Raman, γ = 20 W⁻¹km⁻¹ constante; (b) (a) + autoempinamiento; (c) (a) + γ(ω); (d) todo sin Raman retardado, R(t) = δ(t).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Bomba | 1080 nm; gaussiano de 50 fs FWHM; 5 nJ; 90 kW | — | sec. 3 |
| Fibra óptima | Λ = 1.55 µm, d/Λ = 0.37; pico de D ≈ −15 | ps/(nm·km) | sec. 3, Fig. 1a |
| Ancho tras 10 cm | 700–1400 (más de una octava) | nm | sec. 3, Fig. 6a |
| Planitud | ±1 dB respecto de la media; ≥ 0.5 mW/nm (a 80 MHz) | — | sec. 3, Fig. 6a |
| Coherencia | \|g₁₂⁽¹⁾\| = 1 en toda la banda (20 realizaciones) | — | Fig. 6a |
| Pulso a la salida | único, ≈ 800 fs FWHM (1.07 ps para d/Λ = 0.30; 530 fs para 0.39) | fs | sec. 3 |
| Compresión solo del chirp lineal | pico principal < 10 fs, con pedestal de ~1 ps | fs | Fig. 6b |
| Compresión total de fase | 5 fs (1.5 ciclos), 730 kW de pico, hasta 2 kW/nm | — | sec. 3 |
| Inicio del OWB (modelo completo, d/Λ = 0.39) | ≈ 6 mm (flanco trasero); banda nueva en ≈ 700 nm | mm | sec. 3, Fig. 3–4 |
| Inicio del OWB, solo SPM + GVD | 9 mm en el flanco delantero (pendiente máx. 3 kW/fs, banda en ≈ 1500 nm); 14 mm en el trasero (4.5 kW/fs, ≈ 800 nm) | mm | Fig. 5a |
| OWB con autoempinamiento / con γ(ω) | 8.5 mm (7.6 y 8 kW/fs), banda en ≈ 700 nm | mm | Fig. 5b, c |
| OWB con todo | 5 mm (11.5 kW/fs); componentes hasta 650 nm | mm | Fig. 5d |
| Estado estacionario | el ensanchamiento acaba en ≈ 5 cm; hasta 10 cm solo se suaviza | cm | sec. 3, Fig. 3 |
| División del espectro | dos partes separadas por un valle de ~10 dB para d/Λ > 0.37, aún en ANDi | — | sec. 3, Fig. 2a |
| Barrido de energía | 1–15 nJ (18–270 kW) a 50 fs; con 15 nJ el pulso sale de ≈ 2 ps y se comprime a 4 fs | — | sec. 4, Fig. 8 |
| Barrido de duración | 50–300 fs a 90 kW constantes: mismo ancho, mismas formas y misma coherencia (300 fs) | — | sec. 4, Fig. 9a |
| Caso 200 fs, 20 nJ | 20 cm de fibra; fase predominantemente cuadrática | — | Fig. 9b |

## Ecuaciones clave
Ec. (1), GNLSE (copiada de la p. 551), con T el tiempo en el marco que viaja a la velocidad de grupo:
$$\frac{\partial A}{\partial z}=-\frac{\alpha}{2}A+\sum_{k\ge2}\frac{i^{k+1}}{k!}\beta_k\frac{\partial^kA}{\partial T^k}+i\gamma\left(1+i\tau_{\rm shock}\frac{\partial}{\partial T}\right)\left[A(z,T)\left(\int_{-\infty}^{+\infty}R(T')\,|A(z,T-T')|^2\,dT'+i\Gamma_R(z,T)\right)\right]\tag{1}$$
con $\tau_{\rm shock}=1/\omega_0$, $\gamma(\omega)=n_2\omega_0/(cA_{\rm eff}(\omega))$, $R(t)=(1-f_R)\delta(t)+f_Rh_R(t)$ y $f_R=0.18$. Es la convención de Dudley 2006 / Agrawal (ondas $e^{i(\beta z-\omega t)}$).

Ec. (2), correlación del ruido Raman espontáneo:
$$\langle\Gamma_R(\Omega,z)\Gamma_R^*(\Omega',z')\rangle=\frac{2f_R\hbar\omega_0}{\gamma}\,|{\rm Im}[h_R(\Omega)]|\,[n_{\rm th}(|\Omega|)+U(-\Omega)]\,\delta(z-z')\,\delta(\Omega-\Omega')\tag{2}$$
con $\Omega=\omega-\omega_0$, $n_{\rm th}(\Omega)=[\exp(\hbar\Omega/k_BT)-1]^{-1}$ y $U$ el escalón de Heaviside.

Ec. (3), grado de coherencia de primer orden:
$$|g_{12}^{(1)}(\lambda,t_1-t_2)|=\left|\frac{\langle E_1^*(\lambda,t_1)E_2(\lambda,t_2)\rangle}{\sqrt{\langle|E_1(\lambda,t_1)|^2\rangle\langle|E_2(\lambda,t_2)|^2\rangle}}\right|\tag{3}$$
evaluada en $t_1-t_2=0$ y promediada sobre pares de 20 simulaciones independientes.

Ec. (4), frecuencia generada por el FWM que dispara el OWB (las componentes de SPM hacen de bomba y la cola del pulso, de semilla):
$$\omega_{\rm FWM}=2\omega_{\rm pump}-\omega_{\rm seed}\tag{4}$$
Ejemplo (sec. 3): con componentes de SPM hasta $\Omega=\omega-\omega_0=90$ THz (815 nm) y semilla en $\Omega=0$, sale $\Omega_{\rm FWM}=180$ THz (655 nm), que coincide con el borde azul de la Fig. 3.

**Verificaciones pedidas:**
1. **Distancia de wave breaking (OWB).** **Heidt 2010 no usa ni da ninguna fórmula de z_WB**, para ninguna forma de pulso. El OWB se trata solo cualitativamente, citando a Anderson et al. 1992 [27] y a Finot et al. 2008 [28], y se localiza en las simulaciones (6 mm, 9/14 mm, 8.5 mm y 5 mm; ver la tabla). La expresión de la guía, $z_{\rm WB}\approx L_D/\sqrt{4e^{-3/2}N^2-1}$, debe seguir citándose a Finot 2008 o a Brès et al., Nanophotonics 12, 1199 (2023), ec. (13), donde está verificada para pulsos **gaussianos** con T₀ la semianchura a 1/e de la intensidad. **Ni la confirma ni la contradice; la atribución a Heidt 2010 sería incorrecta.**
2. **Fórmulas del ancho espectral máximo (Δω_max) en ANDi.** **No existen en este artículo.** Las únicas ecuaciones son las (1)–(4). Lo más cercano es la ec. (4), que da la frecuencia del borde generado por el FWM, no un ancho máximo cerrado. Lo cualitativo (sec. 5): el ancho máximo se consigue maximizando P₀ y minimizando la GVD en la bomba, a costa de la planitud. **Esto corrige la guía**, cuya tabla de lecturas (línea 360) atribuye a Heidt 2010 las "fórmulas del ancho máximo con OWB". Habrá que buscarlas en Finot 2008 (JOSA B 25, 1938), en Heidt et al., Opt. Express 19, 3775 (2011) o en Heidt et al., JOSA B 34, 764 (2017). Ninguno de los tres está verificado.
3. **Condiciones de coherencia.** \|g₁₂⁽¹⁾\| = 1 en 700–1400 nm con **50 fs, 5 nJ, 90 kW y L = 10 cm** (Fig. 6a), y sin degradación con **300 fs** a 90 kW (Fig. 9a; la longitud es la necesaria para el estado estacionario, 20 cm en el caso de 200 fs). La conclusión del autor es que la coherencia **no depende de la duración del pulso** ("even with pump pulses of 300 fs duration or longer", sec. 4). **Matiz importante:** el modelo es escalar, en fibra mantenedora de polarización y con solo 20 realizaciones. La MI de polarización queda excluida y el ruido Raman entra, pero sobre solo 10 cm. Heidt et al. 2017 (JOSA B 34, 764) acotan después esa independencia por el ruido Raman y la MI de polarización. Para Si₃N₄, con Raman mucho menor, la conclusión es todavía más favorable.
4. **Parámetros de diseño de la fibra.** Λ = 1.55 µm, d/Λ = 0.37, PCF de sílice de núcleo sólido; D con forma casi parabólica y pico ≈ −15 ps/(nm·km) cerca de 1080 nm; n₂ ≈ 3 × 10⁻²⁰ m²/W; f_R = 0.18; L = 10 cm; α = 0. γ no se da a 1080 nm; en la prueba simplificada se usa γ = 20 W⁻¹km⁻¹ (0.02 W⁻¹m⁻¹).

## Figuras clave
- **Fig. 1**: (a) D(λ) entre 800 y 1400 nm para Λ = 1.55 µm y d/Λ = 0.30–0.42 en pasos de 0.02. Curvas convexas con pico cerca de 1000–1100 nm que suben con d/Λ: de −55 a +10 ps/(nm·km) aproximadamente. (b) MFD entre 1.3 y 3.3 µm.
- **Fig. 2**: (a) espectros tras 10 cm en función de d/Λ (52 espectros, escala logarítmica truncada a −40 dB); la línea azul marca los ZDW. (b) pulsos a la salida.
- **Fig. 3**: evolución espectral en 5 cm para d/Λ = 0.39. A los 6 mm salta energía a ≈ 700 nm; al final quedan dos picos, en 700 y 1300 nm.
- **Fig. 4**: (a) pulso a la entrada y a 6.5 mm: flanco trasero empinado, con batidos. (b) espectrograma al inicio del OWB.
- **Fig. 5**: aislamiento de efectos, 600–1800 nm frente a 0–0.04 m. Solo SPM + GVD da un ensanchamiento casi simétrico, con OWB a ambos lados. El autoempinamiento y γ(ω) suprimen el OWB del lado rojo y adelantan el del lado azul.
- **Fig. 6**: (a) espectro plano de 700–1400 nm con \|g₁₂\| = 1 encima. (b) pulso comprimido (<10 fs).
- **Fig. 7**: D(λ) y espectros para d/Λ = 0.37 con Λ = 1.45–1.75 µm. El espectro es plano y continuo para Λ ≤ 1.6 µm, donde el pitch apenas influye.
- **Fig. 8**: espectros lineales con 1–15 nJ y espectrograma con 15 nJ (pulso de ≈ 2 ps).
- **Fig. 9**: espectros con 50–300 fs a 90 kW, todos iguales; coherencia con 300 fs; perfil y fase del caso de 200 fs y 20 nJ.

## Limitaciones y advertencias de los autores
- Es un trabajo solo numérico; no hay experimento.
- Al aumentar P₀, los picos laterales crecen más que el centro y se pierde planitud. Se compensa con más GVD normal (menor d/Λ), a costa del ancho (sec. 4).
- Si el pico de D se acerca a cero (d/Λ > 0.37), el espectro se parte en dos con un valle de unos 10 dB, aun siendo ANDi.
- Las componentes azules adquieren chirp no lineal y quedan en un pedestal de ~1 ps tras comprimir solo el chirp lineal.
- El ancho y la densidad espectral están limitados en la práctica por el láser disponible y el umbral de daño de la PCF (sec. 5).
- Fibra mantenedora de polarización, sin pérdidas, con PCF calculadas por fórmulas empíricas.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Mecanismo, no fórmulas.** Es la referencia de la dinámica del régimen del proyecto. El ensanchamiento inicial por SPM es asimétrico hacia el azul porque el autoempinamiento y γ(ω) empinan el flanco trasero. Después, el OWB del flanco trasero genera por FWM, ec. (4), el borde azul, y el del flanco delantero (si ocurre), el rojo. Esto debería verse en la GNLSE de `seccion_v1` si incluye el término de choque y γ(ω).
- **Validación de la GNLSE.** Repetir la Fig. 5 (con y sin choque) en el caso del proyecto es una prueba barata para comprobar que el término de choque está bien implementado: sin choque, el OWB debe salir casi simétrico.
- **Órdenes de magnitud distintos.** Heidt usa 90 kW, L_D grande (fibra) y un pico de D de solo −15 ps/(nm·km). En Si₃N₄ de 400 nm se espera β₂ de +200 a +800 ps²/km, es decir, D de unos −160 a −630 ps/(nm·km) a 1550 nm, con ∼0.3–3 kW. Según las conclusiones de Heidt, mucha GVD normal da un espectro **más plano pero más estrecho**.
- **Coherencia.** Apoya que en ANDi la coherencia no depende de la duración del pulso, hasta al menos 300 fs; para pulsos más largos hay que mirar los límites de Heidt 2017 (Raman y MI de polarización). En SiN, el Raman es muy débil.
- **Corrección a la guía.** La tabla de lecturas (línea 360) dice "fórmulas del ancho máximo con OWB (sin verificar)": **no están en Heidt 2010**. La ec. de z_WB tampoco: se queda con Finot 2008 / Brès 2023, ec. (13). La pendiente "fórmulas del ancho máximo de Heidt 2010" (línea 395) debe reasignarse a Finot 2008 o a Heidt 2011/2017.
- **Para el paso adaptativo.** Este artículo usa RK4IP + CQE (Heidt 2009, JLT 27, 3984) y lo presenta como el método más rápido; es la cita adecuada si `seccion_v1` usa paso adaptativo por conservación del número de fotones.

## Frases textuales útiles
- (Resumen) "coherent octave spanning SC spectra with flatness of better than 1 dB can be achieved over the entire bandwidth."
- (Sec. 3) "These oscillations also indicate the onset of optical wave breaking (WB) [27]".
- (Sec. 5) "The broadest possible spectral bandwidth may be reached by maximizing the input peak power and minimizing the GVD at the pump wavelength, but at the cost of decreased spectral flatness."
- (Sec. 5) "One of the major advantages of the SC generation in the ANDi PCFs is the independence of coherence properties, spectral bandwidth, and temporal compressibility on the input pulse duration."

## Referencias que vale la pena seguir
- [2] J. M. Dudley, G. Genty, S. Coen, Rev. Mod. Phys. 78, 1135 (2006): modelo de ruido y g₁₂.
- [23] J. Hult, J. Lightwave Technol. 25, 3770 (2007): RK4IP.
- [25] A. M. Heidt, J. Lightwave Technol. 27, 3984 (2009): paso adaptativo CQE.
- [27] D. Anderson, M. Desaix, M. Lisak, M. L. Quiroga-Teixeiro, JOSA B 9, 1358 (1992): teoría del wave breaking.
- [28] C. Finot, B. Kibler, L. Provost, S. Wabnitz, JOSA B 25, 1938 (2008): OWB en fibras normales; origen de z_WB.
- [24] R. H. Stolen et al., JOSA B 6, 1159 (1989): h_R(t) de la sílice.
- [7] M. Frosz, P. Falk, O. Bang, Opt. Express 13, 6181 (2005): SC con dos ZDW.
- No citados aquí, pero posteriores: A. M. Heidt et al., Opt. Express 19, 3775 (2011), experimento de SC coherente en PCF ANDi; A. M. Heidt et al., JOSA B 34, 764 (2017), límites de coherencia (Raman, MI de polarización).
