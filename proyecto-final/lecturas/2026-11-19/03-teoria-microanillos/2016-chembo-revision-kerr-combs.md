---
titulo: "Kerr optical frequency combs: theory, applications and perspectives"
autores: "Chembo"
anio: 2016
revista: "Nanophotonics 5, 214–230"
doi: "10.1515/nanoph-2016-0013"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://chembolab.umd.edu/files/2019/07/2016_Nanophotonics_Review_Kerr_combs.pdf (versión publicada, CC BY-NC-ND 3.0, sitio del autor)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [CME, LLE, add-drop, Q_ext,d, umbral, P_min, rolls, solitones oscuros, platicones, dispersion normal, QLE]
relevancia_proyecto: alta
---

# Chembo 2016 — revisión de peines Kerr con **configuración add-drop explícita** y umbral $P_{min}$

## Resumen (3–5 líneas)
Revisión de peines Kerr: plataformas (WGMR cristalinos con $Q\sim10^9$, anillos integrados con $Q\sim10^6$), configuraciones de acoplo *add-through* y **add-drop**, modelos espectrotemporal (CME, Ec. 1) y espaciotemporal (LLE, Ec. 2–3), ecuaciones de Langevin cuánticas, tipos de solución (rolls, solitones brillantes, moléculas, solitones oscuros, platicones, breathers, caos) y aplicaciones. Da el umbral mínimo absoluto (Ec. 6).

## Pregunta y contexto
Síntesis de la teoría y la experimentación de peines Kerr hasta 2015.

## Plataforma / dispositivo
- Simulaciones de la Fig. 5: resonador de CaF₂ en *add-through*, $a=2.5$ mm, λ = 1550 nm, $Q_{int}=4Q_{ext}=10^9$, $n_g=1.43$, $g_0=2\pi\times60$ µHz, FSR 13.35 GHz, $|\zeta_2|=2\pi\times2.9$ kHz (anómala y normal).
- Estados de la Fig. 5: rolls ($P=2.5$ mW, $\sigma=-\Delta\omega_{tot}/2$); solitón brillante (3.5 mW, $\sigma=-\Delta\omega_{tot}$); **solitón oscuro (5.3 mW, $\sigma=-1.25\Delta\omega_{tot}$, GVD normal)**; **platicón (17.3 mW, $\sigma=-3\Delta\omega_{tot}$, GVD normal)**; caos (15 mW).
- Valores típicos: anillos integrados con $Q\sim10^6$ y FSR en el rango de THz.

## Métodos
Revisión: CME, LLE espaciotemporal (equivalencia exacta, ref. 14 Chembo & Menyuk 2013) y split-step Fourier para la LLE.

## Resultados principales
| Magnitud | Valor / expresión | Dónde |
|---|---|---|
| Pérdidas add-drop | $Q_{ext}^{-1}=Q_{ext,t}^{-1}+Q_{ext,d}^{-1}$; $Q_{tot}^{-1}=Q_{in}^{-1}+Q_{ext}^{-1}$ | sec. 2 |
| Umbral mínimo absoluto | Ec. 6 (vale para "any type of comb") | sec. 4.1 |
| Orden de magnitud | WGMR mm con $Q\sim10^9$: pocos mW; anillo de Si₃N₄ submm con $Q\sim10^6$: ~1 W | sec. 4.1 |
| Número de rolls | $l_{th}=[2|(\alpha-2)/\beta|]^{1/2}=[2|(\sigma+\Delta\omega_{tot})/\zeta_2|]^{1/2}$ | sec. 4.1 |
| Bifurcación supercrítica/subcrítica de los rolls (anómala) | $\alpha<41/30$ / $\alpha>41/30$ | sec. 4.1 |
| Dispersión normal | rolls posibles solo "under very marginal conditions (typically, very large detuning)"; soluciones estacionarias: rolls, solitones oscuros (aislados o coexistentes) y breathers; los oscuros requieren condiciones iniciales particulares | sec. 4 |

