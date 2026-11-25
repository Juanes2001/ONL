---
titulo: "A full vectorial model for pulse propagation in emerging waveguides with subwavelength structures part I: Kerr nonlinearity"
autores: "Afshar V., S.; Monro, T. M."
anio: 2009
revista: "Opt. Express 17, 2298–2318"
doi: "10.1364/OE.17.002298"
arxiv: "0812.1824"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/0812.1824"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [gamma vectorial, A_eff, Poynting, E_z, alto contraste, GNLSE, nanohilo]
relevancia_proyecto: alta
---

# Afshar & Monro 2009: la γ vectorial incluye E_z y normaliza con el flujo de Poynting

## Resumen (3–5 líneas)
Los autores deducen una ecuación de propagación no lineal vectorial (VNSE) a partir de las ecuaciones de Maxwell, con una expansión modal completa (teorema recíproco). De ella salen definiciones generalizadas de γ, de A_eff y de la ortogonalidad modal, que incluyen la componente longitudinal E_z y un índice n(x,y) y un n₂(x,y) inhomogéneos. En guías de alto contraste y núcleo sublongitud de onda, la γ vectorial (γ_V) supera a la escalar de Agrawal (γ_A) hasta en un factor ~2. Por ejemplo, en un nanohilo de Si de D = 0.19 µm en sílice a 800 nm.

## Pregunta y contexto
La NLSE estándar usa la ecuación de Helmholtz escalar (guiado débil, modo transversal y sección homogénea). Esto falla en guías "emergentes" de alto contraste, inhomogéneas y con detalles sublongitud de onda, donde E_z no es despreciable y el campo se refuerza en las interfaces.

## Plataforma / dispositivo
Teórico. En la sec. 3 se aplica a varillas de índice escalonado (nanohilos):
- sílice, n = 1.45, n₂ = 2.6×10⁻²⁰ m²/W, en aire;
- vidrio de bismuto, n = 2.05, n₂ = 3.2×10⁻¹⁹ m²/W, en aire;
- silicio, n = 3.45, n₂ = 4.5×10⁻¹⁸ m²/W, con cladding de sílice (n = 1.45).

Longitud de onda λ = 800 nm en la Fig. 1. Los mapas de campo de la Fig. 3 son a 1550 nm.

## Métodos
- Analítico: Maxwell en frecuencia, Ecs. (1)–(5). Perturbación respecto a los modos no perturbados en ω₀. Expansión en modos hacia adelante; se desprecian los modos hacia atrás y los de radiación. Teorema recíproco, Ec. (14), que lleva a la ecuación acoplada (15).
- Taylor de la dispersión, Ecs. (18)–(22), y paso al dominio del tiempo, Ec. (23), con τ_shock = i/ω₀.
- Kerr instantáneo: P⁽³⁾ = (3/4)ε₀χ⁽³⁾⋮EEE*, Ec. (24). En material isótropo con χ_xyxy ≈ χ_xyyx queda la Ec. (28). Para Si (m3m) el factor es ρ y se desprecia el término anisótropo, Ec. (30).
- Numérico: los modos se calculan con métodos de elementos finitos o multipolares (no detallan el solver). Sin Raman: se deja para trabajos futuros.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| γ_V/γ_A en un nanohilo de Si en sílice, D = 0.19 µm, λ = 800 nm | ≈ 2 | — | Sec. 3, Fig. 1c |
| Diferencia máxima entre γ_V y γ_F (Foster) en Si | 40 % en D = 0.15 µm; 14 % entre los máximos | — | Sec. 3, Fig. 1 |
| γ en Si (Fig. 1c) | hasta ~1200 | W⁻¹m⁻¹ | Fig. 1c, eje y |
| γ en bismuto (Fig. 1b) | hasta ~30 | W⁻¹m⁻¹ | Fig. 1b |
| γ en sílice (Fig. 1a) | hasta ~0.8 | W⁻¹m⁻¹ | Fig. 1a |
| Transversalidad T = 1 − ∫|e_z|²/∫|e|² | baja a 60–70 % en núcleos pequeños de alto índice | % | Fig. 2 |
| E_z en bismuto, D = 0.4 µm frente a 1.8 µm (1550 nm) | un orden de magnitud mayor | — | Fig. 3 |
| ρ del Si en telecom (citado de Lin 2007) | ≈ 1.27, con ρ ≡ 3χ_xxyy/χ_xxxx | — | Sec. 2, tras la Ec. (29) |

## Ecuaciones clave
Convención: F(r,t) = (1/2π)∫F̃(r,ω)e^{−iωt}dω, Ec. (3). Los campos van como e^{i(βz−ωt)}.

