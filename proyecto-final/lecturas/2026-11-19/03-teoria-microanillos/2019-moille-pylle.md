---
titulo: "pyLLE: A Fast and User Friendly Lugiato-Lefever Equation Solver"
autores: "Moille, Li, Lu, Srinivasan"
anio: 2019
revista: "J. Res. NIST 124, 124012"
doi: "10.6028/jres.124.012"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://nvlpubs.nist.gov/nistpubs/jres/124/jres.124.012.pdf (versión corregida del 13-09-2019)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [pyLLE, solver, LLE, D_int, split-step, Julia, Newton, Si3N4, validacion]
relevancia_proyecto: alta
---

# Moille et al. 2019 — pyLLE: LLE con $D_{int}(\mu)$ tabulado (split-step en Julia, interfaz en Python)

## Resumen (3–5 líneas)
Presenta pyLLE (NIST), un solver abierto de la LLE con interfaz en Python y núcleo en Julia. La dispersión entra como $D_{int}(\mu)$ calculado a partir de una tabla (modo azimutal, frecuencia de resonancia en Hz), por ejemplo salida de un solver de Maxwell, ajustada con *spline* cúbico y opcionalmente extrapolada. Integra en el tiempo con split-step Fourier y barrido lineal de la desintonía; también resuelve estados estacionarios con Newton. En el ejemplo, un anillo de Si₃N₄ con 244 modos tarda 11 min (frente a 19 min en Matlab y 45 min en Python puro).

## Pregunta y contexto
No existía un solver libre, fácil y rápido de la LLE para microcombs.

## Plataforma / dispositivo
Ejemplo (sec. 4.2): anillo de Si₃N₄, $R=23$ µm, $Q_i=10^6$, $Q_c=10^6$, $\gamma=1.55$ W⁻¹m⁻¹, $P_{in}=150$ mW en la guía bus, $f_{pmp}=191$ THz, barrido de desintonía de +2 GHz a −8 GHz (×2π rad/s), $T_{scan}=10^6$ vueltas, $\mu_{sim}=[-74,170]$, $\mu_{fit}=[-71,180]$; estacionario a $\delta\omega=-5$ GHz ×2π.

## Métodos
- Temporal: split-step Fourier con la dispersión ($D_{int}$) en el dominio de frecuencia; se reutiliza el plan FFT en Julia; parámetros `tol=0.001`, `maxiter=6`, `step_factor=0.1`.
- Estacionario: Newton–Raphson en Python (la convergencia no siempre está garantizada).
- Dispersión: `AnalyzeDisp.GetDint` ajusta con *spline* cúbico y devuelve $D_{int}$, $n_{eff}$ y $n_g$ en la bomba.

## Resultados principales
| Magnitud | Valor | Dónde |
|---|---|---|
| Tiempo (244 modos) | pyLLE 11 min; Matlab 2018a 19 min; Python puro 45 min | Tabla 1 |
| Ejemplo de solitón | espectro de ~130–350 THz con dos OD; solitón de ~0.05 ps | Figs. 4–5 |
| Advertencia | la extrapolación de $D_{int}$ puede introducir ondulaciones y cruces por cero artificiales | sec. 4.2.2 |

