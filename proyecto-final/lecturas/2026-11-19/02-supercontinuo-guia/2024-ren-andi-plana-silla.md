---
titulo: "On-chip octave-spanning flat supercontinuum in all-normal-dispersion silicon nitride waveguides"
autores: "Ren, K.; Guo, Y.; Zhai, Y.; Zhang, L."
anio: 2024
revista: "Opt. Express 32(6), 8527–8536"
doi: "10.1364/OE.509430"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/On-chip_octave-spanning_flat_supercontinuum_in_all.pdf"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [ANDi, dispersión plana, silla de montar, Si3N4 suspendido, slot, bicapa equivalente, modo TM, GNLSE, Raman, OWB, coherencia g12, planitud espectral, tolerancias de fabricación]
relevancia_proyecto: media
---

# Ren 2024: diseño numérico de una guía de Si₃N₄ suspendida (losa de 400 nm + dos tiras de 1350 nm con slot de 200 nm) con ANDi plana "en silla de montar" (β₂ < 0.22 ps²/m entre 600 y 2760 nm). Con un sech de 250 fs y 30 kW a 960 nm, en 4 cm da un SC de 638–1477 nm a −6 dB, coherente

## Resumen (3–5 líneas)
Estudio **solo numérico**. Proponen una guía de Si₃N₄ LPCVD **suspendida** (SiO₂ eliminado debajo con HF, revestimiento de aire), formada por una **losa de H₂ = 400 nm** con **dos tiras de W = 550 nm y H₁ = 1350 nm separadas por un slot de G = 200 nm**, y paredes a 85°. Es una "bicapa equivalente" de un solo material que da una dispersión totalmente normal, baja y plana "en silla de montar" en el **modo cuasi-TM**: **β₂ < 0.22 ps²/m entre 600 y 2760 nm** (2160 nm de ancho). Con un **sech sin chirp de 250 fs FWHM y 30 kW a 960 nm** (β₂ = 0.09 ps²/m, γ = 1.64 W⁻¹m⁻¹) en **4 cm** con 0.5 dB/cm, la GNLSE (Raman, choque, γ(ω), dispersión a todo orden) da un SC de **638–1477 nm a −6 dB (1.21 octavas)**, con **|g₁₂⁽¹⁾| = 1** (100 realizaciones). Al mover la bomba de 1000 a 2600 nm se mantiene más de una octava a −10 dB, y el resultado casi no depende de la duración del pulso (200–400 fs).

## Pregunta y contexto
- En los SC en chip hay un compromiso entre planitud y ancho (Tabla 1). Los perfiles ANDi habituales son **parabólicos**, lo que limita el ancho plano y la elección de la bomba (sec. 1).
- Proponen aplanar la dispersión con el esquema de "bicapa" de Guo et al. 2016 [44], realizado aquí con un solo material: la capa de bajo índice es el conjunto tira–aire–tira, de índice medio ajustable con el slot (sec. 2).
- El diseño es suspendido para evitar la absorción del SiO₂ en el IR medio (> 10 dB/cm cerca de 2700 nm [35]).

## Plataforma / dispositivo
- **Material:** Si₃N₄ LPCVD de bajo estrés. Revestimiento: **aire** (estructura suspendida; el SiO₂ se elimina localmente bajo la guía con HF diluido, con selectividad 200:1, Fig. 1).
- **Geometría (sec. 2, Fig. 1):** guía parcialmente grabada.
  - Losa (slab) de Si₃N₄, **H₂ = 400 nm**.
  - Encima, dos tiras de Si₃N₄ de **W = 550 nm** de ancho y **H₁ = 1350 nm** de alto (medido sobre la losa, Fig. 1), separadas por un slot de aire de **G = 200 nm**.
  - Ángulo de pared α = 85°. Espesor total de nitruro ≈ 1750 nm.
- **Modo:** cuasi-TM fundamental. El siguiente modo es antisimétrico (difícil de excitar) y no existe un modo simétrico de orden superior (sec. 2).
- **Fabricación propuesta:** LPCVD, EBL (ZEP520A), máscara dura de Cr por lift-off, RIE, agujeros de acceso para el HF y liberación con HF diluido.
- **Solapamiento modal:** el modo a 960 nm tiene un solapamiento normalizado de más de 0.95 con los modos entre 500 y 1500 nm (Fig. 2d).

