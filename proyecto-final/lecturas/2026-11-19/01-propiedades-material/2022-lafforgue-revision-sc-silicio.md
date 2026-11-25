---
titulo: "Supercontinuum generation in silicon photonics platforms"
autores: "Lafforgue, C.; Montesinos-Ballester, M.; Dinh, T.-T.-D.; Le Roux, X.; Cassan, E.; Marris-Morini, D.; et al. (con Alonso-Ramos y Vivien)"
anio: 2022
revista: "Photonics Res. 10(3), A43–A56"
doi: "10.1364/PRJ.445304"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "http://web.archive.org/web/20240221000635/https://www.researching.cn/ArticlePdf/m00072/2022/10/3/03000A43.pdf (PDF del coeditor Chinese Laser Press, archivado en Wayback; también en HAL hal-04455040, bloqueado por un anti-bot)"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [revisión, supercontinuo, Si, SiGe, Ge, SiNx, GNLSE, coherencia, OWB, dispersión normal, tabla comparativa]
relevancia_proyecto: alta
---

# Lafforgue et al. 2022: revisión de SC en Si, SiGe/Ge y SiNx, con la teoría de la GNLSE y una tabla comparativa

## Resumen (3–5 líneas)
La revisión resume las aplicaciones del SC (espectroscopía, OCT, comunicaciones, f-2f) y la teoría: GNLSE, SPM, GVD, coherencia |g₁₂|, régimen normal con rompimiento de onda óptico (OWB), régimen anómalo con fisión de solitones y DW, e inestabilidad de modulación (MI). Después repasa el estado del arte en Si (SOI, SOS, suspendido, diseños de ancho variable), Ge/SiGe (hasta 3–13 µm) y SiNx (hasta dos octavas en el visible y el NIR). La Tabla 1 compara las plataformas: ventana, α, γ, ancho, duración y potencia pico.

## Pregunta y contexto
¿Qué plataforma compatible con Si conviene para el SC en cada ventana espectral, y qué limita cada una (TPA, absorción del BOX, dislocaciones, enlaces N–H)?

## Plataforma / dispositivo
Revisión. Casos de SiNx destacados:
- **[67] (Lafforgue 2020):** SiNx rico en N, 600 nm × 1200 nm, cladding de aire, < 1 dB/cm. Bombeo a 1.2 µm, 130 fs, 1 MHz, pocos µW medios. SC de 400 a 1600 nm (dos octavas), coherencia simulada ≈ 1.
- **[69] (Porcel 2017):** Si₃N₄ estequiométrico bombeado en telecom (1.56 µm), 120 fs. SC de 0.53 a 2.6 µm.
- **[70] (Grassani 2019):** SiNx de < 1 dB/cm bombeado a 2.09 µm, 78 fs. SC de 1.3 a 4 µm, con DW eficiente hacia el MIR.
- **[72] (Tagkoudi 2021):** guía sin cladding a 2.1 µm, anómala en TE y normal en TM. El TM da SC suave por SPM, apto para compresión.

## Métodos
Revisión. Incluye simulaciones ilustrativas de la GNLSE (Fig. 2: régimen normal con OWB; fisión de un solitón de orden 5 con β₃ y β₄).

## Resultados principales
**Tabla 1, transcrita** (α va con la λ de medida entre paréntesis):

| Plataforma | Ventana (µm) | α (dB/cm) (λ) | γ (W⁻¹m⁻¹) | Ancho observado (µm) | Duración (fs) | Potencia pico (W) | Ref. |
|---|---|---|---|---|---|---|---|
| SOI | 1.2–4 | N/A | 220 | 1.1–2.8 | 70 | 11 | [48] |
| SOI | 1.2–4 | ~1.5 (1.9 µm) | 140 | 1.06–2.4 | ~50 | ~320 | [39] |
| SOS | 1.2–6 | ~5 (3.7 µm) | ~10 | 2–6 | 320 | 1820 | [43] |
| Si suspendido | 1.2–8 | ~2 (3.2 µm) | ~10 | 2.5–7 | 220 | N/A | [41] |
| Si suspendido | 1.2–8 | ~5 (4 µm) | N/A | 2–5 | 300 | 42 000 | [44] |
| SiGe | 1.8–14 | ~0.5 (8 µm) | ~0.5 | 3–13 | 220 | 2600 | [53] |
| SiGe | 1.8–14 | ~1 (4.6 µm) | ~1.6 | 3.39–6.2 | 200 | 3300 | [50] |
| **SiNx** | 0.25–4 | ~0.5 (1.3 µm) | ~1 | 0.4–1.6 | 130 | 3800 | [67] |
| **SiNx** | 0.25–4 | ~0.5 (1.56 µm) | ~1 | 0.53–2.6 | 120 | ~17 000 | [69] |
| **SiNx** | 0.25–4 | ~0.2 (2.09 µm) | N/A | 1.3–4 | 78 | 6800 | [70] |

