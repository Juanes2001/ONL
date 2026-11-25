---
titulo: "Kerr-Nonlinearity Optical Parametric Oscillation in an Ultrahigh-Q Toroid Microcavity"
autores: "Kippenberg, Spillane, Vahala"
anio: 2004
revista: "Phys. Rev. Lett. 93, 083904"
doi: "10.1103/PhysRevLett.93.083904"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://authors.library.caltech.edu/records/rr1gf-49731/files/KIPprl04.pdf (repositorio institucional CaltechAUTHORS; versión publicada)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [umbral parametrico, OPO, Q^-2, toroide, SiO2, acoplo, K=Q0/Qex]
relevancia_proyecto: media
---

# Kippenberg, Spillane & Vahala 2004 — primer OPO Kerr en microcavidad y fórmula del umbral $\propto1/Q^2$

## Resumen (3–5 líneas)
Primer oscilador paramétrico Kerr en una microcavidad: toroides de SiO₂ de alta relación de aspecto (D/d > 15) pasan del régimen Raman al paramétrico porque se reduce $A_{eff}$ y se aplana la dispersión. Umbral récord de 170–174 µW de potencia lanzada en la fibra, eficiencia diferencial de 36 % y cociente idler/signal de 0.97 ± 0.03. Da la fórmula del umbral en función de $Q_0$, del acoplo $K$ y del desajuste $\Delta\omega$.

## Pregunta y contexto
¿Se puede obtener oscilación paramétrica por $\chi^{(3)}$ (y no Raman ni Brillouin) en una microcavidad on-chip?

## Plataforma / dispositivo
| Parámetro | Valor | Dónde |
|---|---|---|
| Material / geometría | toroide de SiO₂ sobre chip; diámetro principal D ≈ 50–67 µm, diámetro menor d = 3.8–10 µm | texto, Figs. 1–2 |
| $n_2$ | $2.2\times10^{-20}$ m²/W | texto |
| $Q_0$ | $0.5\times10^8$ (dispositivo de la Fig. 3); $1.25\times10^8$ (umbral mínimo); $10^8$ en la Fig. 1 | texto |
| Acoplo | fibra *taper*, alta idealidad | texto |
| Bomba | ~1550 nm (Fig. 3: bomba en 1565 nm); signal e idler separados 2×FSR (2 × 7.6 nm) | Fig. 3 |
| $A_{eff}$ | ~2–10 µm² según d (FEM; definición de la ref. 19: $A_{eff}=(\int|E|^2dA)^2/\int|E|^4dA$) | Fig. 2 |

## Métodos
Experimento de umbral frente a la separación taper-toroide (Fig. 4) y teoría de ganancia paramétrica (Stolen–Bjorkholm) igualada a las pérdidas de la cavidad cargada.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Umbral mínimo medido (Fig. 3/4) | 339 | µW | texto, Fig. 4 |
| Umbral más bajo | 170 (D/d ≈ 16, d = 4 µm, $Q_0=1.25\times10^8$, $\Delta\omega/2\pi=18$ MHz) | µW lanzados | texto |
| Eficiencia diferencial | 17 % (idler); 34–36 % (signal + idler) | — | texto, resumen |
| Idler/signal | 0.97 ± 0.03 | — | texto |
| Acoplo de umbral mínimo (desintonía óptima) | $K_{min}=0.5$, $T_{min}=1/9$ | — | texto |
| $\Delta\omega_{opt}$ | $3\omega/Q_0$ (11.6 MHz para el $Q$ medido); inferido 24 MHz | rad/s | texto |
| Ancho de ganancia paramétrica | $\Omega=4\frac{c}{n}\gamma P$ con $\gamma=\frac{\omega}{c}\frac{n_2}{A_{eff}}$ ($P$ circulante) | rad/s | texto |

## Ecuaciones clave
- **Umbral (ecuación sin número en el texto, p. 083904-1)**, transcrito del PDF:
  $$P_t^{Kerr}=\frac{\omega_0^2Q_0^{-2}(1+K)^2+(\Delta\omega/2)^2}{\gamma\,\Delta\omega\,\frac{c}{n_{eff}}}\;\frac{C(\Gamma)\,\pi^2R\,n_{eff}}{2\lambda_0}\;\frac{(K+1)^2}{Q_0K}$$
  con $K\equiv Q_0/Q_{ex}$ (sobreacoplado si $K>1$, crítico si $K=1$), $\Delta\omega=2\omega_p-\omega_S-\omega_I$ (desajuste de energía de los modos fríos), $R$ el radio principal, $C(\Gamma)\in[1,2]$ la corrección por acoplo de modos CW/CCW (retrodispersión) y $P_t$ la potencia en la guía.