## Métodos
- Modos y dispersión: solver no especificado en el texto. Dispersión a todo orden, γ(ω) y A_eff(ω).
- **GNLSE**, ec. (1), con pérdida dependiente de λ (en la práctica, 0.5 dB/cm), dispersión a todo orden, SPM con γ(ω) desarrollado en γₙ, autoempinamiento y **Raman** (respuesta del a-SiNx:H de Wang et al. [46]; τ_shock,R = 1.05 fs). Sin pérdida no lineal (TPA despreciable por encima de 500 nm).
- Parámetros numéricos: ventana temporal de **50 ps** (Δf = 20 GHz) y ancho total en frecuencia de **3000 THz** (Δt = 0.33 fs). El integrador no se especifica.
- n₂ = **3 × 10⁻¹⁹ m²/W** (Krückel et al. 2017 [45]).
- Bomba: sech sin chirp, 960 nm, 250 fs FWHM, 30 kW, L = 4 cm.
- Coherencia: |g₁₂⁽¹⁾| con **100 simulaciones** con ruido cuántico aleatorio (según Dudley 2006 [7]).
- Barridos: P₀ de 10 a 30 kW (Fig. 6a), λ de bombeo de 1000 a 2600 nm (Fig. 6b), FWHM de 200 a 400 fs (Fig. 7) y geometría ±2 % y ±2° (Fig. 3).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Geometría | losa de 400 nm; tiras de 550 × 1350 nm; slot de 200 nm; 85°; suspendida en aire | nm | sec. 2, Fig. 1 |
| Región ANDi plana | β₂ < 0.22 ps²/m (220 ps²/km) entre 600 y 2760 nm | — | sec. 2, Fig. 2a |
| D en la región plana | ≈ −220 a −30 ps/(nm·km): mínimo local en ≈ 1500 nm, máximo (≈ −30) en ≈ 2600 nm | ps/(nm·km) | Fig. 3 (lectura) |
| β₂ y γ a 960 nm | 0.09 ps²/m (90 ps²/km; D ≈ −184 ps/(nm·km), cálculo propio); 1.64 W⁻¹m⁻¹ | — | sec. 2 |
| γ(λ) | ≈ 4 W⁻¹m⁻¹ a 500 nm, cae rápido hasta ≈ 0.2 a 3500 nm | W⁻¹m⁻¹ | Fig. 2b (lectura) |
| n₂ | 3 × 10⁻¹⁹ | m²/W | sec. 2 |
| τ_shock Raman | 1.05 | fs | sec. 2 |
| Pérdida | 0.5 | dB/cm | sec. 2 |
| Bomba | sech, 960 nm, 250 fs FWHM, 30 kW (≈ 8.5 nJ, cálculo propio) | — | sec. 2 |
| Longitud | 4 | cm | sec. 2 |
| Ancho a −6 dB | 638–1477 nm (1.21 octavas) | nm | sec. 3, Fig. 4c |
| OWB | flanco trasero (azul) a ≈ 2 mm (nuevas componentes a ≈ 2.5 mm); flanco delantero (rojo) a ≈ 8 mm | mm | sec. 3, Fig. 4–5 |
| Estado estacionario | el espectro casi no cambia después de ≈ 3 cm; se alisa hasta 4 cm | cm | sec. 3 |
| Coherencia | \|g₁₂⁽¹⁾\| = 1 en todo el ancho a 4 cm (100 realizaciones) | — | sec. 3 |
| Barrido de λ de bomba (−10 dB) | 1000 nm: 580–1607; 1200: 711–1845; 1400: 935–2111; **1600: 1089–2363**; 1800: 1149–2901; 2000: 1265–3070; 2200: 1386–3190; 2400: 1549–3270; 2600: 1670–3344 | nm | Fig. 6b |
| Barrido de FWHM a 960 nm, 30 kW (−10 dB) | 200 fs: 559–1529; 250: 563–1521; 300: 564–1512; 350: 565–1502; 400: 567–1493 | nm | Fig. 7 |
| Barrido de P₀ | 10 → 30 kW: el ancho y la planitud mejoran con P₀ | — | Fig. 6a |
| Tolerancias | W, H₁, H₂, G ±2 %: cambio pequeño de D (≲ 10–20 ps/(nm·km)); α ±2°: cambio grande (en α = 83°, D sube a ≈ −100 en la zona plana; en 87°, el valle baja a ≈ −250) | — | Fig. 3 |

