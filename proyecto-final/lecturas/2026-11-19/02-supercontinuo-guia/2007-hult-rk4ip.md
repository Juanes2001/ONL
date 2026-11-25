---
titulo: "A Fourth-Order Runge–Kutta in the Interaction Picture Method for Simulating Supercontinuum Generation in Optical Fibers"
autores: "Hult, J."
anio: 2007
revista: "J. Lightwave Technol. 25(12), 3770–3775"
doi: "10.1109/JLT.2007.909373"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://laser.ceb.cam.ac.uk/system/files/documents/pdf-a-fourth-order-runge-kutta-in-the-interaction-picture-method-for-simulating-supercontinuum-generation-in-optical-fibres.pdf (copia en la web del grupo del autor, Cambridge)"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [RK4IP, GNLSE, NLSE, split-step Fourier, Runge-Kutta, interaction picture, método numérico, validación, solitón de orden 2]
relevancia_proyecto: alta
---

# Hult 2007: el método RK4IP (Runge–Kutta 4 en la imagen de interacción) para la GNLSE, de orden 4 global y 8 FFT por paso

## Resumen (3–5 líneas)
Adapta a la óptica no lineal el método RK4IP de Caradoc-Davies, creado para la ecuación de Gross–Pitaevskii. Se pasa a una imagen de interacción con separación en el punto medio del paso, z' = z + h/2, y se integra con RK4 clásico. Así se eliminan las exponenciales de dispersión en k₂ y k₃, y cada paso cuesta 8 FFT y 4 evaluaciones del operador no lineal. El error local es O(h⁵) y la precisión global O(h⁴). Se valida con un solitón de orden 2 (solución analítica) y con el caso de SC de Dudley y Coen (2002). Es el más preciso y eficiente de los métodos probados. **Usa paso fijo**: no hay control adaptativo del error.

## Pregunta y contexto
- El split-step Fourier simétrico tiene error global O(h²), y su precisión queda limitada por el integrador del término no lineal. Las simulaciones de SC exigen errores relativos de 10⁻³ o menos, y los esquemas de alto orden reducen el costo.
- Pregunta: ¿cuánto mejora el RK4IP frente al split-step simple, al simétrico (RK2, RK4 o implícito de Agrawal) y a los esquemas Blow–Wood?

## Plataforma / dispositivo
No aplica, es un método numérico. Los casos de prueba son una fibra anómala genérica y una PCF (Tabla I).

