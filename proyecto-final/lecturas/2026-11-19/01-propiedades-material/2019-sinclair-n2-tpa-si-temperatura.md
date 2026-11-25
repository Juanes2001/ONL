---
titulo: "Temperature dependence of the Kerr nonlinearity and two-photon absorption in a silicon waveguide at 1.55 µm"
autores: "Sinclair, G. F.; Tyler, N. A.; Sahin, D.; Barreto, J.; Thompson, M. G."
anio: 2019
revista: "Phys. Rev. Applied 11, 044084"
doi: "10.1103/PhysRevApplied.11.044084"
arxiv: "1809.00237"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/pdf/1809.00237"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [silicio, n2, beta_TPA, FCA, FOM, temperatura criogénica, SOI 220 nm]
relevancia_proyecto: media
---

# Sinclair et al. 2019: Si a 1.55 µm, n₂ = 5.2×10⁻¹⁸ m²/W y β_TPA = 0.76 cm/GW a 300 K

## Resumen (3–5 líneas)
Los autores miden la TPA y el Kerr de una guía SOI de 220 × 500 nm entre 5.5 y 300 K, a 1.551 µm, con pulsos de 4.9 ps. La TPA sale de la transmisión inversa frente a la potencia, medida en ambos sentidos para eliminar la asimetría de los acopladores. El Kerr sale del ensanchamiento por SPM, con la fase recuperada por Gerchberg–Saxton. A 300 K obtienen β_TPA = 0.76 cm/GW y n₂ = 5.2×10⁻¹⁸ m²/W (FOM = 0.44). A 5.5 K bajan a 0.42 cm/GW y 3.9×10⁻¹⁸ m²/W.

## Pregunta y contexto
¿Cómo cambian la TPA y el Kerr del Si en banda C al enfriar? Interesa para la fotónica cuántica integrada con detectores superconductores, por ejemplo la eficiencia de anuncio (heralding) de fuentes de pares de fotones.

## Plataforma / dispositivo
- Guía SOI strip de 220 nm × 500 nm, modo cuasi-TE, de 19.09 mm de longitud.
- Pérdida lineal de 2.4 dB/cm.
- Acopladores de red focalizados, ≈ 5 dB cada uno.
- Criostato Lakeshore CPX, de 5.5 a 300 K con estabilidad ≤ 0.1 K.

## Métodos
- **Láser:** PriTel de fibra, 4.9 ps FWHM (sech²), 50 MHz, 196 W de pico, 1551.8 nm. VOA de 30 a 0 dB en 20 pasos.
- **TPA:** ajuste de 1/T = P_in/P_out frente a la potencia media de entrada. La ordenada da la pérdida lineal y la pendiente da β_TPA. Medidas por pares en ambos sentidos, con la media geométrica (Apéndice B). 432 pares de barridos en total.
- **Kerr:** espectro OSA más algoritmo de Saxton–Gerchberg para recuperar la fase temporal. Se resta la SPM acumulada en las fibras (medida desacoplando el chip ~20 dB). Ajuste con el ansatz semianalítico, Ec. (A6).
- **Numérico:** diferencias finitas de primer orden de las Ecs. (A1) y (A3). Modo de Lumerical MODE Solutions. FCA según el modelo de Drude dependiente de T, Ec. (A7).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| β_TPA (300 K) | 0.761 | cm/GW | Tabla I, Fig. 4a |
| β_TPA (150 / 50 / 5.5 / 0 K) | 0.492 / 0.424 / 0.420 / 0.420 | cm/GW | Tabla I |
| n₂ (300 K) | 5.18×10⁻¹⁸ | m²/W | Tabla I (como 5.18 nm²/W), Fig. 4b |
| n₂ (150 / 50 / 5.5 / 0 K) | 4.03 / 3.86 / 3.86 / 3.86 ×10⁻¹⁸ | m²/W | Tabla I |
| σ_FCA usado (300 / 150 / 50 / 5.5 / 0 K) | 3.7 / 3.1 / 2.7 / 0.9 / 0.0 ×10⁻²² | m² | Tabla I (modelo de Drude, Ec. A7) |
| FOM = n₂/(λβ_TPA) | 0.44 (300 K); 0.59 (0 K) | — | Sec. V |
| Caída de TPA / Kerr entre 300 K y 5.5 K | 45 % / 25 % | — | Sec. IV |
| Ajuste de TPA (Ec. 3) | K_TA = 0.233, K_TO = 2.138; E_TA/k_B = 212 K; E_TO/k_B = 670 K | — | Sec. IV.A |
| Ajuste de Kerr (Ec. 6) | n₂(0) = 3.86×10⁻¹⁸ m²/W; E_ph/k_B = 576 K | — | Sec. IV.B |
| Parámetros de la Ec. A7 | n = 3.48, m_e* = 0.3m₀, m_h* = 0.4m₀ | — | Apéndice A |
| Bandgap de la Ec. 3 | E_gap(0) = 1.156 eV, β = 7.021×10⁻⁴ eV/K, δ = 1108 K; ħω = 0.797 eV | — | Sec. IV.A |