## Ecuaciones clave
- Ec. 1 (NLSE): $\partial_zE=-\frac\alpha2E+i\sum_{k>1}\frac{\beta_k}{k!}(i\partial_\tau)^kE+i\gamma|E|^2E$, con $\gamma=n_2\omega_0/(c_0A_{eff})$.
- Ec. 2 (contorno, **así impreso**): $E^{(m+1)}(0,\tau)=\theta E_{in}+(1-\theta)E^{(m)}(L,\tau)e^{i\phi_0}$. Probable errata: lo estándar es $\sqrt\theta$ y $\sqrt{1-\theta}$ (Coen 2013, Hansson 2016).
- Ec. 4 (LLE, corregida en 2019 añadiendo $L$): $t_R\dfrac{\partial E}{\partial t}=\Big(-\big(\dfrac{\alpha'}{2}-i\delta_0\big)+i\sum_{k>1}\dfrac{\beta_k}{k!}(i\partial_\tau)^k\Big)E+\gamma L|E|^2E+\sqrt\theta E_{in}$, con $\alpha'=\alpha L+\theta$ y **$\delta_0=\omega_{pmp}-\omega_0$**.
- **Ec. 5 (la que implementa pyLLE):**
  $$t_R\frac{\partial E}{\partial t}=-\Big(\frac{\alpha'}{2}-i\delta_0\Big)E+i\cdot\mathrm{FT}^{-1}\big[-t_RD_{int}(\omega)\cdot\mathrm{FT}[E]\big]+\gamma L|E|^2E+\sqrt\theta E_{in}$$
  con $D_{int}=\omega_\mu-(\omega_0+D_1\mu)$.
- **Advertencias sobre las Ec. 4–5 tal como están impresas:**
  1. El término de Kerr aparece como $\gamma L|E|^2E$, **sin la $i$**; debe ser $i\gamma L|E|^2E$ (Coen 2013, Ec. 3).
  2. $\delta_0$ se define en rad/s pero aparece junto a $\alpha'/2$ (adimensional) en $t_R\partial_tE$. Lo consistente es $t_R(\omega_{pmp}-\omega_0)$. El signo $+i\delta_0$ con $\delta_0=\omega_p-\omega_0$ equivale a $-i(\omega_0-\omega_p)$, como en Herr.
  3. El término de dispersión $-it_RD_{int}(\mu)$ sobre $t_R$ da $\partial_tE_\mu\supset-iD_{int}(\mu)E_\mu$, consistente con la CME de Herr–Tikan (Ec. 44).

## Figuras clave
- Fig. 2: $D_{int}/2\pi$ (de −200 a 0 GHz, 150–350 THz): crudo, ajuste y simulación.
- Fig. 3: espectro frente al paso, mapa temporal y potencia del peine con la rampa de desintonía de 0 a −8 GHz.
- Fig. 4: espectro del solitón intracavidad y acoplado a la guía (dBm).
- Fig. 6: solución estacionaria por Newton.

## Limitaciones y advertencias de los autores
- La extrapolación de la dispersión debe revisarse físicamente.
- El método de Newton es rápido pero de precisión cuestionable y convergencia no asegurada.
- Julia 0.6.4 (versión antigua; las versiones nuevas de pyLLE cambiaron, sin verificar aquí).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Validador externo** de la LLE propia (como propone la guía). Entrada natural: tabla `(μ, f_μ)` del FDE curvo de Lumerical, que es exactamente el $D_{int}$ que la guía pide sacar de la sección curva.
- pyLLE es *all-pass* (un solo $\theta$, $Q_c$). Para emular add-drop en pyLLE: usar $Q_c$ del bus de entrada y sumar el drop a las pérdidas intrínsecas, $1/Q_i'=1/Q_i+1/Q_{c,drop}$. La salida drop se calcula aparte como $\sqrt{\kappa_{ex2}}\,A$. Es una adaptación propia, no del artículo.
- Antes de comparar, revisar en el código fuente actual de pyLLE los signos y factores (la $i$ del Kerr, unidades de $\delta_0$), porque las Ec. 4–5 impresas tienen erratas.

## Frases textuales útiles
- "extrapolation can result in ripples in the integrated dispersion, creating zero-crossings that are artifacts that will influence the LLE simulation results" (sec. 4.2.2).
- "it avoids the approximation of truncating the dispersion beyond a certain order, and the resonance frequencies can be found accurately using a Maxwell's equation eigenvalue solver" (sec. 3).

## Referencias que vale la pena seguir
- Código: https://github.com/usnistgov/pyLLE ; DOI del software 10.18434/M32059.
- Hansson & Wabnitz, JOSA B 32, 1259 (2015): multiestabilidad (citada como base de la CMT por FFT).
- Li et al., Optica 4, 193 (2017): octava DKS en Si₃N₄.
- Moille et al., Opt. Lett. 43, 2772 (2018): solitones de dos colores en Si₃N₄.
