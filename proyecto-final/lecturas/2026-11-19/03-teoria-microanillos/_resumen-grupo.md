# Grupo 3 — Teoría de microanillos, LLE y umbral (lecturas del 2026-11-19)

Fichas de la carpeta `proyecto-final/lecturas/2026-11-19/03-teoria-microanillos/`. Las 11 se leyeron completas: 5 en el editor o en un repositorio legal y 6 vía arXiv. No hay artículos NO ACCESIBLES.

## Tabla

| # | Archivo | Cita corta | Acceso | Por qué importa |
|---|---|---|---|---|
| 1 | `2026-herr-revision-microcombs-lle.md` | Herr, Tikan & Kippenberg, arXiv:2604.05897 (2026) | LEÍDO VÍA arXiv | Convenciones completas de la LLE ($d_2=2D_2/\kappa$), umbral de MI, factor 1.54 de OPO estable, Ikeda, dispersión normal y *switching waves* |
| 2 | `2014-herr-solitones-temporales.md` | Herr et al., Nat. Photon. 8, 145 (2014) | LEÍDO VÍA arXiv (1211.0733) | Normalización canónica: $f^2$ con factor 8, sech $\sqrt{2\zeta_0}$, $\zeta_{max}=\pi^2f^2/8$, con $d_2=D_2/\kappa$ |
| 3 | `2004-kippenberg-umbral-opo-toroide.md` | Kippenberg, Spillane & Vahala, PRL 93, 083904 (2004) | LEÍDO COMPLETO (CaltechAUTHORS) | Fórmula original del umbral; reducida, coincide con la de la guía (sin el 1.54) |
| 4 | `2018-kippenberg-dks-revision.md` | Kippenberg et al., Science 361, eaan8083 (2018) | LEÍDO COMPLETO (PDF en el sitio del grupo Lipson) | LLE dimensional (Ec. 2) y normalizada (Ec. 3); platicones en dispersión normal; no trae $P_{th}$ explícito |
| 5 | `2016-brasch-cherenkov-sin.md` | Brasch et al., Science 351, 357 (2016) | LEÍDO VÍA arXiv (1410.8598) | Si₃N₄ de 800 nm: $D_2/2\pi=2.4$ MHz medido; $D_3$ y $D_4$ son de simulación; LLE con *self-steepening*; umbral de 300 mW |
| 6 | `2013-coen-lle-generalizada.md` | Coen et al., Opt. Lett. 38, 37 (2013) | LEÍDO VÍA arXiv (1211.1697) | LLE generalizada (Ec. 3) desde Ikeda; criterio de validez $\mathcal F\gg1$ y $\sum\beta_kL\Delta\omega^k/k!\lesssim\pi$ |
| 7 | `2013-coen-leyes-escala.md` | Coen & Erkintalo, Opt. Lett. 38, 1790 (2013) | LEÍDO VÍA arXiv (1303.7078) | Ancho $\Delta f$ (Ec. 3) **verificado**; límite por $\beta_3$ |
| 8 | `2017-pfeiffer-octava-sin.md` | Pfeiffer et al., Optica 4, 684 (2017) | LEÍDO VÍA arXiv (1701.08594) | Octava DKS en Si₃N₄ de 0.74 × 1.425 µm; 10 nm de altura mueven la OD 5 THz |
| 9 | `2016-hansson-modelos-ikeda-lle.md` | Hansson & Wabnitz, Nanophotonics 5, 231 (2016) | LEÍDO COMPLETO (repositorio de Chalmers) | Ikeda frente a LLE; en dispersión normal la P2-MI (period doubling, solo en Ikeda) puede ser la de menor umbral |
| 10 | `2016-chembo-revision-kerr-combs.md` | Chembo, Nanophotonics 5, 214 (2016) | LEÍDO COMPLETO (sitio del autor) | **Add-drop explícito** ($Q_{ext,d}$, salida drop); $P_{min}$ (Ec. 6) igual a la fórmula de la guía |
| 11 | `2019-moille-pylle.md` | Moille et al., J. Res. NIST 124, 124012 (2019) | LEÍDO COMPLETO (NIST) | pyLLE: la LLE con $D_{int}(\mu)$ tabulado, validador externo; Ec. 4–5 con erratas |