## Ecuaciones clave
**Convención de signos distinta a la de Herr:** $\sigma=\omega_L-\omega_0$ (desintonía láser menos resonancia), $l=\ell_0-\ell$ en el texto (ojo, signo invertido respecto de la Fig. 2) y $\omega_l=\omega_0+\sum_k(\zeta_k/k!)l^k$, con $\zeta_1=\Omega_{FSR}$ y $\zeta_2$ la GVD.
- Ganancia Kerr: $g_0=n_2c\hbar\omega_0^2/(n_0^2V_{eff})$ (rad/s); $\gamma=\omega_0n_2/(cA_{eff})$.
- Ec. 1 (CME): $\dot A_l=-\frac12\Delta\omega_{tot}A_l+i[\sigma-\sum_{k\ge2}\frac{\zeta_k}{k!}l^k]A_l+ig_0\sum\delta(m-n+p-l)A_mA_n^*A_p+\delta(l)\sqrt{\Delta\omega_{ext,t}}A_{in}$, con $A_{in}=\sqrt{P/\hbar\omega_L}$ y $|A_l|^2$ = fotones.
- **Ec. 2 (LLE espaciotemporal):** $\dfrac{\partial\mathcal A}{\partial t}=-\frac12\Delta\omega_{tot}\mathcal A+i\sigma\mathcal A+iv_g\sum_{k\ge2}(i\Omega_{FSR})^k\frac{\beta_k}{k!}\frac{\partial^k\mathcal A}{\partial\theta^k}+ig_0|\mathcal A|^2\mathcal A+\sqrt{\Delta\omega_{ext,t}}A_{in}$, con $\beta_k=-[v_g(-\Omega_{FSR})^k]^{-1}\zeta_k$ y $\theta\in[-\pi,\pi]$.
- **Salidas:** *add-through*, $\mathcal A_{out}=\sqrt{\Delta\omega_{ext,t}}\mathcal A-A_{in}$; **add-drop, $\mathcal A_{out}=\sqrt{\Delta\omega_{ext,d}}\,\mathcal A$** (puerto drop). Potencias: $\mathcal E=\sqrt{\hbar\Omega_L/T_{FSR}}\mathcal A$ y $\mathcal E_{out}=\sqrt{\hbar\Omega_L}\mathcal A_{out}$ (en W).
- **Ec. 3 (normalizada):** $\dfrac{\partial\psi}{\partial\tau}=-(1+i\alpha)\psi-i\dfrac{\beta}{2}\dfrac{\partial^2\psi}{\partial\theta^2}+i|\psi|^2\psi+F$, con $\psi=\sqrt{2g_0/\Delta\omega_{tot}}\,\mathcal A$, $\tau=\Delta\omega_{tot}t/2$, **$\alpha=-2\sigma/\Delta\omega_{tot}$** (equivale a $\zeta_0$ de Herr), **$\beta=-2\zeta_2/\Delta\omega_{tot}$** (normal si $\beta>0$; equivale a $-d_2$ de Herr–Tikan) y $F=\sqrt{8g_0\Delta\omega_{ext,t}/\Delta\omega_{tot}^3}\sqrt{P/\hbar\Omega_0}$ (equivale a $f$ de Herr con $\eta=\Delta\omega_{ext,t}/\Delta\omega_{tot}$).
- **Ec. 6 (umbral mínimo):** $P_{min}=\dfrac{\hbar\omega_L}{8g_0}\dfrac{\Delta\omega_{tot}^3}{\Delta\omega_{ext,t}}=2\pi a\dfrac{\omega_L^2}{8\gamma v_g^2}\dfrac{Q_{ext,t}}{Q_{tot}^3}$.

## Figuras clave
- Fig. 4: configuraciones (a) add-through y (b) **add-drop**, con $Q_{in}$, $Q_{ext,t}$ y $Q_{ext,d}$.
- Fig. 5: soluciones espaciales y espectros (±100 modos): rolls, solitón, molécula, **oscuro**, **platicón**, caos.

## Limitaciones y advertencias de los autores
Se supone degeneración espacial y de pérdidas (iguales para todos los modos); la revisión se limita a GVD de segundo orden en la sec. 4.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Es la única fuente del grupo con add-drop explícito.** Confirma la estructura de la guía: pérdidas totales $\Delta\omega_{tot}=\Delta\omega_{in}+\Delta\omega_{ext,t}+\Delta\omega_{ext,d}$, bombeo con $\sqrt{\Delta\omega_{ext,t}}$ y salida drop $\sqrt{\Delta\omega_{ext,d}}\,\mathcal A$. La salida through tiene signo global opuesto al de Herr ($\sqrt{\kappa}A-A_{in}$ frente a $s_{in}-\sqrt\kappa A$), lo que es irrelevante para la potencia.
- **Umbral, Ec. 6, primera forma:** con $\Delta\omega_{ext,t}=\eta\Delta\omega_{tot}$ da $P=\hbar\omega\kappa^2/(8g_0\eta)=\pi n_0^2V_{eff}/(4\eta\lambda n_2Q^2)$, **idéntica a la fórmula de la guía** (sin el factor 1.54). La segunda forma usa $v_g$ en lugar de $c/n_0$, lo que respalda el uso de $n_g$ como orden de magnitud que hace la guía.
- **Dispersión normal:** solitones oscuros y platicones existen pero requieren condiciones iniciales particulares (excitación dura); los rolls solo con desintonía muy grande.
- **Convención:** al copiar fórmulas de Chembo, invertir el signo de la desintonía ($\alpha=\zeta_0$, pero $\sigma=-(\omega_0-\omega_L)$) y tomar $\beta=-d_2$.

## Frases textuales útiles
- "The add-drop configuration uses one coupler to pump the resonator (quality factor $Q_{ext,t}$) and another to retrieve the comb signal at the drop port (quality factor $Q_{ext,d}$). This configuration allows to obtain an output signal that is truly proportional to the intra-cavity field, but ... it has the disadvantage to increase the coupling losses" (sec. 2).
- "It can also be demonstrated that $P_{min}$, which is proportional to $V_{eff}/Q^2$, is with an excellent approximation the absolute minimum value needed to excite any type of comb" (sec. 4.1).

## Referencias que vale la pena seguir
- Chembo & Menyuk, PRA 87, 053852 (2013): equivalencia CME–LLE.
- Godey et al., PRA 89, 063814 (2014): estabilidad en dispersión anómala y normal.
- Coillet et al., IEEE Photon. J. 5, 6100409 (2013): Turing y solitones claros y oscuros.
- Lobanov et al., Opt. Express 23, 7713 (2015): platicones.
- Chembo & Yu, PRA 82, 033801 (2010): CME.