- Ancho de ganancia: $\Omega=4\frac{c}{n}\gamma P$.
- Transmisión: $T=((1-K)/(1+K))^2$. Eficiencia diferencial: $\eta=2(1+K^{-1})^{-2}$.

## Figuras clave
- Fig. 1: mapa Raman/paramétrico en el plano $K$–$\Delta\omega/2\pi$ (0–100 MHz), con el umbral en color (50–500 µW). D = 50 µm, d = 4 µm, $Q_0=10^8$.
- Fig. 2: $A_{eff}$ frente al diámetro menor (0–50 µm) para D = 50 µm, modos TE y TM.
- Fig. 3: espectro OPO (1550–1600 nm) e idler frente a signal.
- Fig. 4: umbral (300–750 µW) frente al gap (−0.3 a 0.3 µm), con ajuste teórico.

## Limitaciones y advertencias de los autores
Toroide de SiO₂ (no guía integrada); la fórmula depende del desajuste $\Delta\omega$ (dispersión) y de $C(\Gamma)$.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Verificación pedida.** La fórmula que la guía atribuye a este PRL, $P_{th}\approx1.54(\pi/2)(Q_{ex}/2Q_L)n^2V_{eff}/(n_2\lambda Q_L^2)$, **no aparece en el PRL de 2004**. El PRL da la expresión de arriba, sin el factor 1.54. La forma con 1.54 corresponde, hasta donde recuerdo y **sin verificar aquí**, a Kippenberg, Holzwarth & Diddams, Science 332, 555 (2011). El 1.54 es el factor de "OPO estable" frente al inicio de la MI (Matsko 2005, según Herr, Tikan & Kippenberg 2026).
- **Reducción del PRL (derivación propia).** Minimizando en $\Delta\omega$, el primer factor vale $\kappa=(1+K)\omega_0/Q_0$ en $\Delta\omega=2\kappa$, lo que reproduce $\Delta\omega_{opt}=3\omega/Q_0$ para $K=0.5$. Con $Q_L=Q_0/(1+K)$, $\eta=K/(1+K)$, $V_{eff}=2\pi RA_{eff}$ y $\gamma=\omega n_2/(cA_{eff})$ queda
  $$P_{th}=C(\Gamma)\,\frac{\pi n_{eff}^2V_{eff}}{4\eta\lambda n_2Q_L^2},$$
  **idéntica a la fórmula de la guía con $C(\Gamma)=1$, para cualquier $\eta$**. En acoplo crítico ($\eta=1/2$) da $(\pi/2)n^2V_{eff}/(n_2\lambda Q_L^2)$.
- **Diferencia en acoplo crítico:** PRL 2004 frente a la guía, factor $C(\Gamma)$ (1–2; 1 sin retrodispersión). Fórmula "1.54" frente a la guía, factor **1.54 exacto**, y también para cualquier $\eta$, porque $Q_{ex}/(2Q_L)=1/(2\eta)$.
- La "discrepancia de ~1.5" que la guía lista como pendiente queda explicada: es el factor de OPO estable, no un error de la derivación LLE. Para el anillo en agua ($Q_L=10^4$, $R=100$ µm, $A_{eff}=1$ µm², $n_g=2.1$): 117 W (inicio de MI, acoplo crítico) frente a ≈180 W (OPO estable); en add-drop simétrico ($\eta=1/3$), 176 W frente a ≈271 W.
- El mínimo de umbral a $Q_0$ fijo está en $K=0.5$ (subacoplado), no en acoplo crítico. A $Q_L$ fijo, $P_{th}\propto1/\eta$.

## Frases textuales útiles
- "By equating parametric gain and microcavity loss (as determined by the loaded Q factor), the threshold pump power necessary in the waveguide is obtained" (p. 1).
- "At the optimum frequency detuning ... the minimum threshold occurs undercoupled for $K_{min}\approx0.5$ with finite pump transmission ($T_{min}=1/9$)" (p. 3).

## Referencias que vale la pena seguir
- Stolen & Bjorkholm, IEEE JQE 18, 1062 (1982): ganancia paramétrica.
- Kippenberg, Spillane & Vahala, Opt. Lett. 27, 1669 (2002): acoplo de modos CW/CCW, origen de $C(\Gamma)$.
- Savchenkov et al., PRL 93, 243905 (2004): OPO en CaF₂, publicado casi simultáneamente.