## NO ACCESIBLES
Ninguno. Notas de acceso:
- Kippenberg 2018 no tiene arXiv; se leyó la copia publicada en el sitio del grupo de M. Lipson (coautora).
- Hansson 2016: la web de De Gruyter bloqueó la descarga automática; se usó la versión publicada (CC BY-NC-ND) del repositorio de Chalmers.

## Contradicciones y correcciones respecto a la guía (`estado-del-arte-SiN-no-lineal.tex`)

1. **Umbral: la "discrepancia de ~1.5 con Kippenberg 2004" no existe en el PRL de 2004.** El PRL no contiene la fórmula $1.54(\pi/2)(Q_{ex}/2Q_L)n^2V_{eff}/(n_2\lambda Q_L^2)$. Esa forma es, hasta donde recuerdo y **sin verificar aquí**, la de Kippenberg, Holzwarth & Diddams, Science 332, 555 (2011). La fórmula del PRL, minimizada en el desajuste $\Delta\omega$, se reduce a $P_{th}=C(\Gamma)\,\pi n^2V_{eff}/(4\eta\lambda n_2Q_L^2)$, **idéntica a la de la guía** con $C(\Gamma)=1$ y para cualquier $\eta$. Lo mismo dan Herr 2014 ($f^2=1$), Chembo 2016 (Ec. 6) y el criterio de Brasch 2016. El 1.54 es el factor de "OPO estable" frente al inicio de la MI (Herr–Tikan 2026, citando a Matsko 2005). En acoplo crítico la diferencia es **1.54 exacto**, y lo mismo para cualquier $\eta$, porque $Q_{ex}/2Q_L=1/(2\eta)$. Para el anillo en agua: 117 W (inicio de MI) frente a ≈180 W (OPO estable) en all-pass crítico; 176 W frente a ≈271 W en add-drop simétrico.
2. **Convención de $d_2$:** la guía escribe el sech con argumento $\sqrt{\zeta_0/d_2}\,\phi$ y $\zeta_{max}=\pi^2f^2/8$. Ambos son correctos **solo con $d_2=D_2/\kappa$** (Herr 2014). Con la convención de la revisión de Herr–Tikan 2026, $d_2=2D_2/\kappa$, el argumento es $\sqrt{2\zeta_0/d_2}\,\phi=\sqrt{\zeta_0\kappa/D_2}\,\phi$. El factor 8 de $f^2$ está verificado. Hay que fijar una sola convención en el código.
3. **Errata en la revisión de Herr–Tikan 2026:** la Ec. 61 imprime $P_{th}=\frac{\pi}{4}\frac{n_0V_{eff}}{n_2\eta\lambda Q^2}$, con $n_0$ a la primera potencia. Con su propio $g_K\propto1/n_{eff}^2$ debe ser $n^2$, que es como lo escribe la guía. La misma revisión, al generalizar a HOD, añade $+i\sum\frac{D_j}{j!}(\partial/i\partial\phi)^jA$, que para $j=2$ tiene el signo opuesto a su propia Ec. 50; la forma correcta es $\mathcal F^{-1}[-iD_{int}(\mu)\hat A]$.
4. **$D_2=-(c/n_g)D_1^2\beta_2$ (guía) es lo correcto.** Herr 2014 y Brasch 2016 escriben "$c/n$" con $n$ el índice del material, pero la relación rigurosa es $D_2=-D_1^2\beta_2/\beta_1$ (Herr–Tikan, Ec. 9).
5. **Brasch 2016:** la guía dice "datos de $D_2$, $D_3$, $D_4$ medidos". Solo $D_2/2\pi=2.4\pm0.1$ MHz es medido. $D_3/2\pi=25$ kHz y $D_4/2\pi=-300$ Hz (con $D_2/2\pi=2.2$ MHz) son parámetros de simulación. Modo TM₁₁, espesor de 800 nm y diámetro de 238 µm.
6. **Kippenberg 2018** no da una fórmula explícita de $P_{th}$ (solo $g\bar n_c\sim\kappa/2$ y la escala $V_0/Q^2$). La guía la cita como fuente de "umbral". La LLE de la guía sí coincide con su Ec. 2.
7. **Hansson & Wabnitz 2016** no dan un criterio *numérico* de validez (solo el cualitativo: desintonía pequeña y $L_D,L_{NL}\gg L$). El cuantitativo ($\mathcal F\gg1$, dispersión por vuelta $\lesssim\pi$) es de Coen 2013. Hansson añade algo que la guía no dice: **en dispersión normal la P2-MI (period doubling) es típicamente la de menor umbral y solo la captura Ikeda**. Esto refuerza implementar Ikeda para el anillo con $\mathcal F\approx12$.
8. **Coen & Erkintalo:** la fórmula de $\Delta f$ es correcta (Ec. 3). Falta indicar en la guía que supone un solitón de cavidad en dispersión anómala, bombeo con $\Delta=X$ y acoplo crítico, con $\mathcal F=\pi/\alpha$. No aplica al anillo de 400 nm, que tiene dispersión normal.
9. **Convenciones distintas que hay que traducir al copiar fórmulas:** Hansson usa $\omega_\mu\approx\omega_0+D_1\mu+D_2\mu^2$ (su $D_2$ es la mitad del estándar). Chembo usa $\sigma=\omega_L-\omega_0$ y $\beta=-2\zeta_2/\Delta\omega_{tot}$ (equivale a $-d_2$). Pfeiffer 2017 y Kippenberg 2018 imprimen $D_{int}=\omega_\mu-(\omega_0-D_1\mu)$, con errata de signo. Moille 2019 imprime el Kerr sin la $i$ y $\delta_0$ en rad/s dentro de la ecuación en $t_R\partial_t$.

