---
titulo: "Temporal solitons in optical microresonators"
autores: "Herr, Brasch, Jost, Wang, Kondratiev, Gorodetsky, Kippenberg"
anio: 2014
revista: "Nat. Photon. 8, 145–152"
doi: "10.1038/nphoton.2013.343"
arxiv: "1211.0733"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/1211.0733 (fuente LaTeX: texto principal + Supplementary Information)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [DKS, LLE normalizada, f2, zeta0, d2, sech, zeta_max, CME, MgF2, umbral]
relevancia_proyecto: alta
---

# Herr et al. 2014 — primera observación de DKS en microrresonadores; normalización canónica de la LLE

## Resumen (3–5 líneas)
Barriendo el láser desde el lado azul hasta pasar el cero de desintonía efectiva, en un resonador cristalino de MgF₂ se forman solitones disipativos temporales: la transmisión muestra escalones discretos (cada uno es un solitón menos) y el batido RF se vuelve estrecho. Se modela con las CME, que equivalen a la LLE, y en la SI se dan la solución aproximada del solitón, los límites de existencia y las fórmulas de ancho y duración. Pulsos de 200 fs (FROG) y espectro sech² con 1.6 THz a −3 dB.

## Pregunta y contexto
¿Pueden formarse solitones disipativos espontáneamente en un microrresonador bombeado en CW, sin pulsos de escritura (a diferencia de Leo 2010 en fibra)?

## Plataforma / dispositivo
| Parámetro | Valor | Dónde |
|---|---|---|
| Material | MgF₂ cristalino, $n_0=1.37$ | Methods |
| FSR | 35.2 GHz ($T_R=28.4$ ps) | texto y Fig. 5 |
| $\kappa/2\pi$ (cargada) | 450 kHz → $Q=4\times10^8$, $\mathcal F=78\times10^4$ | Methods |
| $\beta_2$ | −9.39 ps²/km | texto principal |
| $D_2/2\pi$ | 16 kHz (medido en el texto); SI: $D_1/2\pi=35.2$ GHz, $D_2/2\pi=10$ kHz, $D_3/2\pi=-130$ Hz "para un resonador similar" | texto y SI |
| $n_2$ | $0.9\times10^{-20}$ m²/W | Methods |
| $\gamma$ | $4.1\times10^{-4}$ W⁻¹m⁻¹ | Methods |
| $V_{eff}$ | $5.6\times10^{-13}$ m³ (FEM) | SI |
| Bomba | láser de fibra a 1553 nm, ancho de línea ~10 kHz, con EDFA | texto y Methods |

## Métodos
- Experimento: barrido del láser hacia frecuencias menores; transmisión, batido RF, señal PDH para la desintonía efectiva, FROG y muestreo temporal (*temporal magnifier*).
- Numérica: CME (SI Ec. 3 y 5) con 101 y 501 modos, integrador Runge–Kutta de paso adaptativo y fluctuaciones de vacío como semilla. Se desprecian efectos térmicos, la dependencia en frecuencia de la no linealidad, las pérdidas y el solapamiento, y los cruces de modos. $D_3$ variado de 0 a $10^4$ s⁻¹: no impide los solitones y solo cambia la tasa de repetición.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Ancho espectral a −3 dB | 1.6 (>45 modos) | THz | texto |
| Duración esperada / medida | 197 / 200 (FWHM, FROG) | fs | texto y Fig. 5 |
| TBP sech² | 0.315 | — | SI |
| Cociente pico/fondo | puede superar "several hundreds" | — | texto |
| $N_{max}$ de solitones | $\approx\sqrt{\kappa/D_2}$ (coincide con $\mu_{th,min}$) | — | SI |
| Corrección de altura de escalones | $\xi(K)\simeq1.3$ con 101 modos; innecesaria con 501 | — | SI |

