---
titulo: "Supercontinuum in integrated photonics: generation, applications, challenges, and perspectives"
autores: "Brès, C.-S.; Della Torre, A.; Grassani, D.; Brasch, V.; Grillet, C.; Monat, C.; et al."
anio: 2023
revista: "Nanophotonics 12(7), 1199–1244"
doi: "10.1515/nanoph-2022-0749"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10031268/fullTextXML (PMC10031268, texto completo OA)"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [revisión, supercontinuo integrado, GNLSE, ANDi, wave breaking, L_WB, coherencia g12, figura de mérito, tablas por plataforma, SiN, Si]
relevancia_proyecto: alta
---

# Brès 2023: revisión del SC integrado, con teoría (GNLSE, L_WB, g₁₂), FOM y tablas por plataforma

## Resumen (3–5 líneas)
Revisión extensa del SC en chip. La teoría va de la NLSE/GNLSE, γ y A_eff a los regímenes anómalo (N, L_fiss, ondas dispersivas) y normal (SPM, OWB, ec. 13 de L_WB), y la coherencia (ec. 12). Define una figura de mérito FOM = Δν/(L·P_P) y resume en tablas los resultados por plataforma: Si, SiN, SiGe/Ge, AlGaAs, AlN, InGaP, ChG, LNOI y SiC. Remarca que el Si₃N₄, a diferencia del Si, funciona bien también en ANDi, pero que la ANDi exige GVD baja y plana, y guías largas y de baja pérdida. Cierra con aplicaciones y perspectivas: fuente de bombeo integrada y definición no unívoca del ancho de banda.

## Pregunta y contexto
Sirve de puente entre la teoría de fibras (Dudley 2006) y el chip: qué cambia en guías de alto γ, que toleran mucho más |β₂|, tienen L_D, L_NL y L_fiss milimétricas y permiten bombear lejos de la ZDW. También compara las plataformas en igualdad de condiciones.

## Plataforma / dispositivo
Revisión, sin dispositivo propio. Tabla 1 de materiales, con n y n₂ a 1.55 µm:

| Material | Transparencia (µm) | E_g | n | n₂ (cm²/W) |
|---|---|---|---|---|
| SiO₂ | 0.13–3.5 | 9 eV | 1.46 | ∼2.7 × 10⁻¹⁶ |
| Hydex | 0.13–3.5 | 9 eV | 1.7 | ∼1.1 × 10⁻¹⁵ |
| Si | 1.1–9 | 1.12 eV | 3.48 | ∼6 × 10⁻¹⁴ |
| **Si₃N₄** | **0.35–7** | **5 eV** | **2** | **∼2.4 × 10⁻¹⁵** (= 2.4 × 10⁻¹⁹ m²/W) |
| AlN | 0.2–>5.5 | 6.2 eV | 2.21 (o), 2.26 (e) | ∼2.3 × 10⁻¹⁵ |
| LNOI | 0.35–5 | ∼4 | 2.21 (o), 2.13 (e) | ∼1.8 × 10⁻¹⁵ |
| Ta₂O₅ | 0.3–8 | 3.8 eV | 2.05 | ∼2 × 10⁻¹⁴ |
| TeO₂ | 0.4–5 | 3.8 eV | 2.1 | ∼1.3 × 10⁻¹⁴ |
| AlGaAs | 0.574/0.872–>6.5 | 1.42–2.16 eV | 2.86–3.5 | ∼10⁻¹³ |

(La transparencia se define como la banda con absorción < 2 dB/cm.)

## Métodos
Revisión bibliográfica. Para ilustrar, incluye simulaciones de la GNLSE (Fig. 3: SiN pumped at 5 kW; Fig. 5: SiGe ANDi con 200 fs y 3.1 kW).

## Resultados principales
**Tabla 4: SC en guías de SiN.** Las columnas son: plataforma y ref.; ancho × alto y longitud; λ_bomba; γ; α; pérdida de acoplamiento; P_PC en W (P_AC en mW); ancho de banda; año. La unidad de γ figura impresa como "(mW)⁻¹", pero es W⁻¹m⁻¹.