Otros datos del texto:

| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| n₂ del Si | ≈ 6.3×10⁻¹⁸ | m²/W | Sec. 4, Fig. 3 |
| n del Si y del SiO₂ a 1.5 µm | 3.48 y 1.45 | — | Sec. 4 |
| γ típico en guías de Si | ~100 | W⁻¹m⁻¹ | Sec. 4 |
| Ventana del Si | 1.1–8.5 µm; borde inferior efectivo de 2.2 µm por la TPA | µm | Sec. 4 |
| n₂ del SiNx estequiométrico ("usually considered") | ~2.4×10⁻¹⁹; depende de la estequiometría (más Si, más n₂) | m²/W | Sec. 6 |
| Borde de absorción del SiNx | ~230 nm; transparente hasta ~7 µm; la TPA solo ocurre en el UV y parte del visible | — | Sec. 6 |
| Pérdidas del SiNx | < 1 dB/cm; absorción N–H cerca de 1500 nm en películas ricas en N | — | Sec. 6 |
| Criterio de SC coherente en régimen anómalo | N ≪ 16 (L_fis ≪ L_MI,ruido ~16 L_nl) | — | Sec. 3.B.2 |
| Distancia de MI inducida por SPM (gaussiano) | L_MI,SPM = √(2L_dL_nl) | — | Sec. 3.B.2 |
| SOI coherente [39] | 1–2.4 µm, bombeo a 1.9 µm, 50–100 fs, 3.6 mW medios, 200 MHz, coherencia > 95 % | — | Sec. 4.A |

## Ecuaciones clave
Campo, Ec. (1): $E=\tfrac12A(z,t)F(x,y)e^{i(\beta_0z-\omega_0t)}+{\rm c.c.}$, es decir, convención e^{−iω₀t}.