## Ecuaciones clave
Numeración continua del preprint arXiv (la SI publicada puede numerarse aparte). El campo va como $e^{i\mu\phi-i(\omega_\mu-\omega_p)t}$.
- Ec. 1 (texto): $\Psi(\phi)\simeq C_1+C_2\sum_j\mathrm{sech}\big(\sqrt{2(\omega_0-\omega_p)/D_2}\,(\phi-\phi_j)\big)$.
- Ec. 2 (texto): $\Delta t^{FWHM}_{min}\approx2\sqrt{-\beta_2/(\gamma\mathcal FP_{in})}$, con $\gamma=\frac{\omega}{c}\frac{n_2}{A_{eff}}$.
- SI, CME (Ec. 3): $\partial_tA_\mu=-\frac{\kappa}{2}A_\mu+\delta_{\mu0}\sqrt{\eta\kappa}s_{in}e^{-i(\omega_p-\omega_0)t}+ig\sum A_{\mu'}A_{\mu''}A^*_{\mu'''}e^{-i(\dots)t}$; $s_{out}=s_{in}-\sqrt{\eta\kappa}\sum A_\mu e^{-i(\omega_\mu-\omega_p)t}$; $\kappa=\kappa_0+\kappa_{ext}$, $\eta=\kappa_{ext}/\kappa$ (= 1/2 en acoplo crítico); $|s_{in}|=\sqrt{P_{in}/\hbar\omega_0}$; $|A_\mu|^2$ es el número de fotones.
- SI Ec. 4: $g=\dfrac{\hbar\omega_0^2cn_2}{n_0^2V_{eff}}$, con $V_{eff}=\mathcal A_{eff}L$.
- **SI, normalización (texto previo a la Ec. 5): $f=\sqrt{\dfrac{8g\eta P_{in}}{\kappa^2\hbar\omega_0}}$** (factor 8 verificado), $\tau=\kappa t/2$, $a_\mu=A_\mu\sqrt{2g/\kappa}\,e^{-i(\omega_\mu-\omega_p-\mu D_1)t}$.
- SI Ec. 5: $\partial_\tau a_\mu=-[1+i\zeta_\mu]a_\mu+i\sum_{\mu'\le\mu''}(2-\delta_{\mu'\mu''})a_{\mu'}a_{\mu''}a^*_{\mu'+\mu''-\mu}+\delta_{0\mu}f$, con $\zeta_\mu=2(\omega_\mu-\omega_p-\mu D_1)/\kappa$. $|a_\mu|^2=1$ corresponde a un corrimiento no lineal de media anchura de línea, que es el umbral de biestabilidad y de oscilación degenerada.
- **SI Ec. 6 (LLE dimensional):** $\dfrac{\partial A}{\partial t}-\dfrac{i}{2}D_2\dfrac{\partial^2A}{\partial\phi^2}-ig|A|^2A=-\Big(\dfrac{\kappa}{2}+i(\omega_0-\omega_p)\Big)A+\sqrt{\dfrac{\kappa\eta P_{in}}{\hbar\omega_0}}$.
- **SI Ec. 8 (LLE normalizada):** $i\partial_\tau\Psi+\frac12\partial_\theta^2\Psi+|\Psi|^2\Psi=(-i+\zeta_0)\Psi+if$, con **$\theta=\phi\sqrt{1/(2d_2)}$ y $d_2=D_2/\kappa$**. Equivale a $\partial_\tau\Psi=-(1+i\zeta_0)\Psi+id_2\partial_\phi^2\Psi+i|\Psi|^2\Psi+f$.
- SI Ec. 10–11: fondo CW, $(|\Psi_0|^2-\zeta_0+i)\Psi_0=if$, $\Psi_0\simeq f/\zeta_0^2-if/\zeta_0$ (válido si $\zeta_0>\sqrt3$ y $f^2<\frac{2}{27}\zeta_0(\zeta_0^2+9)$).
- SI Ec. 9, 12, 13: $\Psi\simeq\Psi_0+Be^{i\varphi_0}\mathrm{sech}(B\theta)$, **$B\simeq\sqrt{2\zeta_0}$**, $\cos\varphi_0\simeq\sqrt{8\zeta_0}/(\pi f)$.
- SI Ec. 16 (multisolitón): $\Psi(\phi)\simeq\Psi_0+\Big(\frac{4\zeta_0}{\pi f}+i\sqrt{2\zeta_0-\frac{16\zeta_0^2}{\pi^2f^2}}\Big)\sum_j\mathrm{sech}\Big(\sqrt{\zeta_0/d_2}\,(\phi-\phi_j)\Big)$. **Verificado:** $|C_2|=\sqrt{2\zeta_0}$ y el argumento es $\sqrt{\zeta_0/d_2}\,\phi$ con $d_2=D_2/\kappa$.
- **SI Ec. 18: $\zeta_0^{max}=\pi^2f^2/8$** (verificado; viene de $h>2\gamma/\pi$ de Barashenkov–Smirnov).
- SI Ec. 14–15: $R=2\zeta_0^3/f^2$ y $R_{max}=\pi^6f^4/2^8$.
- SI Ec. 19: curvas $|\Psi|^2_\pm=\frac23\zeta_0\pm\frac13\sqrt{\zeta_0^2-3}$.
- SI Ec. 21–23: $\Psi(\mu)=\sqrt{d_2/2}\,\mathrm{sech}(\frac{\pi\mu}{2}\sqrt{d_2/\zeta_0})$; $\Delta\omega=\frac{2D_1}{\pi}\sqrt{\zeta_0/d_2}$; $\Delta t=\frac{1}{D_1}\sqrt{d_2/\zeta_0}$; multiplicar por $2\,\mathrm{arccosh}\sqrt2=1.763$ para obtener el FWHM de sech².
- SI Ec. 24–25: $\Delta t_{min}=\frac{1}{\pi D_1}\sqrt{\frac{\kappa D_2n_0^2V_{eff}}{\eta P_{in}\omega_0cn_2}}=\frac{2}{\sqrt\pi}\sqrt{\frac{-\beta_2}{\gamma\mathcal FP_{in}}}$ (con $\eta=1/2$ y $\mathcal F=D_1/\kappa$).
- Relación de dispersión (texto): $D_2=-\frac{c}{n_0}D_1^2\beta_2$ y $\beta_2=-\frac{n_0}{c}D_2/D_1^2$ (SI). Aquí "$n_0$" es el índice del MgF₂; la forma rigurosa usa $n_g$ (Herr, Tikan & Kippenberg 2026, Ec. 9).