| Plataforma [ref.] | w × h, L | λ_p (nm) | γ | α (dB/cm) | Acopl. | P_PC (W) (P_AC mW) | Banda | Año |
|---|---|---|---|---|---|---|---|---|
| Si₃N₄ [76, Halir] | 1.1 × 0.72 µm, 43 mm | 1335 | 1.2 | 0.2 | 8.3 dB/faceta | 900 (14.4) | 0.625–2.025 µm | 2012 |
| Si₃N₄ [77] | 0.5 × 0.3 µm, 10 mm | 795 | 7 | 11 (a 0.6 µm) | 8.5 dB/faceta | 974 (7) | 0.488–0.978 µm | 2015 |
| Si₃N₄ [78] | 0.9 × 0.69 µm, 7.5 mm | 1060 | 3.25 | 0.7 | N.A. | 391 (37) | 0.6–1.7 µm | 2015 |
| Si₃N₄ [79, Porcel] | 1 × 0.9 µm, 6 mm | 1560 | 1 | 0.5 | 5.4 dB/faceta | 11 000 (52) | 0.526–2.584 µm | 2017 |
| Si₃N₄ [80, Tagkoudi] | 2 × 0.75 µm, 55 mm | 2100 | 0.74 | 0.5 | 6 dB (TE), 11 dB (TM) | 12 000 (25) TE; 4500 (9) TM | 0.54–2.67 µm (TE); 1.65–2.3 µm (TM, ANDi) | 2021 |
| **Si₃N₄ [81, Rebolledo-Salgado]** | **2.7 × 0.69 µm, 200 mm** | **1560** | **0.7** | **0.029** | **8 dB/faceta** | **6560 (82)** | **1.010–2.020 µm (ANDi)** | **2022** |
| Si₃N₄ [56, Guo] | 1.1 × 2.3 µm, 5 mm | 1550 | N.A. | 0.2 | 3 dB/faceta | 2200 (20) | 0.55–4.0 µm | 2018 |
| Si₃N₄ [82] | 1.175 × 2.29 µm, 5 mm | 2090 | 0.37 | 0.2 | 5.5 dB/faceta | 6800 (13.6) | 0.5–4.0 µm | 2019 |
| SiN rico en Si [83] | 1.65 × 0.7 µm, 10 mm | 1555 | 5.7 | 1.35 | 6.5 dB/faceta | 1000 (9) | 0.82–2.25 µm | 2016 |
| SiN deuterado [84] | 2.7 × 0.86 µm, 3.9 mm | 1560 | N.A. | 0.31 | 1 dB/faceta | 17 000 (140) | 0.7–2.2 µm | 2018 |
| SiN rico en N [85] | 0.7 × 0.6 µm, 3 mm | 1200 | 1 | 0.4 | 7 dB/faceta | 3800 (0.5) | 0.40–1.6 µm | 2020 |

Nota: Rebolledo-Salgado reporta 2.09 dB/m, es decir 0.0209 dB/cm. El valor 0.029 de la tabla parece una errata.

**Tabla 3: SC en Si**, con algunas filas.

| Plataforma | w × h, L | λ_p (nm) | γ | α | P_PC (W) | Banda |
|---|---|---|---|---|---|---|
| SOI [64] | 0.9 × 0.22 µm, 20 mm | 2120 | 150 | 2.5 | 12.7 | 1.525–2.524 µm |
| SOI [65] | 1.21 × 0.32 µm, 20 mm | 2500 | 58.5 | N.A. | 15 | 1.51–3.67 µm |
| SOI [57] | 0.92 × 0.315 µm, 5 mm | 1950 | 142 | 1.5 | 360 | 1.06–2.4 µm |

En el NIR (1.5 µm), el Si está limitado por la TPA.

**Tabla 2: FOM = Δν/(L·P_P^in)** en THz/(cm·kW).

| Plataforma | λ_p (nm) | FOM |
|---|---|---|
| SiO₂ PCF [51] | 1064 | 3.49 × 10⁻² |
| PCF de vidrio HMO [52] | 1580 | 6.6 × 10⁻² |
| ZBLAN [53] | 1553 | 1.1 × 10⁻¹ |
| Nanohilo de ChG [54] | 2874 | 1.29 |
| Hydex [55] | 1290 | 8.16 × 10⁻¹ |
| **SiN [56]** | **1550** | **1.13 × 10²** |
| Si [57] | 1950 | 4.39 × 10² |
| Si [58] | 3060 | 1.39 × 10² |
| SiGe [59] | 8500 | 3.84 |
| Ge [25] | 4600 | 2.1 |
| ChG [60] | 4184 | 3.56 |
| AlN [61] | 780 | 59.9 |
| AlN [33] | 1560 | 87.1 |
| AlGaAs [28] | 1555 | 3.15 × 10² |
| InGaP [38] | 1550 | 1.55 × 10² |
| LNOI [62] | 1550 | 91.3 |