## Métodos
- Se escribe la ecuación como ∂A/∂z = (D̂ + N̂)A (ec. 3), con D̂ lineal (pérdida y dispersión) y N̂ no lineal.
- **Imagen de interacción**: A_I = exp(−(z − z')D̂)A (ec. 9), que evoluciona según ∂A_I/∂z = N̂_I A_I (ec. 10), con N̂_I = exp(−(z−z')D̂) N̂ exp((z−z')D̂) (ec. 11).
- Un RK4 directo sobre (10) costaría 16 FFT por paso. Con z' = z + h/2 se ahorra la mitad, y k₄ se deja en la imagen normal para ahorrar 2 FFT más.
- exp(hD̂/2) se evalúa en el dominio de la frecuencia: ∂/∂T → −iω, según la convención del artículo.
- Raman: respuesta de Hollenbeck y Cantrell, con f_R = 0.18 (sílice).
- **Paso fijo en todas las simulaciones.** El autor señala que se puede implementar un paso adaptativo [23, Sinkin et al. 2003] y que eso además mitiga el FWM espurio de los pasos grandes [24, 25].
- Métrica de error: ec. (13), error relativo medio de intensidad.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Orden global del RK4IP | 4 (pendiente −4 en log–log) | — | Sec. II-D, Figs. 1 y 3 |
| Error local | O(h⁵) | — | Sec. II-D |
| Costo por paso | 8 FFT y 4 evaluaciones de N̂ | — | Sec. II-D |
| Solitón N = 2: β₂, γ | −0.01 ps²/m, 0.01 W⁻¹m⁻¹ | — | Sec. III-A |
| Solitón N = 2: pulso | sech, T_FWHM = 100 fs, T₀ = 56.7 fs, P₀ = 1.24 kW | — | Sec. III-A |
| Solitón N = 2: período, malla | 0.506 m, 2¹² puntos | — | Sec. III-A |
| Piso de error (solitón) | ε ≈ 10⁻¹⁰ | — | Fig. 1 |
| SC (Dudley y Coen 2002): pulso | sech, P₀ = 10 kW, T₀ = 28.4 fs (50 fs FWHM), 850 nm | — | Sec. III-B |
| SC: N, malla, L | ≈ 5, 2¹³ puntos, 0.1 m | — | Sec. III-B, Tabla I |
| SC: β₂ … β₇ | −1.276e−2 ps²/m; 8.119e−5 ps³/m; −1.321e−7 ps⁴/m; 3.032e−10 ps⁵/m; −4.196e−13 ps⁶/m; 2.570e−16 ps⁷/m | — | Tabla I |
| SC: γ | 0.045 | W⁻¹m⁻¹ | Tabla I |
| SC: referencia "exacta" | RK4IP con 316 228 pasos | — | Sec. III-B |
| Piso de error (SC) | ε ≈ 10⁻⁸ | — | Fig. 3 |
| Pasos frente al mejor rival (Blow–Wood RK4) | ≈ la mitad | — | Fig. 3 |
| Costo de evaluar N̂ (con 2¹³ puntos) | ≈ 5 FFT | — | Sec. III-B |
| Error relativo adecuado para estudios de SC | ≤ 10⁻³ | — | Sec. III-B |
| Velocidad frente a los métodos habituales | 2 a 4 veces más rápido | — | Sec. III-B, Fig. 4 |
| FWM espurio con paso fijo grande | < −50 dB frente a la señal real | — | Sec. III-B |

## Ecuaciones clave
Convención: T es el tiempo retardado y ∂/∂T se reemplaza por −iω en Fourier, es decir, campo ∝ exp[i(β₀z − ω₀t)], como en Agrawal.

- **NLSE (ec. 1):** $\dfrac{\partial A}{\partial z} = -i\dfrac{\beta_2}{2}\dfrac{\partial^2A}{\partial T^2} + i\gamma|A|^2A$
- **GNLSE (ec. 2)** (tal cual; el subíndice de la suma está impreso como k ≥ 2 pero el índice es n):
$$\frac{\partial A}{\partial z} = -\frac{\alpha}{2}A - \left(\sum_{n\ge2}\beta_n\frac{i^{n-1}}{n!}\frac{\partial^n}{\partial T^n}\right)A + i\gamma\left(1+\frac{1}{\omega_0}\frac{\partial}{\partial T}\right)\left((1-f_R)A|A|^2 + f_RA\int_0^\infty h_R(\tau)|A(z,T-\tau)|^2d\tau\right)$$
  Nótese que $-\beta_n i^{n-1}/n! = i^{n+1}\beta_n/n!$, la misma forma que la GNLSE de la guía del proyecto. Hult escribe el choque como $(1+\frac{1}{\omega_0}\partial_T)$; en Dudley 2006 y en Agrawal es $(1 + i\tau_{\rm sh}\partial_T)$ con $\tau_{\rm sh}=1/\omega_0$. La diferencia es un factor *i* que depende de la convención de signos del campo, y hay que fijarla en el código.
- **Operadores (ecs. 6–7):** $\hat D = -\dfrac{\alpha}{2} - \sum_{n\ge2}\beta_n\dfrac{i^{n-1}}{n!}\dfrac{\partial^n}{\partial T^n}$; $\hat N = i\gamma\dfrac{1}{A}\left(1+\dfrac{1}{\omega_0}\dfrac{\partial}{\partial T}\right)\big((1-f_R)A|A|^2 + f_RA\,(h_R * |A|^2)\big)$
- **Split-step simétrico (ec. 8):** $A(z+h,T) = e^{\frac h2\hat D}\exp\!\left(\int_z^{z+h}\hat N(z')dz'\right)e^{\frac h2\hat D}A(z,T)$, de orden O(h²).
- **Algoritmo RK4IP (ecs. 12a–12f), copiado tal cual:**
$$A_I = \exp\!\left(\tfrac h2\hat D\right)A(z,T) \tag{12a}$$
$$k_1 = \exp\!\left(\tfrac h2\hat D\right)\big[h\hat N(A(z,T))\big]A(z,T) \tag{12b}$$
$$k_2 = h\hat N(A_I + k_1/2)\,[A_I + k_1/2] \tag{12c}$$
$$k_3 = h\hat N(A_I + k_2/2)\,[A_I + k_2/2] \tag{12d}$$
$$k_4 = h\hat N\!\left(\exp\!\left(\tfrac h2\hat D\right)(A_I + k_3)\right)\exp\!\left(\tfrac h2\hat D\right)[A_I + k_3] \tag{12e}$$
$$A(z+h,T) = \exp\!\left(\tfrac h2\hat D\right)\big[A_I + k_1/6 + k_2/3 + k_3/3\big] + k_4/6 \tag{12f}$$
  En pseudocódigo, con `L = exp(h/2·D̂(ω))` aplicado en Fourier y `NL(u) = h·N̂(u)·u` en el tiempo:
  1. `AI = L·A`;
  2. `k1 = L·NL(A)`;
  3. `k2 = NL(AI + k1/2)`;
  4. `k3 = NL(AI + k2/2)`;
  5. `k4 = NL(L·(AI + k3))`;
  6. `A ← L·(AI + k1/6 + k2/3 + k3/3) + k4/6`.
- **Error (ec. 13):** $\varepsilon = \dfrac{\sum_{k=1}^N\big||A_k^{\rm comp}|^2 - |A_k^{\rm true}|^2\big|/N}{\max(|A^{\rm true}|^2)}$
- **Solitón de prueba:** $A(0,T) = \sqrt{P_0}\,{\rm sech}(T/T_0)$, con $P_0 = 2^2|\beta_2|/(\gamma T_0^2)$ y $T_0 = T_{\rm FWHM}/(2\ln(1+\sqrt2))$.

## Figuras clave
- **Fig. 1**: error relativo medio frente al número de pasos (10–40 000) para el solitón N = 2. El RK4IP y el Blow–Wood RK4 tienen pendiente −4 hasta ε ≈ 10⁻¹⁰. El split-step simétrico es de orden 1; el simétrico RK2/RK4/Agrawal, de orden 2.
- **Fig. 2**: SC en la PCF. (a) Espectros a 0, 1, 2, 4, 6, 8 y 10 cm, de 500 a 1400 nm. (b) Mapa z–λ de 0 a 10 cm y de 500 a 1200 nm, con escala de −40 a 0 dB.
- **Fig. 3**: error frente al número de pasos (100 a 10⁵) para el SC. El RK4IP llega al piso de 10⁻⁸.
- **Fig. 4**: error frente al tiempo de cómputo normalizado al de una FFT.

## Limitaciones y advertencias de los autores
- **No hay control de error ni paso adaptativo en el artículo**: todo usa paso fijo. El paso adaptativo se deja como posibilidad (ref. [23]).
- El cociente entre el costo de N̂ y el de una FFT (≈ 5) depende del tamaño de la malla.
- Los RK de orden superior en imagen de interacción pierden la ventaja de los puntos medios.
- Con pasos fijos grandes aparece FWM espurio, aunque débil (< −50 dB).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Es el algoritmo del motor de la GNLSE de `seccion_v1`.** Hay que comprobar que la implementación sigue literalmente las ecs. 12a–12f: k₄ en la imagen normal, una sola aplicación final de L más k₄/6, y 8 FFT por paso.
- **Control de error.** La guía y el encargo hablan del "control de error de Hult", pero Hult **no lo tiene**. Si el código usa paso adaptativo, la fuente correcta es otra: el método de error local (LEM) de Sinkin 2003 o, para RK4IP con estimación embebida, Heidt, J. Lightwave Technol. 27, 3984 (2009), "Efficient adaptive step size method for the simulation of supercontinuum generation in optical fibers" (sin verificar aquí), o el ERK4(3)-IP de Balac y Mahé (2013). Otra referencia práctica, verificada: el código `SCGBookCode/gnlse.m` (Travers, Frosz y Dudley 2009) integra la GNLSE en la imagen de interacción con `ode45` adaptativo (RelTol = 1e−5, AbsTol = 1e−12). Hay que corregir la cita en la guía.
- **Pruebas de validación que conviene tener en el conjunto de 6/6:**
  - solitón N = 2: β₂ = −0.01 ps²/m, γ = 0.01 W⁻¹m⁻¹, sech de 100 fs FWHM, P₀ = 1.24 kW, un período de 0.506 m, 2¹² puntos, ε → 10⁻¹⁰ con pendiente −4;
  - SC con la Tabla I: 850 nm, 10 kW, T₀ = 28.4 fs, L = 0.1 m, 2¹³ puntos, f_R = 0.18, comparado contra una referencia con muchos pasos.
- En SiN se toma f_R ≈ 0 (como en la guía), con lo que N̂ se reduce a choque más Kerr instantáneo. El método no cambia.

## Frases textuales útiles
- "This is achieved by choosing the step midpoint as the separation distance z' = z + h/2, which eliminates the dispersion exponentials in (11) for the two midpoint trajectories" (Sec. II-D).
- "each step thus requires four evaluations of the nonlinear operator N̂ and four evaluations of the exponential dispersion operator exp(hD̂/2), which requires eight FFTs" (Sec. II-D).
- "relative errors of 10−3 or smaller are required to numerically achieve stable results" (Sec. III-B).
- "whereas fixed step sizes have been employed in all the simulations that are presented here, it is possible to implement an adaptive step-size selection" (Sec. III-B).

## Referencias que vale la pena seguir
- [13] B. M. Caradoc-Davies, tesis doctoral, Univ. Otago (2000): origen del RK4IP.
- [19] J. M. Dudley y S. Coen, IEEE J. Sel. Top. Quantum Electron. 8, 651 (2002): parámetros del caso de SC (Tabla I) y coherencia.
- [23] O. V. Sinkin, R. Holzlöhner, J. Zweck, C. R. Menyuk, J. Lightwave Technol. 21, 61 (2003): paso adaptativo (LEM).
- [12] K. J. Blow y D. Wood, IEEE J. Quantum Electron. 25, 2665 (1989): forma de la GNLSE y esquema de orden 4.
- [21] D. Hollenbeck y C. D. Cantrell, JOSA B 19, 2886 (2002): h_R(t) de la sílice.
- [6] G. P. Agrawal, *Nonlinear Fiber Optics*, 4.ª ed. (2007).