Normalización modal, Ec. (8):
$$\int \mathbf e_\mu\times\mathbf h_\nu^*\cdot\hat z\,dA = N_\mu\delta_{\mu\nu},\qquad N_\mu=\tfrac12\Big|\int \mathbf e_\mu\times\mathbf h_\mu^*\cdot\hat z\,dA\Big|$$

Polarización Kerr en material isótropo (χ_xyxy ≈ χ_xyyx), Ec. (28):
$$\mathbf P^{(3)}=\tfrac12\varepsilon_0\chi^{(3)}_{xxxx}\big[(\mathbf E\cdot\mathbf E^*)\mathbf E+\tfrac12(\mathbf E\cdot\mathbf E)\mathbf E^*\big]$$

Relación usada entre n₂ y χ⁽³⁾ (sec. 2.1): ε₀ c n² n₂ = (3/4) Re χ⁽³⁾_xxxx.

**γ vectorial (autofase del modo ν), Ec. (39), verificada contra el PDF renderizado:**
$$\gamma_\nu = k\Big(\frac{\varepsilon_0}{\mu_0}\Big)\frac{\displaystyle\int n^2(x,y)\,n_2(x,y)\,\big[2|\mathbf e_\nu|^4+|\mathbf e_\nu^2|^2\big]\,dA}{\displaystyle 3\,\Big|\int(\mathbf e_\nu\times\mathbf h_\nu^*)\cdot\hat z\,dA\Big|^2}$$
Símbolos: k = 2π/λ; n(x,y) es el índice lineal; n₂(x,y) es el índice no lineal del material en cada punto; e_ν y h_ν son los campos modales vectoriales completos (con e_z); $\mathbf e_\nu^2=\mathbf e_\nu\cdot\mathbf e_\nu$ (sin conjugar).

Acople cruzado entre polarizaciones, Ec. (40):
$$\gamma_{\mu\nu}=k\Big(\frac{\varepsilon_0}{\mu_0}\Big)\Bigg[\frac{2\int n^2n_2\big(|\mathbf e_\nu\cdot\mathbf e_\mu^*|^2+|\mathbf e_\nu\cdot\mathbf e_\mu|^2\big)dA}{3\,|\int(\mathbf e_\mu\times\mathbf h_\mu^*)\cdot\hat z\,dA|\,|\int(\mathbf e_\nu\times\mathbf h_\nu^*)\cdot\hat z\,dA|}+\frac{2\int n^2n_2|\mathbf e_\mu|^2|\mathbf e_\nu|^2dA}{3\,|\int(\cdots)_\mu|\,|\int(\cdots)_\nu|}\Bigg]$$

Área efectiva generalizada, Ec. (41):
$$A_{\rm eff}=\frac{\Big|\int(\mathbf e_\nu\times\mathbf h_\nu^*)\cdot\hat z\,dA\Big|^2}{\int\big|(\mathbf e_\nu\times\mathbf h_\nu^*)\cdot\hat z\big|^2dA}$$

Ec. (42), tal como aparece en el arXiv:
$$\gamma_\nu=\frac{2\pi}{\lambda}\frac{\overline{n_2}}{A_{\rm eff}},\qquad \overline{n_2}=\Big(\frac{\varepsilon_0}{\mu_0}\Big)\frac{\int n^2n_2[2|\mathbf e_\nu|^4+|\mathbf e_\nu^2|^2]dA}{\int|(\mathbf e_\nu\times\mathbf h_\nu^*)\cdot\hat z|^2dA}$$
⚠ **Inconsistencia interna del arXiv:** si se sustituyen las Ecs. (41) y (42), sale la Ec. (39) **sin el 3 del denominador**. La Ec. (39) es la correcta: en el límite de modo transversal y lineal, 2|e|⁴ + |e·e|² = 3|e|⁴, y el 3 hace que se recupere γ = 2πn₂/(λA_eff). Por tanto, a $\overline{n_2}$ de la Ec. (42) le falta un factor 1/3. No se pudo cotejar la versión publicada en OE porque Optica bloquea el acceso con un captcha.

Forma de A_eff en función de e_t y e_z, Ec. (43). En el límite de E_z pequeño se reduce a la estándar, Ec. (44): $A_{\rm eff}=(\int|\mathbf e_t|^2dA)^2/\int|\mathbf e_t|^4dA$.

Definiciones con las que se compara: γ_A de Agrawal, Ec. (47), $\gamma_A=(2\pi n_2/\lambda)\int|F|^4dA/(\int|F|^2dA)^2$ con F = e_t, y γ_F de Foster, Ec. (48), $\gamma_F=(2\pi/\lambda)\int n_2 S_z^2dA/(\int S_z dA)^2$.