**Otros datos del texto:**
- Para mantener la coherencia en régimen anómalo, $L_{MI}\sim16L_{NL}$, de modo que N < 16 da alta coherencia (Sec. 2.1, según [12]).
- Las Figs. 20–21 comparan las octavas en chip en el plano P₀ frente a τ y muestran que hace falta γ alto para bajar los requisitos de bombeo.
- El ancho de banda se define a −30 dB casi siempre, pero también a −20 o −40 dB, o como la región sobre el piso de ruido (Sec. 8).
- En SiN, ANDi: [80] obtuvo poco ensanchamiento por la GVD alta en la bomba; [81] usó GVD baja y plana, γ < 1 W⁻¹m⁻¹ y pérdida < 3 dB/m en 20 cm, y obtuvo una octava ANDi (Sec. 3.2).

## Ecuaciones clave
Convención: $E = {\rm Re}\{A(z,t)F(x,y)e^{-i\omega_0t+i\beta z}\}$ (ec. 2).
- **(3)** Ecuación de envolvente con χ⁽²⁾ y χ⁽³⁾: $\partial_zA - \sum_{n\ge1}\frac{i^{n+1}}{n!}\beta_n\partial_t^nA + \frac{\alpha}{2}A = \frac{i\omega_0\iint P_{NL}F^*dxdy}{2n_0c\epsilon_0\iint|F|^2dxdy}$
- **(4)** NLSE: $\dfrac{\partial A}{\partial z} - \sum_{n\ge2}\dfrac{i^{n+1}}{n!}\beta_n\dfrac{\partial^nA}{\partial t^n} + \dfrac{\alpha}{2}A = i\gamma|A|^2A$
- **(5)** $\gamma = \dfrac{3\chi^{(3)}\omega_0}{8n_0c}\dfrac{\iint|F|^4}{\iint|F|^2}$, que con la normalización a potencia equivale a γ = ω₀n₂/(cA_eff), con $n_2 = \dfrac{3\chi^{(3)}}{4\epsilon_0cn_0^2}$.
- **(6)** $A_{\rm eff} = \dfrac{\left(\iint|F|^2dxdy\right)^2}{\iint|F|^4dxdy}$
- **(7)** GNLSE con Raman y choque: $\partial_zA - \sum_{n\ge2}\frac{i^{n+1}}{n!}\beta_n\partial_t^nA + \frac\alpha2A = i\gamma\left(1+\frac{i}{\omega_0}\partial_t\right)\left[A\int R(t')|A(z,t-t')|^2dt'\right]$, con $R(t) = (1-f_r)\delta(t) + f_rh_r(t)$.
- Escalas: $L_D = T_0^2/|\beta_2|$, con T₀ la semianchura a 1/e de la intensidad de un gaussiano; $L_{NL} = 1/(\gamma P_0)$; $D = -\frac{2\pi c}{\lambda^2}\beta_2$.
- **(8)** $N^2 = \dfrac{L_D}{L_{NL}} = \dfrac{\gamma P_0T_0^2}{|\beta_2|}$
- **(9)** $L_{\rm fiss} = \sqrt{L_DL_{NL}} = \dfrac{L_D}{N} = \dfrac{T_0}{\sqrt{\gamma P_0|\beta_2|}}$
- **(12)** Coherencia: $g_{12}^{(1)}(\lambda) = \dfrac{\langle E_1^*(\lambda)E_2(\lambda)\rangle}{\sqrt{\langle|E_1(\lambda)|^2\rangle\langle|E_2(\lambda)|^2\rangle}}$, con el promedio de ensamble sobre envolventes espectrales independientes con distinto ruido.
- **(13)** Distancia de wave breaking (verificada en el MathML: la raíz cuadrada está en el denominador):
$$L_{\rm WB} = \frac{L_D}{\sqrt{4N^2\exp(-3/2)-1}}$$
  Coincide con la fórmula de la guía, $z_{\rm WB}\approx L_D/\sqrt{4e^{-3/2}N^2-1}$. Se cita a Finot (ref. [13] de la revisión) en el contexto de un pulso inicial sin chirp y con L_D definido con T₀ gaussiano.
- **(14)** $\mathrm{FOM} = \dfrac{\Delta\nu}{L\,P_P}$ [THz/(cm·kW)]

## Figuras clave
- **Fig. 2**: β₂ del modo TE fundamental de SiN de 1.7 × 0.87 µm y del modo TM de 1.0 × 2.09 y 1.15 × 2.17 µm, junto con la GVD material del Si₃N₄ (discontinua, normal en el NIR).
- **Fig. 3–4**: SC anómalo simulado en SiN a 5 kW, con ODs y evolución temporal.
- **Fig. 5**: ANDi en SiGe/Si (TM, 4.15 µm, 200 fs, 3.1 kW): espectro plano, chirp casi lineal y pulso íntegro.
- **Fig. 6**: Δν frente a L·P_P, con líneas de FOM constante de 0.1 a 1000.
- **Fig. 10**: SC en SiN: (a, b) Porcel; (c, d) Tagkoudi TE/TM; (e, f) Rebolledo-Salgado, GVD de 2700 × 690 nm y espectros por energía; (g, h) SC hacia el MIR.
- **Fig. 20**: P₀ frente a τ de las octavas en chip; el tamaño del punto representa γ.
- **Fig. 21**: comparación de anchos de banda, coherencia (sin trama) y P_PC.

## Limitaciones y advertencias de los autores
- Los datos de las tablas a veces son "inferred/calculated" por los autores, no copiados del original.
- El ancho de banda no tiene una definición común (−20, −30 o −40 dB).
- Consideran coherente un SC si se midió o si "no decoherence mechanism is involved in the SCG process, like in the ANDi regime".
- El ANDi da espectros más estrechos y "typically requires larger peak power".

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Verificación de z_WB**: la ec. (13) confirma la fórmula de la guía, con la misma constante 4e^{−3/2} y la raíz. **Advertencia**: está definida para un gaussiano, con T₀ la semianchura a 1/e de la intensidad, y la guía la aplica con T₀ de un sech² (T_FWHM/1.763). Para un sech² la constante cambia; es solo una estimación de orden. Hay que indicarlo en la tabla de la guía o usar un gaussiano en esa tabla.
- **Confirma la afirmación de la guía** de que el Si₃N₄ rinde bien en ANDi (Sec. 3.2), con [80] y [81] como únicos ejemplos ANDi en Si₃N₄ estequiométrico. Ninguno es de 400 nm: 0.75 µm sin cladding en TM, y 0.69 µm.
- La ec. (12) y su redacción sirven para definir |g₁₂| en el paso 6. La FOM (ec. 14) sirve para comparar el resultado del proyecto con la Tabla 2.
- Valores para la GNLSE: la forma (7) con f_r = 0 en SiN coincide con la de la guía (convención $e^{-i\omega_0t}$, $(1+\frac{i}{\omega_0}\partial_t)$).
- **Errata de la tabla** que no conviene propagar: α de [81] es 0.029 dB/cm en Brès, pero 0.0209 dB/cm en el original.

## Frases textuales útiles
- "Si3N4 also shows excellent performance in terms of ANDi SCG, a less studied approach in waveguides since a low and flat all-normal dispersion at telecom wavelengths is typically more challenging to achieve in integrated designs" (Sec. 3.2).
- "as the propagation loss with such fabrication method is extremely small (less than 3 dB/m), long waveguides can be leveraged to compensate for this low nonlinearity. This however imposes even more constraints on the value of GVD" (Sec. 3.2).
- "the spectral broadening of the resulting SCG tends to be significantly narrower though, and typically requires larger peak power than that needed in the anomalous dispersion regime" (Sec. 2.2).
- "Most often, the −30 dB level is considered, but it is not unusual to define it at the −20 or −40 dB level" (Sec. 8).

## Referencias que vale la pena seguir
- [13] C. Finot et al., JOSA B 25, 1938 (2008): wave breaking y L_WB.
- [14] Coherencia en ANDi (Hooper o Heidt; ver la lista del artículo).
- [12] Dudley y Coen (2002): L_MI ∼ 16 L_NL.
- [80] E. Tagkoudi, C. G. Amiot, G. Genty, C.-S. Brès, Opt. Express 29, 21348 (2021): ANDi TM en Si₃N₄ sin cladding (OA en infoscience.epfl.ch).
- [81] Rebolledo-Salgado et al., Opt. Express 30, 8641 (2022).
- [79] Porcel et al., Opt. Express 25, 1542 (2017).
- [56] H. Guo et al., Nat. Photonics 12, 330 (2018).
- [84] Chiles et al., deuterated SiN, Opt. Lett. (2018).