---

## LLE add-drop recomendada

Unidades SI. Convención $e^{-i\omega t}$ para el campo, $\phi$ es el ángulo en el marco que co-rota a $D_1$ y $D_2>0$ es dispersión anómala. Para la guía de 400 nm en agua, $D_2<0$ (normal).

### Ecuación dimensional
$$\boxed{\frac{\partial A}{\partial t}=-\Big[\frac{\kappa_0+\kappa_{ex1}+\kappa_{ex2}}{2}+i(\omega_0-\omega_p)\Big]A\;-\;i\,\mathcal F^{-1}_{\mu}\big[D_{int}(\mu)\,\hat A_\mu\big]\;+\;ig_K|A|^2A\;+\;\sqrt{\kappa_{ex1}}\,s_{in}}$$

- $A(\phi,t)=\sum_\mu a_\mu(t)e^{i\mu\phi}$ y $|a_\mu|^2$ es el número de fotones del modo $\mu$; $s_{in}=\sqrt{P_{in}/\hbar\omega_p}$. **Fuente:** Herr, Tikan & Kippenberg 2026, Ec. 12 y 50; Herr 2014 SI, Ec. 3 y 6; Kippenberg 2018, Ec. 2 ($\sqrt{\eta\kappa}s=\sqrt{\kappa_{ex}}s$).
- Dispersión: $D_{int}(\mu)=\omega_\mu-\omega_0-D_1\mu$, tabulado desde el FDE curvo (Moille 2019, Ec. 5). Con Taylor, $-i\mathcal F^{-1}[D_{int}\hat A]=i\frac{D_2}{2}\partial_\phi^2A-\frac{D_3}{6}\partial^3_\phi A+\dots=-i\sum_{j\ge2}\frac{D_j}{j!}(-i\partial_\phi)^jA$. **Fuente:** Herr–Tikan, Ec. 50 para $j=2$; Brasch 2016, Ec. 1, con el término en el lado izquierdo; la CME de Herr–Tikan (Ec. 44) fija el signo.
- Kerr: $g_K=\dfrac{\hbar\omega_0^2c\,n_2}{n_{eff}^2V_{eff}}$ con $V_{eff}=A_{eff}L$ (Herr–Tikan, Ec. 33). Herr 2014 (SI Ec. 4), Kippenberg 2018 y Chembo 2016 escriben $n_0^2$. Si se quiere *self-steepening*: $ig_K|A|^2A\to ig_K(1+\frac{iD_1}{\omega_0}\partial_\phi)|A|^2A$ (Brasch 2016, Ec. 1).
- Pérdidas totales: $\kappa=\kappa_0+\kappa_{ex1}+\kappa_{ex2}=\omega_0/Q_L$, con $\kappa_0=\alpha c/n_g$ (Herr–Tikan: $\kappa_0=\alpha L/T_R$). **Fuente add-drop:** Chembo 2016, sec. 2 ($Q_{ext}^{-1}=Q_{ext,t}^{-1}+Q_{ext,d}^{-1}$).
- Salidas: $s_{thr}=s_{in}-\sqrt{\kappa_{ex1}}A(\phi_0,t)$ (Herr–Tikan, Ec. 51) y $s_{drop}=\sqrt{\kappa_{ex2}}\,A$ (Chembo 2016, texto tras la Ec. 2). La fase global de la salida drop es irrelevante para la potencia. Potencias: $P=\hbar\omega|s|^2$.