## Figuras clave
- Fig. 2: barrido con espectros, RF y PDH; los escalones empiezan justo en el cruce por cero del PDH (desintonía efectiva al rojo).
- Fig. 3: potencia intracavidad simulada frente a $\zeta_0$ (de −20 a 35); regiones roja, amarilla (breathers) y verde (solitón estacionario); simulaciones de 101 y 501 modos y ajuste con el sech analítico.
- Fig. 5: FROG de un solitón (200 fs) y muestreo temporal en ventanas de 40 ps.

## Limitaciones y advertencias de los autores
- El sech es una aproximación ($\zeta_0\gg1$), no una solución exacta de la LLE con pérdidas.
- Simulaciones sin efectos térmicos. Los límites de existencia se cumplen numéricamente si $K\gg\frac{2}{\pi}\sqrt{\zeta_0^{max}/d_2}$ (típicamente unos cientos de modos).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Factores verificados para la guía:** $f^2=8g\eta P_{in}/(\kappa^2\hbar\omega_0)$ (factor 8 ✓); sech de amplitud $\sqrt{2\zeta_0}$ con argumento $\sqrt{\zeta_0/d_2}\,\phi$ ✓ **siempre que $d_2=D_2/\kappa$** (convención Herr 2014; con la de Herr–Tikan 2026, $d_2=2D_2/\kappa$, el argumento es $\sqrt{2\zeta_0/d_2}\,\phi$); $\zeta_{max}=\pi^2f^2/8$ ✓.
- El umbral que sale de $f^2=1$ (mínimo de MI) es $P_{th}=\frac{\kappa^2\hbar\omega_0}{8g\eta}=\frac{\kappa^2n_0^2V_{eff}}{8\eta\omega_0cn_2}=\frac{\pi n_0^2V_{eff}}{4\eta\lambda n_2Q_L^2}$, idéntico a la fórmula de la guía.
- La LLE dimensional de la guía coincide con la SI Ec. 6 (mismos signos, $g$ y término de bombeo $\sqrt{\kappa\eta}s_{in}=\sqrt{\kappa_{ex}}s_{in}$). Para add-drop: $\kappa\to\kappa_0+\kappa_{ex1}+\kappa_{ex2}$ y $\eta=\kappa_{ex1}/\kappa$.
- Para la validación de la LLE propia sirven los casos de prueba: sech, $\zeta_{max}$ y escalones $\overline{|\Psi|^2}\simeq f^2/\zeta_0^2+N\frac{2}{\pi}\sqrt{d_2\zeta_0}$ (SI Ec. 20).

## Frases textuales útiles
- "the coupled mode equations are equivalent to the Lugiato-Lefever equation when third and higher order dispersion can be neglected" (texto principal).
- "$|a_\mu|^2=1$ corresponds to the nonlinear mode shift of half a cold resonance width, which also corresponds to both single mode bistability and degenerate oscillations thresholds" (SI, Numerical simulation).
- "eq. (singlesoliton) is not an exact solution of eq. (nls), for which exact soliton solutions are known only in the case of zero losses" (SI).

## Referencias que vale la pena seguir
- Barashenkov & Smirnov, Phys. Rev. E 54, 5707 (1996), 10.1103/PhysRevE.54.5707: carta de existencia y estabilidad.
- Wabnitz, Opt. Lett. 18, 601 (1993): solitón sobre fondo CW.
- Herr et al., Nat. Photon. 6, 480 (2012): dinámica universal y $\mu_{th}$.
- Chembo & Yu, Phys. Rev. A 82, 033801 (2010): CME.
- Matsko et al., Opt. Lett. 36, 2845 (2011): LLE en microrresonadores.