## Ecuaciones clave
Ec. (1), GNLSE (copiada de la p. 8530):
$$\left(\frac{\partial}{\partial z}+\frac{\alpha}{2}+i\sum_{m=2}^{\infty}\frac{(-i)^m\beta_m}{m!}\frac{\partial^m}{\partial t^m}\right)A=K(A)+R(A)\tag{1}$$
$$K(A)=\sum_{n=0}^{\infty}\frac{-i\gamma_n}{n!}\left(\frac{-i}{2}\right)^n\left(1-\frac{i}{\omega_0}\frac{\partial}{\partial t}\right)\left[A^*\frac{\partial^n}{\partial t^n}(A^2)\right],$$
$$R(A)=-i\gamma_R\left(1-i\tau_{{\rm shock}R}\frac{\partial}{\partial t}\right)\times\left[A\int_{-\infty}^{t}h_R(t-t')\,|A|^2\,dt'\right].$$
- $A(z,t)$ es la envolvente compleja; α, la pérdida; $\beta_m$, los coeficientes de Taylor de β(ω).
- $\gamma_n=\omega_0\,\partial^n[\gamma(\omega)/\omega]/\partial\omega^n$ es el n-ésimo coeficiente no lineal (γ dependiente de ω).
- $\gamma_R$ es el coeficiente Raman y $\tau_{{\rm shock}R}$ el tiempo de choque Raman, calculado con A_eff(ω).
- Convención de signos: es la forma de Lin, Painter y Agrawal (Opt. Express 2007) / Zhang et al. [36], con el lado no lineal con −i, es decir, **signo opuesto al de Agrawal/Dudley** ($e^{-i(\beta z-\omega t)}$). Al portarla a `seccion_v1`, revisar los signos de i.
- El artículo no da fórmula de z_WB ni del ancho máximo.

**Comprobación propia con la fórmula de la guía** (Brès 2023, ec. 13, para gaussiano, aplicada al T₀ de un sech): T₀ = 250/1.763 = 141.8 fs, $L_D=T_0^2/\beta_2=0.223$ m, $L_{NL}=1/(\gamma P_0)=20.3$ µm, N ≈ 105. Así $z_{\rm WB}\approx L_D/\sqrt{4e^{-3/2}N^2-1}\approx 2.3$ mm, que **coincide con el OWB del flanco trasero a ≈ 2 mm** que reporta el artículo (sec. 3).

## Figuras clave
- **Fig. 1**: esquema de la sección: losa H₂, dos tiras trapezoidales de alto H₁ y ancho W, slot G, ángulo α; SiO₂ eliminado debajo.
- **Fig. 2**: (a) D (de −2000 a 2000 ps/(nm·km), línea continua) y β₂ (de −4 a 4 ps²/m, línea discontinua) entre 500 y 3500 nm. D es casi plano y algo por debajo de 0 entre 600 y 2760 nm; cae fuerte por debajo de 600 nm; β₂ sube por encima de 2.7 µm. (b) γ(λ), de ≈ 4 a ≈ 0.2 W⁻¹m⁻¹. (c) Modos de 500 a 2500 nm. (d) Solapamiento del modo a 960 nm con los demás, ≥ 0.96 entre 500 y 1450 nm.
- **Fig. 3**: D(λ), de −300 a 0 ps/(nm·km), entre 700 y 3500 nm, con W, H₁, H₂ y G a ±2 % y α a ±2°. Forma de silla: hombro de ≈ −200 en ≈ 1000 nm, valle de ≈ −220 en ≈ 1500 nm y máximo de ≈ −30 en ≈ 2600 nm.
- **Fig. 4**: (a) evolución espectral, de 400 a 1600 nm, en 0–40 mm; (b) evolución temporal, de −15 a 15 ps; (c) espectros a 0.5, 1.4, 2.5, 8, 30 y 40 mm (10 dB/div).
- **Fig. 5**: espectrogramas a 0, 0.5, 1.4, 2.5, 8 y 40 mm (SPM → autoempinamiento → OWB azul → OWB rojo → espectro plano).
- **Fig. 6**: (a) evolución con 10, 20 y 30 kW; (b) espectros a 4 cm para bombas de 1000 a 2600 nm (anchos a −10 dB en la tabla).
- **Fig. 7**: espectros a 4 cm con 200–400 fs (anchos a −10 dB en la tabla).
- **Tabla 1**: comparación de SC en guías de silicio. Para Rebolledo-Salgado 2022 [25] da 6.56 kW, 50 fs, 1010–2020 nm a −20 dB. Para Fang 2020 [23] (slot ANDi, simulación), 90 kW, 100 fs, 504–4229 nm a −40 dB.

## Limitaciones y advertencias de los autores
- Solo simulación; la fabricación (suspensión con HF, tiras de 1350 nm con slot de 200 nm por EBL) no está demostrada.
- El ángulo de pared afecta notablemente a la dispersión; proponen corregirlo rediseñando los demás parámetros tras medir el ángulo real (sec. 2).
- Al alargar la guía mejora algo la planitud, pero el pulso se ensancha y pierde potencia por la dispersión y la pérdida acumuladas: hay una longitud óptima (sec. 3).
- No discuten el acoplamiento a una guía suspendida ni cómo obtener 30 kW de pico en la guía (citan láseres de estado sólido comerciales).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **¿Hay alguna geometría cercana a 400 nm de espesor?** Solo la **losa** mide 400 nm. La guía tiene en total ≈ 1750 nm de Si₃N₄ (tiras de 1350 nm sobre la losa), slot de 200 nm, revestimiento de aire y modo TM. **No es comparable** con una guía de canal de 400 nm en SiO₂ o en agua. No hay ninguna geometría de 400 nm de espesor total en el artículo.
- **Bomba.** Es **960 nm**, no 1550 nm (lo que confirma el resumen de SPIE y la sospecha de la ficha anterior). Para la banda del proyecto, el caso más cercano es la bomba a **1600 nm**, que da **1089–2363 nm a −10 dB** (Fig. 6b) en la misma guía, con 30 kW y 250 fs.
- **Potencia.** Usan 30 kW de pico (≈ 8.5 nJ), unas 10–100 veces más que lo acoplable en la guía del proyecto (∼0.3–3 kW). El ancho del proyecto será mucho menor.
- **Valores útiles como orden de magnitud para la GNLSE:** β₂ ≈ 90 ps²/km, γ = 1.64 W⁻¹m⁻¹, n₂ = 3 × 10⁻¹⁹ m²/W, 0.5 dB/cm, τ_shock,R = 1.05 fs. Resolución: ventana de 50 ps y 3000 THz (Δt = 0.33 fs). Coherencia con 100 realizaciones.
- **Validación de z_WB.** El OWB a ≈ 2 mm coincide con la fórmula de la guía (2.3 mm). Es un caso más, en SiN, que respalda el uso de $z_{\rm WB}\approx L_D/\sqrt{4e^{-3/2}N^2-1}$ como estimación, incluso aplicada a un sech.
- **Insensibilidad a la duración del pulso** (Fig. 7: el ancho a −10 dB cambia menos de 40 nm entre 200 y 400 fs): coherente con Heidt 2010, y argumento para elegir la duración del pulso por la energía disponible y no por el ancho.
- **Confirma la guía**: "638–1477 nm a −6 dB, con 250 fs y 30 kW de pico" es correcto y los identificadores (32(6), 8527; DOI 10.1364/OE.509430) son el mismo artículo. **Matiz** que la guía no dice: es una guía suspendida de ≈ 1.75 µm de alto con slot, en modo TM, bombeada a 960 nm.
- **Raman en Si₃N₄:** a diferencia de Porcel 2017 (sin Raman), Ren lo incluye con la respuesta del a-SiNx:H [46]. Sirve de referencia si se quiere activar el Raman en `seccion_v1`.

## Frases textuales útiles
- (Sec. 2) "with the dispersion coefficient β2 lower than 0.22 ps2/m over a 2160-nm-wide range from 600 nm to 2760 nm".
- (Sec. 2) "the nonlinear coefficient γ and the dispersion coefficient β2 at the pump wavelength are 1.64 /m/W and 0.09 ps2/m, respectively."
- (Sec. 3) "with blue-shifted and red-shifted spectral components due to optical wave breaking (OWB) at near 2 mm and 8 mm, respectively."
- (Sec. 3) "At a propagation distance of 4 cm, the generated SC is perfectly coherent over the entire bandwidth."

## Referencias que vale la pena seguir
- [44] Y. Guo, Z. Jafari, A. M. Agarwal et al., Opt. Lett. 41, 4939 (2016): guías bicapa con dispersión aplanada (cuatro ZDW); origen del método.
- [23] Y. Fang, C. Bao, Z. Wang et al., J. Lightwave Technol. 38, 3431 (2020): SC de tres octavas en slot de Si₃N₄ ANDi.
- [25] I. Rebolledo-Salgado et al., Opt. Express 30, 8641 (2022): SC ANDi experimental en Si₃N₄.
- [36] L. Zhang, A. M. Agarwal, L. C. Kimerling, J. Michel, Nanophotonics 3, 247 (2014): forma de la GNLSE usada.
- [45] C. J. Krückel et al., Opt. Express 25, 15370 (2017): n₂ = 3 × 10⁻¹⁹ m²/W.
- [46] Y. Wang et al., J. Non-Cryst. Solids 291, 107 (2001): Raman del a-SiNx:H.
- [48] A. M. Heidt et al., Opt. Express 19, 3775 (2011): SC coherente en PCF ANDi (OWB y FWM).
- [49] L. E. Hooper et al., Opt. Express 19, 4902 (2011): SC coherente en PCF ANDi.
- [18] C. Lafforgue et al., Photon. Res. 8, 352 (2020): SC en SiN rico en N en plataforma industrial de 300 mm.