### Ecuación normalizada
Variables (Herr–Tikan 2026, Ec. 52; equivalentes a Herr 2014 SI y Kippenberg 2018, Ec. 3):
$\tau=\kappa t/2$, $\Psi=\sqrt{2g_K/\kappa}\,A$, $\zeta_0=2(\omega_0-\omega_p)/\kappa$, $\eta=\kappa_{ex1}/\kappa$, $f=\sqrt{8\eta g_K/\kappa^2}\,s_{in}=\sqrt{P_{in}/P_{th}}$ (**factor 8 verificado**), $d_2=2D_2/\kappa$ y, en general, $\hat d(\mu)=2D_{int}(\mu)/\kappa$.
$$\boxed{\frac{\partial\Psi}{\partial\tau}=-(1+i\zeta_0)\Psi+i\frac{d_2}{2}\frac{\partial^2\Psi}{\partial\phi^2}+i|\Psi|^2\Psi+f\quad\Big(\text{general: }i\tfrac{d_2}{2}\partial_\phi^2\Psi\to-i\,\mathcal F^{-1}[\hat d(\mu)\hat\Psi_\mu]\Big)}$$
(Herr–Tikan, Ec. 53). Forma equivalente de Herr 2014 (SI Ec. 8), con $d_2^{H}=D_2/\kappa=d_2/2$ y $\theta=\phi/\sqrt{2d_2^{H}}$: $\;i\partial_\tau\Psi+\frac12\partial^2_\theta\Psi+|\Psi|^2\Psi=(\zeta_0-i)\Psi+if$.

### Resultados analíticos para validar el código (con su factor verificado)
- **Umbral de MI:** $f_{th}^2=1+(1-\zeta_0)^2$, mínimo $f^2=1$ en $\zeta_0=1$ (Herr–Tikan, Ec. 60). En unidades físicas:
  $$P_{th}=\frac{\hbar\omega_0\kappa^3}{8g_K\kappa_{ex1}}=\frac{\kappa^2n^2V_{eff}}{8\eta\,\omega_0c\,n_2}=\frac{\pi n^2V_{eff}}{4\eta\lambda n_2Q_L^2}$$
  (Herr 2014 SI, definición de $f$; Chembo 2016, Ec. 6; Kippenberg 2004 reducido con $C(\Gamma)=1$). El OPO estable requiere ≈1.54 $P_{th}$ (Herr–Tikan, texto tras la Ec. 61).
