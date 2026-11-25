---
titulo: "Nonlinear optical phenomena in silicon waveguides: modeling and applications"
autores: "Lin, Q.; Painter, O. J.; Agrawal, G. P."
anio: 2007
revista: "Opt. Express 15, 16604–16644"
doi: "10.1364/OE.15.016604"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://sites.rochester.edu/agrawal/wp-content/uploads/2019/08/paper_2007_11.pdf (PDF del editor alojado por el autor; también en Caltech: https://authors.library.caltech.edu/9442)"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [silicio, chi3, anisotropía rho, TPA, portadores libres, FCA, FCI, Raman, GNLSE]
relevancia_proyecto: media
---

# Lin, Painter & Agrawal 2007: teoría unificada y constantes del Si (Kerr, TPA, portadores, Raman)

## Resumen (3–5 líneas)
Es una revisión teórica que deduce, desde Maxwell, una ecuación de propagación general para guías de Si en el dominio de la frecuencia (Ec. 27) y en el del tiempo (Ec. 37). Incluye el χ⁽³⁾ electrónico anisótropo (simetría m3m), el Raman de un fonón óptico, la TPA y los portadores libres (FCA y FCI, modelo de Drude y fórmulas empíricas de Soref). Después la aplica a SPM, solitones, SC, Raman, XPM y FWM. Da los valores de referencia del Si a 1550 nm: σ_a = 1.45×10⁻¹⁷ cm², ς = −5.3×10⁻²¹ cm³, Ω_R/2π = 15.6 THz, Γ_R/π ≈ 105 GHz y ρ ≈ 1.27.

## Pregunta y contexto
Los efectos no lineales en guías SOI (Kerr, TPA, portadores y Raman) se modelaban por separado. Se busca un marco unificado que también sirva para la guía (modo, área efectiva, solapes).

## Plataforma / dispositivo
Teórico, con guías SOI como ejemplo:
- Fig. 2: β₂ de guías de 400 nm de alto y W = 0.6–1.75 µm (FEMLAB/COMSOL). Con 0.6 × 0.4 µm², la ZDW está en 1328 nm y β₂ ≈ −1.52 ps²/m a 1550 nm. Con W = 1.0 µm, la ZDW está en 1577 nm. Con W = 1.75 µm, la ZDW está en 2322 nm y β₂ = +0.59 ps²/m a 1550 nm.
- Guía SOI con cladding de aire de 600 × 300 nm²: n_i = 2.76 (TE) y 2.32 (TM) a 1.55 µm, frente a n₀ = 3.48. El efecto de los portadores se refuerza un 26 % y un 50 %, respectivamente.

## Métodos
- Analítico: P⁽³⁾ en frecuencia (Ec. 1). Separación χ⁽³⁾ = χᵉ + χᴿ. Ansatz E = F(x,y)A(z,ω) con SVEA (Ecs. 21–26). Promedios modales de portadores (Ecs. 31–36).
- Ecuación temporal con choque ξ (Ecs. 37–46). Análisis de escalas: r_a, que compara FCA con TPA (Ec. 52), y comparación entre FCI y Kerr (Ec. 53).
- Lo numérico (FEM para β₂ y simulaciones de propagación) es ilustrativo.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Frecuencia del fonón Raman Ω_R/2π | 15.6 | THz | Sec. 2.1, tras la Ec. (2) |
| Ancho Raman (FWHM) Γ_R/π | ≈ 105 (vida media del fonón ≈ 3 ps) | GHz | Sec. 2.1, Ec. (3) |
| Tiempos Raman τ₁ ≈ 1/Ω_R y τ₂ = 1/Γ_R | ≈ 10 fs y ≈ 3 ps | — | Sec. 2.4, Ec. (41) |
| Ganancia Raman g_R a 1.55 µm | 4.3–76 (rango experimental) | cm/GW | Sec. 2.4 |
| Dependencia térmica | Ω_R/2π baja ~40 GHz y Γ_R/π sube ~10 GHz por +50 °C | — | Sec. 2.1 |
| Raman de 2.º orden | picos en ~29 THz (2 TO) y ~9 THz (2 TA), más de 50 y 200 veces más débiles | — | Sec. 2.1 |
| Anisotropía ρ ≡ **3**χ₁₁₂₂/χ₁₁₁₁ | ≈ 1.27 en telecom, con parte imaginaria despreciable | — | Ec. (7), Sec. 2.1 |
| NFOM n₂/(λβ_T) del Si a 1.55 µm | ≈ 0.3 | — | Sec. 2.1 |
| Sección eficaz de FCA σ_a | 1.45×10⁻¹⁷ (ω_r/ω)², es decir 1.45×10⁻²¹ m² a 1550 nm | cm² | Ec. (20) |
| Coeficiente de FCI σ_n = ς(ω_r/ω)² | ς ≈ −5.3×10⁻²¹ cm³ = −5.3×10⁻²⁷ m³ (suponiendo que los huecos contribuyen 5 veces más que los electrones) | cm³ | Ec. (20) |
| Fórmulas empíricas a 1550 nm | n_f = −(8.8×10⁻⁴N_e + 8.5N_h^0.8)×10⁻¹⁸; α_f = (8.5N_e + 6.0N_h)×10⁻¹⁸ cm⁻¹, con N en cm⁻³ | — | Ecs. (18)–(19) |
| Vida media efectiva de los portadores en SOI | de sub-ns a decenas de ns | — | Sec. 2.3 |
| Índice del Si | n₀ = 3.48 | — | Sec. 2.3 y 3.1 |
| Criterio FCA ≪ TPA | E_p/ā ≪ 25 mJ/cm²; por ejemplo E_p ≪ 125 pJ con ā = 0.5 µm² | — | Ec. (52) |
| Refuerzo del Kerr en TE por anisotropía (guía en [0 1̄ 1]) | ≈ 14 %, factor (1+ρ)/2 | — | Ecs. (44)–(45) |