## Ecuaciones clave
NLSE con TPA y portadores, Ec. (1). E está en √(W/m²):
$$\frac{\partial E}{\partial z}=\Big(ik_0n_2-\frac{\beta_{\rm TPA}}{2}\Big)|E|^2E-\frac{\sigma_{\rm FCA}}{2}(1+i\mu)N_cE-\frac{\alpha}{2}E$$
Generación de portadores, Ec. (2):
$$\frac{\partial N_c}{\partial t}=\frac{\beta_{\rm TPA}}{2\hbar\omega}|E|^4-\frac{N_c}{t_c}$$
Forma en potencia, Ec. (A1), con |Ā|² en W:
$$\frac{\partial\bar A}{\partial z}=\Big(i\gamma-\frac{\alpha_{\rm TPA}}{2}\Big)|\bar A|^2\bar A-\frac{\sigma_{\rm FCA}}{2}(1+i\mu)\bar N_c\bar A-\frac{\alpha}{2}\bar A,\quad \gamma=\frac{k_0n_2}{A_{\rm eff}},\ \alpha_{\rm TPA}=\frac{\beta_{\rm TPA}}{A_{\rm eff}}$$
$$A_{\rm eff}=\frac{\left(\int|F|^2dxdy\right)^2}{\int_{\rm core}|F|^4dxdy}$$
El denominador se integra solo sobre el núcleo no lineal. Los portadores promediados con el modo están en la Ec. (A2), y la generación en la Ec. (A3), con $\bar\beta_{\rm TPA}=\beta_{\rm TPA}\int_{\rm core}|F|^6/(\int|F|^2)^3$.

Fase de salida, Ec. (A5): $\varphi(L,\tau)=\gamma\int_0^LP\,dz-\frac{\sigma_{\rm FCA}\mu}{2}\int_0^L\bar N_c\,dz$.

FCA de Drude, Ec. (A7):
$$\sigma_{\rm FCA}=\frac{q_e^3\lambda^2}{4\pi^2\epsilon_0c^3n}\Big(\frac{1}{m_e^{*2}\mu_e}+\frac{1}{m_h^{*2}\mu_h}\Big)$$
(Aquí μ_e y μ_h son movilidades, no el μ de la FCD.)

TPA frente a T, Ecs. (3)–(5): $\beta_{\rm TPA}=E_{\rm gap}(T)^{3/2}\sum_bK_b[F^b_+(T)+F^b_-(T)]$, con fonones TA y TO.

## Figuras clave
- **Fig. 1:** modelo de la potencia (0–6 W) y la fase (−2 a 10 rad) de salida frente al tiempo (±10 ps), para 18 W de pico (5 mW medios), y 1/T frente a la potencia (0–20 mW) para β_TPA de 0 a 1 cm/GW.
- **Fig. 3:** ajustes de 1/T a 300 K y 5.5 K, en los estados "on" y "off" del conmutador.
- **Fig. 4:** β_TPA (0–0.8 cm/GW) y n₂ (0–7×10⁻¹⁸ m²/W) frente a T (0–300 K).
- **Fig. 5:** espectros de salida (1.548–1.554 µm) para 0.02–9.95 mW, y fase reconstruida (0–4 rad) a 0.02, 3.46 y 9.95 mW.

## Limitaciones y advertencias de los autores
- El modelo de n₂(T) de la Ec. (6) es "purely empirical".
- Por debajo de 50 K hay más ruido por una resonancia mecánica del criostato.
- σ_FCA es una entrada del modelo (Drude), no un valor ajustado. El texto no da valores numéricos de μ ni de t_c.
- La FOM del Si mejora mucho hacia el MIR (4.4 a 2.2 µm, citado de otro trabajo).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Solo sirve para el **contraste Si/SiN**. Para una GNLSE de Si a 1550 nm a temperatura ambiente: n₂ = 5.2×10⁻¹⁸ m²/W, β_TPA = 7.6×10⁻¹² m/W (0.76 cm/GW), con γ complejo $\gamma=k_0n_2/A_{\rm eff}+i\beta_{\rm TPA}/(2A_{\rm eff})$ según la Ec. (A1).
- **Contraste con la guía:** los valores de la guía (n₂ = 5.2×10⁻¹⁸ m²/W, β_TPA = 0.76 cm/GW, FOM ≈ 0.44) **se confirman**. Con A_eff = 0.1 µm², γ ≈ 211 + 38i W⁻¹m⁻¹ y L_TPA = A_eff/(β_TPA P₀) ≈ 0.13 mm a 100 W, consistente con la guía.
- ⚠ El σ_FCA que usa este trabajo (3.7×10⁻²² m² a 300 K, modelo de Drude) es **~4 veces menor** que el de Lin 2007 (1.45×10⁻²¹ m², empírico a 1550 nm). Si se usa FCA para el Si, hay que declarar cuál.

## Frases textuales útiles
- "a nearly two-fold decrease in the two-photon absorption coefficient from 0.76 cm/GW at 300 K to 0.42 cm/GW at 5.5 K" (Resumen).
- "A smaller reduction in Kerr nonlinearity from 5.2 × 10−18 m2/W at 300 K to 3.9 × 10−18 m2/W at 5.5 K" (Resumen).
- "We stress that this model is purely empirical" (Sec. IV.B, sobre n₂(T)).

## Referencias que vale la pena seguir
- Q. Lin, O. J. Painter, G. P. Agrawal, Opt. Express 15, 16604 (2007). Su ref. [36], el modelo completo.
- L. Yin & G. P. Agrawal, Opt. Lett. 32, 2031 (2007). Su ref. [23], la NLSE de la Ec. (1).
- Q. Lin, J. Zhang, G. Piredda, R. W. Boyd, P. M. Fauchet, G. P. Agrawal, Appl. Phys. Lett. 91, 021111 (2007). Su ref. [32], la FOM de 4.4 a 2.2 µm.
- D. K. Schroder, R. N. Thomas, J. C. Swartz, IEEE J. Solid-State Circuits 13, 180 (1978). Su ref. [37], el modelo de FCA.