Ecuación de propagación, Ec. (38):
$$\partial_z a_\nu=i\sum_n\frac{(i\partial_t)^n}{n!}\beta^{(n)}_\nu a_\nu-(1+\tau_{\rm shock}\partial_t)\big[i\gamma_\nu|a_\nu|^2a_\nu+i\gamma_{\mu\nu}|a_\mu|^2a_\nu\big]$$
El signo menos delante del término no lineal es el del arXiv. Afecta a la convención de fase y hay que revisarlo frente a la convención e^{−iωt} propia antes de copiarlo.

## Figuras clave
- **Fig. 1:** γ (W⁻¹m⁻¹) frente al diámetro del núcleo (µm) para sílice (0–1.6 µm), bismuto (0.2–0.8 µm) y Si en sílice (0.2–0.6 µm), a 800 nm. La curva negra es γ_V, la azul γ_F y la roja γ_A. γ_V → γ_A con núcleo grande; la diferencia crece con el contraste de índice.
- **Fig. 2:** transversalidad (60–100 %) frente al diámetro (0–1.6 µm), para los tres materiales.
- **Fig. 3:** mapas de E_z y E_t en una varilla de bismuto con D = 0.4 µm y D = 1.8 µm, a 1550 nm. E_z se localiza en el borde del núcleo.
- **Fig. 4:** γ⁽¹⁾_μν/γ_ν frente al diámetro: el acople de despolarización crece en núcleos pequeños.

## Limitaciones y advertencias de los autores
- Desprecian la retrodispersión y el acople a modos de radiación. Dicen que afectan la no linealidad y lo dejan para el futuro.
- Solo tratan el Kerr instantáneo. El Raman queda para una "parte II".
- Para el Si ignoran el término anisótropo (1 − ρ) de la Ec. (30).
- Suponen χ⁽³⁾ sin dispersión (∂χ⁽³⁾/∂ω = 0) y que no hace falta poner la dependencia en frecuencia de A_eff en el término de choque, porque ya entra en los coeficientes modales.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Paso 2 (FDE):** calcular γ con la Ec. (39) a partir de E y H completos exportados de Lumerical MODE, con n(x,y) del índice de la malla y n₂(x,y) por material: SiN ≈ 2.2–2.4×10⁻¹⁹ m²/W, SiO₂ ≈ 2.6×10⁻²⁰ m²/W y n₂ del agua en el cladding. Reportar también la escalar de la Ec. (44). En una strip de SiN de 400 nm × 0.8–1.5 µm (contraste 2.0/1.44, mucho menor que Si/SiO₂), la diferencia esperada es bastante menor que el factor 2 del nanohilo de Si de 0.19 µm. Hay que calcularla, no suponerla.
- **Contraste con la guía:** la fórmula que transcriben la guía y las notas, γ = k₀(ε₀/μ₀)∫n²n₂(2|E|⁴+|E·E|²)dA / [3(∫Re(E×H*)·ẑ dA)²], **es correcta** y corresponde a la **Ec. (39)**. Hay dos matices:
  1. el artículo escribe |∫(e×h*)·ẑ dA|², no (∫Re(...))². En un modo guiado sin pérdidas son iguales, pero con pérdidas (agua) hay que usar el módulo o la parte real de forma consistente;
  2. $\mathbf e^2$ significa e·e sin conjugar, como en la guía.
- La frase de la guía "hasta ~2× el valor escalar" es cierta solo para nanohilos de muy alto contraste (Si en sílice, D ≈ 0.19 µm). No debe extrapolarse al SiN de 400 nm.
- **No usar la Ec. (42) del arXiv sin corregirla**, porque a $\overline{n_2}$ le falta el factor 1/3.

## Frases textuales útiles
- "a factor of ∼2 higher value for γ, for emerging waveguides and microstructured fibers" (Resumen).
- "in Fig. 1c γV is a factor of 2 higher than the γA for silicon at the core diameter of D = 0.19 μm" (Sec. 3).
- "the z-component of guided modes plays a key role for these new structures" (Resumen).

## Referencias que vale la pena seguir
- Q. Lin, O. J. Painter, G. P. Agrawal, Opt. Express 15, 16604 (2007), 10.1364/OE.15.016604. Modelo del Si y ρ.
- M. Foster, K. Moll, A. Gaeta, "Optimal waveguide dimensions for nonlinear interactions", Opt. Express 12, 2880 (2004). Es la γ_F de la Ec. (48).
- J. Lægsgaard, Opt. Express 15, 16110 (2007), 10.1364/OE.15.016110. Dispersión del perfil modal.
- C. Koos et al., Opt. Express 15, 5976 (2007). γ en SOI con un área "no lineal".
- M. Kolesik & J. V. Moloney, Phys. Rev. E 70, 036604 (2004). Ecuaciones unidireccionales.
