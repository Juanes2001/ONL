---
titulo: "Modeling of octave-spanning Kerr frequency combs using a generalized mean-field Lugiato-Lefever model"
autores: "Coen, Randle, Sylvestre, Erkintalo"
anio: 2013
revista: "Opt. Lett. 38, 37–39"
doi: "10.1364/OL.38.000037"
arxiv: "1211.1697"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/1211.1697 (fuente LaTeX e-print)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [LLE generalizada, Ikeda, mean-field, beta_k, validez, finesse, Newton-Raphson, split-step, Si3N4, octava]
relevancia_proyecto: alta
---

# Coen et al. 2013 — LLE generalizada con $\beta_k$ de todos los órdenes y su criterio de validez

## Resumen (3–5 líneas)
Deriva, desde el mapa de Ikeda (condición de contorno del acoplador más GNLSE por vuelta), la LLE de campo medio con dispersión de todos los órdenes. Resuelve los estados estacionarios con Newton–Raphson multidimensional (derivadas por FFT, ventana igual a $t_R$, 1024 modos en segundos). Reproduce un peine de MgF₂ (Grudinin 2012) y el peine de octava de Si₃N₄ de Okawachi 2011, y concluye que los peines estables son solitones de cavidad (CS) más ondas dispersivas.

## Pregunta y contexto
Los modelos previos eran lentos: Ikeda necesita ~10⁸ vueltas y la CME escala cúbicamente con el número de modos. Se busca un modelo realista y rápido para peines de octava.

## Plataforma / dispositivo
Dos casos simulados (pies de las Figs. 2 y 3):
| Caso | Parámetros |
|---|---|
| MgF₂ (Grudinin 2012) | diámetro 3.8 mm, MFD 40 µm, $Q_L=1.90\times10^9$, FSR 18.2 GHz, $\gamma=0.032$ W⁻¹km⁻¹, $\beta_2=-13$ ps²/km, $\alpha=\theta=1.75\times10^{-5}$, $P_{in}=55.6$ mW, $L=11.9$ mm, $\delta_0=0.0012$; acoplo crítico |
| **Si₃N₄ (Okawachi 2011)** | anillo de 200 µm de diámetro, $Q_L=3\times10^5$, FSR 226 GHz, **$\gamma=1$ W⁻¹m⁻¹**, $\alpha=\theta=0.009$, **$P_{in}=755$ mW**, $L=628$ µm, $\delta_0=0.0534$, dispersión completa (Fig. 3b); acoplo crítico |

## Métodos
Ikeda (Ec. 1–2) → promedio de campo medio → LLE (Ec. 3). Estados estacionarios con Newton–Raphson (sin dinámica), derivadas espectrales y rejilla con espaciamiento de un FSR. Menciona que la Ec. 3 también se integra con split-step usando pasos de **varias vueltas**.

## Resultados principales
| Magnitud | Valor | Dónde |
|---|---|---|
| Pulso MgF₂ | ~400 fs, pico de 100 mW sobre fondo CW débil | Fig. 2a |
| Peine de Si₃N₄ | octava reproducida; tiempo de cálculo del orden de segundos con 1024 modos | Fig. 3 |
| Peine de octava a <40 GHz | 4096 modos, 2–3 min | texto |
| Validez | $\mathcal F\gg1$ (típico $10^2$–$10^5$) y $\sum_{k\ge2}\beta_kL\Delta\omega^k/k!\lesssim\pi$ | texto tras la Ec. 3 |
| Estados | no encontraron peines estables que no fueran uno o varios CS; coexisten MI inestable y CS oscilantes | texto |