## Ecuaciones clave
Convención: B(ω) = ∫B(t)e^{iωt}dt, es decir, dependencia temporal e^{−iωt}.

χ⁽³⁾ electrónico del Si (m3m, degenerado, ħω ≪ E_g), Ec. (7):
$$\chi^e_{ijkl}=\chi^e_{1111}\Big[\frac{\rho}{3}(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})+(1-\rho)\delta_{ijkl}\Big],\qquad \rho\equiv\frac{3\chi^e_{1122}}{\chi^e_{1111}}$$

Kerr y TPA a partir de χ₁₁₁₁, Ec. (8):
$$\frac{\omega}{c}n_2+\frac{i}{2}\beta_T=\frac{3\omega}{4\varepsilon_0c^2n_0^2}\chi^e_{1111}(-\omega;\omega,-\omega,\omega)$$

Respuesta Raman, Ecs. (3) y (41):
$$H_R(\Omega)=\frac{\Omega_R^2}{\Omega_R^2-\Omega^2-2i\Gamma_R\Omega},\qquad h_R(t)=\Omega_R^2\tau_1e^{-t/\tau_2}\sin(t/\tau_1)$$

Portadores, Ecs. (16)–(17) (Drude) y (20):
$$n_f=\sigma_nN,\quad \alpha_f=\sigma_aN,\quad \sigma_a=1.45\times10^{-17}\Big(\frac{\omega_r}{\omega}\Big)^2\ {\rm cm^2},\quad \sigma_n=\varsigma\Big(\frac{\omega_r}{\omega}\Big)^2,\ \varsigma\approx-5.3\times10^{-21}\ {\rm cm^3}$$

Perturbación de β por los portadores, Ec. (33):
$$\beta^f_i=\frac{n_0}{n_i}\Big[\frac{\omega}{c}n_f+\frac{i}{2}\alpha_f\Big]$$

Parámetro no lineal y área efectiva, Ecs. (28)–(30):
$$\gamma_{ijkl}=\frac{3\omega_i\eta_{ijkl}}{4\varepsilon_0c^2\bar a(n_in_jn_kn_l)^{1/2}}\chi^{(3)}_{ijkl},\qquad a_v=\frac{(\int|F_v|^2dxdy)^2}{\int|F_v|^4dxdy}$$

Ecuación temporal, Ec. (37):
$$\frac{\partial A_i}{\partial z}=\sum_{m\ge0}\frac{i^{m+1}\beta_{im}}{m!}\frac{\partial^mA_i}{\partial t^m}+i\beta^f_i(\omega_0,\bar N)A_i+i\Big(1+i\xi\frac{\partial}{\partial t}\Big)P^{NL}_i$$
con $P^{NL}_i=A_j\int R^{(3)}_{ijkl}(t-\tau)A_k^*A_l\,d\tau$ (Ec. 38),
$$R^{(3)}_{ijkl}(\tau)=\gamma_e\delta(\tau)\Big[\frac\rho3(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})+(1-\rho)\delta_{ijkl}\Big]+\gamma_Rh_R(\tau)(\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}-2\delta_{ijkl})\quad(39)$$
$\gamma_e=\gamma_0+\tfrac i2\beta_T'$ (Ec. 40), con $\gamma_0=\omega_0n_2/(c\bar a)$, $\beta_T'=\beta_T/\bar a$ y $\gamma_R=g_R\Gamma_R/(\bar a\Omega_R)$.

Choque, Ec. (46): $\xi=\frac1{\omega_0}+\frac1{\chi_e}\frac{d\chi_e}{d\omega}-\frac1{\bar a}\frac{d\bar a}{d\omega}$. En Si a 1.55 µm domina el segundo término (la dispersión de n₂).