GNLSE, Ec. (2):
$$\frac{\partial A}{\partial z}+\frac{\alpha}{2}A-i\sum_{k\ge2}\frac{\beta_k i^k}{k!}\frac{\partial^kA}{\partial T^k}=i\gamma\Big(1+i\tau_s\frac{\partial}{\partial T}\Big)\Big[(1-f_r)|A|^2A+f_rA\int_0^\infty h_r(T')|A(z,T-T')|^2dT'\Big]$$
con $\gamma=\omega_0n_2/(cA_{\rm eff})$, T = t − z/v_g y τ_s el choque. Los signos se verificaron contra la imagen de la página A44.

- n = n₀ + n₂I, Ec. (3); L_nl = 1/(γP₀); L_d = T₀²/|β₂|; D = −(2πc/λ²)β₂ (en el texto, D = −ω₀²β₂/(2πc)).
- Coherencia, Ec. (4): $|g_{12}(\omega)|=\dfrac{|\langle\tilde A_1^*(\omega)\tilde A_2(\omega)\rangle|}{\sqrt{\langle|\tilde A_1|^2\rangle\langle|\tilde A_2|^2\rangle}}$.
- Orden del solitón, Ec. (5): $N=\sqrt{L_d/L_{nl}}=\sqrt{\gamma P_0T_0^2/|\beta_2|}$. Solitones tras la fisión, Ec. (6): $P_j=P_0(2N-2j+1)^2/N^2$ y $T_j=T_0/(2N-2j+1)$.
- Fase de la DW, Ec. (7): $\beta(\omega_{DW})-\beta(\omega_s)-(\omega_{DW}-\omega_s)/v_{g,s}-\gamma P_s/2=0$.

## Figuras clave
- **Fig. 1:** esquema de SPM y GVD.
- **Fig. 2:** simulaciones de la GNLSE: (a) régimen normal con OWB; (b) fisión de un solitón de orden 5 con β₃ y β₄, y el gráfico de desfase de la Ec. (7) que predice las DW.
- **Fig. 3:** n₂ de los materiales (Si, Ge, SiGe, SiNx, SiO₂) sobre su ventana de transparencia. La altura de cada caja es la incertidumbre.
- **Fig. 4:** SC en SOI [39], SOS [40] y Si suspendido [41].
- **Fig. 6:** SiGe de índice gradual, de 3 a 13 µm.
- **Fig. 7:** SC de dos octavas en SiNx rico en N [67], en espiral frente a guía recta. La espiral pierde potencia más allá de 1400 nm por la absorción N–H.

## Limitaciones y advertencias de los autores
- El cuello de botella es la fuente de bombeo: láseres pulsados voluminosos de MHz frente a los > 10 GHz que pedirían las comunicaciones. El SC coherente pide kW de pico, cientos de fs, más de 10 GHz y bajo RIN.
- El n₂ del SiNx "is difficult to give a precise value, as it strongly depends on the stoichiometry".
- El Raman "is usually negligible in integrated waveguides".

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **GNLSE:** justifica el modelo base (Ec. 2) con f_r ≈ 0 en guías integradas, y la estrategia de régimen normal: SPM + OWB, espectro plano y coherente, sin MI. Para realzar el OWB conviene un |β₂| grande (L_d corto).
- **Validación:** la fila [69] (Si₃N₄ estequiométrico, 1.56 µm, 120 fs, ~17 kW, γ ~1 W⁻¹m⁻¹, 0.53–2.6 µm) es el caso de referencia más cercano en bombeo, pero es anómalo. Para la dispersión normal a 1550 nm, el criterio de coherencia es el del régimen normal (sin MI).
- **Contraste con la guía:** la guía la describe como "la comparación Si/SiN en un solo texto", y **la Tabla 1 sí existe** y la contiene. Pero:
  1. Lafforgue usa n₂(Si) ≈ **6.3×10⁻¹⁸ m²/W**, no los 5.2×10⁻¹⁸ m²/W de Sinclair que usa la guía;
  2. para el SiN da n₂ ≈ 2.4×10⁻¹⁹ m²/W, el valor "clásico";
  3. la tabla da γ(SiN) ~1 W⁻¹m⁻¹ y γ(Si) de 140 a 220 W⁻¹m⁻¹.

  Coherente con la guía en orden de magnitud.

## Frases textuales útiles
- "this scenario has the great advantage of imparting a highly coherent spectrum, since it is not sensitive to noise because MI is absent" (Sec. 3.B.1, régimen normal).
- "a value of n2,SiN ∼2.4 × 10−19 m2/W is usually considered for stoichiometric Si3N4 in the near-IR region" (Sec. 6).
- "This phenomenon is predominant in optical fibers, but it is usually negligible in integrated waveguides" (Sec. 3, sobre el Raman).
- "it can be considered that the condition N ≪ 16 is adequate for coherent SCG" (Sec. 3.B.2).

## Referencias que vale la pena seguir
- J. M. Dudley, G. Genty, S. Coen, Rev. Mod. Phys. 78, 1135 (2006). Teoría del SC.
- M. A. G. Porcel et al., "Two-octave spanning supercontinuum generation in stoichiometric silicon nitride waveguides pumped at telecom wavelengths", Opt. Express 25, 1542 (2017), ref. [69].
- C. Lafforgue et al., "Broadband supercontinuum generation in nitrogen-rich silicon nitride waveguides using a 300 mm industrial platform", Photonics Res. 8, 352 (2020), 10.1364/PRJ.379555, ref. [67].
- D. Grassani et al., "Mid infrared gas spectroscopy using efficient fiber laser driven photonic chip-based supercontinuum", Nat. Commun. 10, 1553 (2019), ref. [70].
- E. Tagkoudi, C. G. Amiot, G. Genty, C.-S. Brès, "Extreme polarization-dependent supercontinuum generation in an uncladded silicon nitride waveguide", Opt. Express 29, 21348 (2021), ref. [72].
- J. P. Epping et al., Opt. Express 23, 19596 (2015). SC de más de 495 THz, ref. [68].
- L. Zhang et al., Nanophotonics 3, 247 (2014). n₂ del grupo IV, ref. [35].
- N. Singh et al., Light Sci. Appl. 7, 17131 (2018). SOI coherente de 1.06 a 2.4 µm, ref. [39].