## Ecuaciones clave
Convención de fibra: $\beta_k=d^k\beta/d\omega^k$; $(i\partial_\tau)^k$; $\beta_2<0$ es dispersión anómala.
- Ec. 1 (contorno): $E^{(m+1)}(0,\tau)=\sqrt\theta\,E_{in}+\sqrt{1-\theta}\,E^{(m)}(L,\tau)e^{i\phi_0}$.
- Ec. 2 (GNLSE): $\dfrac{\partial E}{\partial z}=-\dfrac{\alpha_i}{2}E+i\sum_{k\ge2}\dfrac{\beta_k}{k!}\Big(i\dfrac{\partial}{\partial\tau}\Big)^kE+i\gamma|E|^2E$, con $\gamma=n_2\omega_0/(cA_{eff})$.
- **Ec. 3 (LLE generalizada):**
  $$t_R\frac{\partial E(t,\tau)}{\partial t}=\Big[-\alpha-i\delta_0+iL\sum_{k\ge2}\frac{\beta_k}{k!}\Big(i\frac{\partial}{\partial\tau}\Big)^k+i\gamma L|E|^2\Big]E+\sqrt\theta\,E_{in}$$
  con $\alpha=(\alpha_iL+\theta)/2$ (el texto dice "$(\alpha_i+\theta)/2$", con $L$ implícito; el artículo de leyes de escala lo escribe $(\alpha_iL+\theta)/2$), $\delta_0=2\pi l-\phi_0$ (desintonía de fase), $t_R=1/\mathrm{FSR}$ y $E(t=mt_R,\tau)=E^{(m)}(0,\tau)$; $|E|^2$ en W.

## Figuras clave
- Fig. 2: espectro intracavidad simulado frente al medido (MgF₂), con el perfil temporal en el recuadro.
- Fig. 3: (a) peine de octava en Si₃N₄; (b) dispersión usada; (c) espectrograma con una puerta de 100 fs y la longitud de onda de Cherenkov predicha.

## Limitaciones y advertencias de los autores
- Válido solo si $\mathcal F\gg1$ y la dispersión es "débil" por vuelta; verificado *a posteriori*.
- Faltan efectos dependientes de la longitud de onda (pérdidas, solapamiento) y fluctuaciones experimentales.
- Los espectros "estables" de los OSA pueden ser estados caóticos promediados.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Ecuación a copiar** (forma de fibra, en W): la Ec. 3. Equivale a la LLE en $(t,\phi)$ con $D_{int}$: en el dominio de Fourier, $iL\sum\frac{\beta_k}{k!}(i\partial_\tau)^k\to iL[\beta(\omega)-\beta_0-\beta_1\Omega]$, y con la relación de resonancia se pasa a $-it_RD_{int}(\mu)$.
- **Add-drop:** basta con $\alpha=(\alpha_iL+\theta_1+\theta_2)/2$ y bombeo $\sqrt{\theta_1}E_{in}$. Salida drop: $\sqrt{\theta_2}E$ (adaptación propia).
- **Criterio cuantitativo de validez** que usa la guía: $\mathcal F\gg1$. El anillo en agua tiene $\mathcal F\approx12$ ($Q_L=10^4$, FSR ≈ 227 GHz con R = 100 µm), así que la LLE es marginal y conviene contrastar con Ikeda (Ec. 1–2). Además $\theta+\alpha_iL\approx2\pi/\mathcal F\approx0.5$ por vuelta, lo que no es "pequeño".
- Los parámetros del caso de Si₃N₄ ($\gamma=1$ W⁻¹m⁻¹, $Q_L=3\times10^5$, 755 mW) sirven como caso de prueba para la LLE propia.

## Frases textuales útiles
- "The generalized LL Eq. (3) holds in the limit of high finesse cavities $\mathcal F\gg1$ ... Also, dispersion must be 'weak' over one roundtrip, $\sum_{k\ge2}\beta_kL\Delta\omega^k/k!\lesssim\pi$" (texto tras la Ec. 3).
- "MI was also shown to occur in the normal GVD regime in presence of cavity boundary conditions ..., which is directly relevant to combs" (texto).
- "in solving Eq. (3), we have not found any type of stable steady-state comb solutions not made up of single or multiple CSs" (texto).

## Referencias que vale la pena seguir
- Haelterman, Trillo & Wabnitz, Opt. Commun. 91, 401 (1992): MI disipativa y derivación de campo medio.
- Coen & Haelterman, PRL 79, 4139 (1997): MI inducida por el contorno en dispersión normal.
- Leo et al., Nat. Photon. 4, 471 (2010): CS temporales.
- Okawachi et al., Opt. Lett. 36, 3398 (2011): octava en Si₃N₄.
- Agha et al., Opt. Express 17, 16209 (2009): modelado con Ikeda.