Portadores, Ecs. (36) y (48):
$$\frac{\partial\bar N}{\partial t}=\bar G-\frac{\bar N}{\tau_0},\qquad \bar G=\frac{\beta_T|A|^4}{2\hbar\omega_0\bar a^2}$$

## Figuras clave
- **Fig. 1:** rotación de ejes para una guía a lo largo de [0 1̄ 1].
- **Fig. 2:** β₂ (ps²/m) frente a λ para W = 0.6–1.75 µm y H = 400 nm, en TE y TM, junto al Si en volumen (normal por encima de 1.2 µm).
- El resto de figuras (SPM, solitones, Raman, FWM) no se revisó en detalle.

## Limitaciones y advertencias de los autores
- El modelo de portadores vale para escalas mayores de ~50 fs (portadores termalizados).
- No se incluye el cambio de masa efectiva por no parabolicidad.
- La anisotropía de la TPA es una discrepancia abierta entre medidas ópticas y de fotocorriente.
- ξ ≪ 1 salvo en el ensanchamiento extremo (SC).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Solo para el **contraste con Si**. Para una GNLSE de Si a 1550 nm: σ_a = 1.45×10⁻²¹ m², FCI con ς = −5.3×10⁻²⁷ m³, ρ ≈ 1.27, Raman con Ω_R/2π = 15.6 THz y Γ_R/π = 105 GHz (τ₁ ≈ 10 fs, τ₂ ≈ 3 ps), n₀ = 3.48.
- **Lo que no confirma de la guía y de los informes** (lista de verificación del encargo):
  1. **ρ:** el artículo define **ρ ≡ 3χ₁₁₂₂/χ₁₁₁₁ ≈ 1.27**, no "2χ₁₁₂₂/χ₁₁₁₁". El valor 1.27 se confirma; el factor de la definición, no.
  2. **σ_FCA = 1.45×10⁻²¹ m² (∝ λ²):** confirmado (Ec. 20).
  3. **k_c = 1.35×10⁻²⁷ m³ y μ ≈ 7.5:** **no aparecen en Lin 2007**. Lin usa la FCI σ_n = ς(ω_r/ω)² con **ς ≈ −5.3×10⁻²⁷ m³**. Con su σ_a, eso da un μ equivalente = 2k₀|ς|/σ_a ≈ 30, no 7.5. El juego k_c = 1.35×10⁻²⁷ m³ (μ = 2k₀k_c/σ ≈ 7.5) viene de otra fuente, probablemente Yin & Agrawal, Opt. Lett. 32, 2031 (2007), que no se verificó aquí. Hay que recitarlo o cambiar el valor.
  4. **f_R ≈ 0.043:** **no aparece**. Lin da γ_R = g_RΓ_R/(āΩ_R) y dice que γ_R es "only a few percent of γ₀", pero no da un f_R numérico.
  5. **g_R ≈ 10–20 cm/GW:** Lin da el rango 4.3–76 cm/GW.
  6. **Ω_R/2π = 15.6 THz, Γ_R/π ≈ 105 GHz, τ₂ ≈ 3 ps:** confirmados. τ₁ ≈ 10 fs ("≈ 10.2 fs" en el informe es compatible).
  7. **n(Si) ≈ 3.476 y dn/dT ≈ 1.8×10⁻⁴ K⁻¹:** Lin usa n₀ = 3.48 y no da dn/dT.
- No se encontró en Lin un término de 3PA (γ₃) en la Ec. (37). La forma de la GNLSE de Si que transcriben los informes, con γ₃, no es la de este artículo.

## Frases textuales útiles
- "The measured value of ρ is close to 1.27 in the telecom band, with a negligible imaginary part" (Sec. 2.1).
- "we assume that the hole contribution to FCI is 5 times that of electrons, and use ς ≈ −5.3×10−21 (in units of cm3)" (Sec. 2.2).
- "the magnitude of γR is only a few percent of γ0 and is negligible unless the pulse spectrum falls within the Raman gain bandwidth" (Sec. 2.4).
- "This NFOM is quite small for silicon (only about 0.3) in the 1.55-μm spectral region" (Sec. 2.1).

## Referencias que vale la pena seguir
- R. A. Soref & B. R. Bennett, IEEE J. Quantum Electron. 23, 123 (1987). Las fórmulas empíricas de portadores, su ref. [81].
- J. Zhang, Q. Lin, G. Piredda, R. W. Boyd, G. P. Agrawal, P. M. Fauchet, Appl. Phys. Lett. 90, 071113 (2007). Medida de ρ, su ref. [87].
- T. R. Hart, R. L. Aggarwal, B. Lax, Phys. Rev. B 1, 638 (1970). Raman del Si frente a T, su ref. [109].
- L. Yin & G. P. Agrawal, Opt. Lett. 32, 2031 (2007). Probable origen de k_c = 1.35×10⁻²⁷ m³ (no verificado).