- **Primer par de bandas laterales** (solo con $D_2>0$): $\mu_{th}=\sqrt{\frac{\kappa}{D_2}(1+\sqrt{P_{in}/P_{th}-1})}$ (Herr–Tikan, Ec. 62).
- **Biestabilidad:** $\zeta_0>\sqrt3$; cúbica $\rho^3-2\zeta_0\rho^2+(\zeta_0^2+1)\rho=f^2$ (Herr–Tikan, Ec. 41; Coen & Erkintalo, Ec. 2).
- **Solitón aproximado** ($D_2>0$): $\Psi\simeq\Psi_0+\sqrt{2\zeta_0}\,e^{i\varphi_0}\,\mathrm{sech}\big(\sqrt{\zeta_0\kappa/D_2}\,\phi\big)$, con $\Psi_0\simeq f/\zeta_0^2-if/\zeta_0$ y $\cos\varphi_0=\sqrt{8\zeta_0}/(\pi f)$. En la convención de Herr 2014 el argumento es $\sqrt{\zeta_0/d_2^H}\,\phi$; en la de Herr–Tikan, $\sqrt{2\zeta_0/d_2}\,\phi$ (Herr 2014 SI, Ec. 11–13 y 16; Herr–Tikan, Ec. 70–74).
- **Existencia del solitón:** $\zeta_0^{max}=\pi^2f^2/8$ (Herr 2014 SI, Ec. 18; Herr–Tikan, Ec. 72; Coen & Erkintalo: $\pi^2X/8$).
- **Ancho del peine** (anómala, $\Delta=X$, acoplo crítico): $\Delta f=\frac{0.315}{1.763}\sqrt{2\gamma P_{in}\mathcal F/(\pi|\beta_2|)}$ (Coen & Erkintalo, Ec. 3).
- **Duración:** $\Delta t=\frac{1}{D_1}\sqrt{D_2/(\zeta_0\kappa)}$; para FWHM, multiplicar por 1.763 (Herr 2014 SI, Ec. 23).

### Validez y cuándo pasar a Ikeda
- LLE válida si $\mathcal F\gg1$ y $\sum_k\beta_kL\Delta\omega^k/k!\lesssim\pi$ (Coen 2013, texto tras la Ec. 3), con desintonía pequeña y $L_D,L_{NL}\gg L$ (Hansson & Wabnitz 2016, sec. 3; Herr–Tikan, texto tras la Ec. 56).
- **Anillo del proyecto:** con $R=100$ µm, $n_g=2.1$ y $Q_L=10^4$ queda FSR ≈ 227 GHz, $\kappa/2\pi\approx19.3$ GHz y $\mathcal F\approx12$. La pérdida por vuelta ($\approx2\pi/\mathcal F\approx0.5$) no es pequeña, así que la LLE es marginal. **Implementar también el mapa de Ikeda** (Coen 2013, Ec. 1–2; Hansson 2016, Ec. 1–2) con dos acopladores, uno para el bus y otro para el drop. Contrastar la CW con la Ec. 12 de Hansson (Airy no lineal) y buscar la P2-MI, que en dispersión normal suele tener el menor umbral (Hansson 2016, sec. 8).
- **Dispersión normal** ($D_2<0$): no hay excitación suave de peines. Solo *switching waves*, platicones o pulsos oscuros, que requieren AMX, bombeo pulsado o modulado, o condiciones iniciales particulares (Herr–Tikan, sec. "Normal dispersion"; Kippenberg 2018; Chembo 2016, sec. 4).

### Numérica recomendada
Split-step o RK4IP con la dispersión $D_{int}(\mu)$ en el espacio de Fourier y el Kerr en el espacio de $\phi$; N potencia de 2; de-aliasing ampliando N ×4 en el término no lineal; semilla de ruido de medio fotón por modo (Herr–Tikan, sec. "Numerical techniques"). Validar contra pyLLE (Moille 2019), revisando sus signos en el código actual por las erratas de las Ec. 4–5.
