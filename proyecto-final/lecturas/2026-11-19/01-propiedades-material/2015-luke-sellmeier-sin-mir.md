---
titulo: "Broadband mid-infrared frequency comb generation in a Si3N4 microresonator"
autores: "Luke, K.; Okawachi, Y.; Lamont, M. R. E.; Gaeta, A. L.; Lipson, M."
anio: 2015
revista: "Opt. Lett. 40(21), 4823–4826"
doi: "10.1364/OL.40.004823"
arxiv: "—"
acceso: "LEÍDO COMPLETO (PDF descargado por Juanes)"
url_leida: "bibliografia/papers/leidos/2026-11-19/luke2015.pdf"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [Sellmeier, Si3N4, índice de refracción, elipsometría, 0.31-5.5 µm, MIR, peine Kerr, recocido cíclico, absorción de hidrógeno, eta_abs]
relevancia_proyecto: alta
---

# Luke et al. 2015: Sellmeier del Si₃N₄ LPCVD recocido, válido de 310 a 5504 nm (ec. 1), y peine MIR de 2.3 a 3.5 µm con Q = 1.0×10⁶

## Resumen (3–5 líneas)
Con J.A. Woollam miden por elipsometría (193 nm–33 µm) una película de **340 nm de Si₃N₄ LPCVD recocida 3 h a 1200 °C** sobre 3.1 µm de SiO₂ térmico, y ajustan una **ecuación de Sellmeier de dos términos (ec. 1), válida de 310 a 5504 nm con λ en nm**. El segundo polo (≈ 1.24 mm) incorpora la influencia del pico de absorción del Si₃N₄ cerca de 10 µm, que modifica el índice incluso en telecomunicaciones. Con depósito y recocido cíclicos (3 capas de ~300 nm, 1200 °C/3 h entre capas) y zanjas de aislamiento de grietas fabrican anillos de **950 nm × 2.7 µm**, R = 230 µm, con **Q = 1.0×10⁶ a 2.6 µm**, y generan un peine de **2.3 a 3.5 µm** (FSR de 99 GHz, umbral de 80 mW, bombeo de 500 mW).

## Pregunta y contexto
- Los peines MIR en microrresonadores necesitan GVD anómala; en el MIR la dispersión de guía es débil y la del material, normal y fuerte (p. 4823).
- Las propiedades ópticas del Si₃N₄ estaban caracterizadas en el NIR y más abajo (Bååk 1982 [15], Philipp 1973 [16]), pero en el MIR se extrapolaban desde el rango del elipsómetro. Un Sellmeier solo vale en la zona transparente si incluye todas las resonancias que contribuyen; el pico de absorción del Si₃N₄ cerca de 10 µm no estaba incluido (p. 4823).
- Segundo problema: absorción por hidrógeno atrapado (enlaces N–H, Si–H, O–H) en el MIR.

## Plataforma / dispositivo
- **Muestra para el Sellmeier:** 340 nm de Si₃N₄ sobre 3.1 µm de SiO₂ térmico sobre Si; LPCVD y recocido de 3 h a 1200 °C. Muestras de control: Si desnudo y 4.6 µm de SiO₂ térmico sobre Si (para aislar las capas) (p. 4823–4824).
- **Anillo del peine:** Si₃N₄ LPCVD a 800 °C, **950 nm** en 3 capas de ~300 nm con recocido a 1200 °C en Ar durante 3 h entre capas; obleas pulidas por ambas caras (con una sola cara, el recocido arquea la oblea hasta 170 µm en 4″). Óxido térmico inferior de 4.5 µm, zanjas de aislamiento de grietas con punta de diamante [17]. 500 nm de óxido HTO, grabado del Si₃N₄ trasero, otro recocido, 2 µm de SiO₂ PECVD, oxidación seca 3 h y recocido en N₂ 3 h a 1200 °C (p. 4825).
  - Sección: **950 nm × 2.7 µm**; **R = 230 µm**; gap 860 nm; acoplador adiabático [20] para no excitar modos de orden superior (Fig. 2).
  - FSR = 99 GHz; Q intrínseco = 1.0×10⁶ a λ₀ = 2.6 µm; extinción del 95 % (p. 4826).
- **Dispositivo de control (recocido único):** 910 nm × 2.4 µm, longitud de vuelta 1.8 mm (p. 4825).

## Métodos
- **Elipsometría:** Woollam M-2000 (193–1690 nm) e IR-VASE (1.7–33 µm). Ajuste con osciladores de Lorentz y Gauss (Fig. 1) y luego ajuste simultáneo de ambos rangos a un Sellmeier (p. 4824).
- **Diseño de dispersión:** con la ec. (1) para el Si₃N₄ y otro Sellmeier propio para el SiO₂ ("matched literature values well [15]"; no publican sus coeficientes).
- **Estimación de la absorción (adaptación de Borselli et al. [19]):** el corrimiento térmico de la resonancia con la potencia, a partir del cual se obtiene la fracción de pérdida que es absorción, η_abs (ecs. 2–4). En el MIR el Si₃N₄ no tiene pérdidas no lineales ni portadores libres, así que el corrimiento es térmico.
- **Peine:** OPO de PPLN sintonizable a 2.6 µm, lámina λ/2, lente sobre el nanotaper; FTIR a la salida; sintonía hacia la resonancia. Comparan con la LLE (modelo de Lamont et al. [21], Fig. 4b).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| **B₁** | **3.0249** | — | Ec. (1) |
| **C₁ (polo UV)** | **135.3406** (= 0.1353406 µm) | nm | Ec. (1) |
| **B₂** | **40314** | — | Ec. (1) |
| **C₂ (polo IR)** | **1239842** (= 1239.842 µm) | nm | Ec. (1) |
| **Rango de validez** | **310–5504** | nm | p. 4824, tras ec. (1) |
| Material | LPCVD, recocido 3 h a 1200 °C, película de 340 nm | — | p. 4823–4824 |
| n(1.55 µm), cálculo propio con ec. (1) | **1.996280** | — | — |
| n(0.633 / 1.0 / 1.31 / 2.0 / 2.6 / 3.0 µm), cálculo propio | 2.03944 / 2.01373 / 2.00313 / 1.98341 / 1.96363 / 1.94809 | — | — |
| n_g del material a 1.55 µm, cálculo propio | 2.0396 | — | — |
| β₂ del material a 1.55 µm, cálculo propio | +8.4 | ps²/km | — |
| Sección del anillo del peine | 950 × 2700 | nm | Fig. 2c |
| R, gap | 230 µm, 860 nm | — | Fig. 2b |
| Q intrínseco (recocido cíclico) | 1.0×10⁶ a 2.6 µm | — | p. 4825 |
| Control 910 × 2400 nm: Q, η_abs, absorción | 55 000; 0.9; 3.7 dB/cm | — | p. 4825 |
| Tras recocido de 13 h a 1100 °C: Q, η_abs, absorción | 200 000; 0.6; 0.6 dB/cm | — | p. 4825 |
| Simulados (910 × 2400 nm, 2.6 µm): n_g; (dn/dT)_eff; κ_th | 2.12; 3.5×10⁻⁵ K⁻¹; 3.7×10⁵ W/(K·µm) (sic) | — | p. 4825 |
| Corrimiento térmico medido (control) | 0.5 nm para +115 mW | — | p. 4825 |
| Peine | 2.3–3.5 µm, FSR 99 GHz | — | Fig. 4a |
| Bombeo, umbral | 500 mW; 80 mW | — | p. 4826 |

## Ecuaciones clave
- **Ec. (1), Sellmeier del Si₃N₄, copiada del PDF (λ en nm, válida de 310 a 5504 nm):**
  $$n_{\rm SiN}^2=1+\frac{3.0249\,\lambda^2}{\lambda^2-135.3406^2}+\frac{40314\,\lambda^2}{\lambda^2-1239842^2}$$
  Equivalente con λ en µm: $n^2=1+\dfrac{3.0249\,\lambda^2}{\lambda^2-0.1353406^2}+\dfrac{40314\,\lambda^2}{\lambda^2-1239.842^2}$. Como λ ≪ 1239.842 µm, el segundo término vale ≈ −40314 λ²/1239.842² = −0.02623 λ² (λ en µm): es en la práctica un término −Eλ² que representa la cola del pico de absorción en ~10 µm.
- **Ec. (2), cadena del corrimiento térmico:** $\Delta\lambda_{\rm th}\Rightarrow(n_g/\lambda_0)\,\Delta n\Rightarrow(dn/dT)_{\rm eff}^{-1}\Delta T\Rightarrow\kappa_{\rm th}L\,\Delta P_{\rm abs}$; n_g: índice de grupo; λ₀: resonancia a baja potencia; (dn/dT)_eff: coeficiente termoóptico ponderado por el confinamiento en cada material (aquí dominado por el del SiN); κ_th: conductancia térmica; L: longitud de vuelta.
- **Ec. (3):** $\Delta P_d=(1-T_{\min})\,\Delta P_{\rm in}$ (potencia disipada en el anillo, T_min: transmisión mínima en resonancia).
- **Ec. (4):** $\eta_{\rm abs}=\dfrac{\Delta P_{\rm abs}}{\Delta P_d}=\dfrac{\kappa_{\rm th}L\,n_g\,\Delta\lambda_{\rm th}}{\lambda_0\,(dn/dT)_{\rm eff}\,(1-T_{\min})\,\Delta P_{\rm in}}$.

## Figuras clave
- **Fig. 1:** n y k de 1.4 a 32 µm. Extrapolación de los Sellmeier NIR (azul), sin influencia del pico de absorción; pico medido cerca de 10 µm (rojo); índice medido (verde) y Sellmeier ajustado (verde punteado), que concuerda entre 1.4 y 4 µm (recuadro). Según el pie, "even as far as the telecom wavelength range, the refractive index is significantly influenced by the MIR absorption peak".
- **Fig. 2:** (a) esquema del depósito y recocido cíclico; (b) SEM del anillo de R = 230 µm, gap de 860 nm; (c) sección de 950 nm × 2.7 µm.
- **Fig. 3:** resonancias en torno a 2.6 µm: Q = 55 000 (un recocido), 200 000 (tras 13 h a 1100 °C) y 1 000 000 (recocido cíclico, 950 × 2700 nm).
- **Fig. 4:** (a) peine medido de 2.3 a 3.5 µm (FTIR, con pisos de ruido distintos por filtrado), con el inicio de una onda dispersiva; (b) simulación LLE.

## Limitaciones y advertencias de los autores
- El Sellmeier vale **solo de 310 a 5504 nm**; fuera de ese rango no tiene sentido físico (el polo de 1.24 mm es efectivo).
- Es "significantly different from the traditional Sellmeier equation based on ellipsometry measurements in the near-infrared" (p. 4824). Corresponde a **una** película LPCVD recocida; otros procesos o estequiometrías tienen otros índices (cf. Moille 2021, Tian 2026).
- Incluso con recocido largo, la pérdida sigue dominada por absorción (η_abs = 0.6): queda hidrógeno atrapado en el núcleo; por eso el recocido debe hacerse **durante** el depósito (p. 4825).
- El peine no llegó a un estado de fase bloqueada (no se redujo el ruido RF); la inestabilidad del montaje a alta potencia impidió el ajuste fino de potencia y desintonía (p. 4826).
- Errata probable: κ_th = 3.7×10⁵ W/(K·µm) tiene unidades raras (debería ser una conductancia por unidad de longitud, ~W/(K·m) o su inversa); no afecta al Sellmeier.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **VERIFICACIÓN DEL REPO (paso 1, materiales):** `proyecto-final/simulaciones/seccion_v1/comun/materiales.py`, función `n_sin_sellmeier`:
  ```python
  return np.sqrt(1 + 3.0249 * l2 / (l2 - 0.1353406 ** 2)
                 + 40314.0 * l2 / (l2 - 1239.842 ** 2))
  ```
  con λ en µm. Los coeficientes del PDF (ec. 1, λ en nm) son B₁ = 3.0249, C₁ = 135.3406 nm, B₂ = 40314, C₂ = 1239842 nm. Pasados a µm: C₁ = 0.1353406 µm y C₂ = 1239.842 µm. **Coinciden exactamente** con el repo, con la misma forma (los C entran al cuadrado). Cálculo con ambas versiones (nm y µm): **n(1.55 µm) = 1.996280 en los dos**. **No hay que cambiar nada.** Solo conviene anotar en el docstring el rango de validez (0.310–5.504 µm) y que es una película LPCVD recocida a 1200 °C.
- **Confirma la guía:** "n ≈ 1.996 a 1550 nm; 0.31–5.5 µm" es correcto. Ya puede quitarse la nota "falta cotejarlos con el PDF original" de la guía (sec. 2) y de la tabla de pasos ("Luke 2015: por descargar").
- **Consistencia con n₂:** n(1.55) = 1.996 cae en el extremo estequiométrico de Tian 2026 (muestra D, n₀ = 1.9948, n₂ = 2.44×10⁻¹⁹ m²/W). Si la elipsometría de la fundición diera un n₀ menor, habría que bajar n₂ (regla de Miller).
- **Sensibilidad:** el material de Luke es poco dispersivo a 1.55 µm (β₂,mat ≈ +8 ps²/km); la elección del Sellmeier (Luke frente a los de Moille 2021) cambia el β₂ total de la guía de 400 nm en unidades a decenas de ps²/km, pequeño frente a los +200 a +800 ps²/km esperados, pero no despreciable cerca de puntos de dispersión cero.
- La ec. (4) (η_abs) puede servir para estimar la fracción absorbida en el anillo sensor si se mide su corrimiento térmico, aunque en agua (que absorbe ≈ 10 cm⁻¹ a 1550 nm) la absorción del cladding dominará.

## Frases textuales útiles
- "This equation is valid over the wavelength range 310–5504 nm, with λ in units of nanometer" (p. 4824).
- "Note that this equation is significantly different from the traditional Sellmeier equation based on ellipsometry measurements in the near-infrared" (p. 4824).
- "As shown in the inset, at shorter wavelengths, even as far as the telecom wavelength range, the refractive index is significantly influenced by the MIR absorption peak" (pie de la Fig. 1).
- "The Si3N4 sample was deposited via low-pressure chemical vapor deposition (LPCVD) and then annealed for 3 h at 1200°C" (p. 4824).

## Referencias que vale la pena seguir
- [15] T. Bååk, Appl. Opt. 21, 1069 (1982): Sellmeier NIR tradicional del Si₃N₄ y referencia del SiO₂.
- [16] H. R. Philipp, J. Electrochem. Soc. 120, 295 (1973): propiedades ópticas del Si₃N₄.
- [17] K. Luke, A. Dutt, C. B. Poitras, M. Lipson, Opt. Express 21, 22829 (2013): zanjas de aislamiento de grietas para películas gruesas.
- [18] A. Gondarenko, J. S. Levy, M. Lipson, Opt. Express 17, 11366 (2009): límite tradicional de ~750 nm de espesor.
- [19] M. Borselli, T. J. Johnson, O. Painter, Opt. Express 13, 1515 (2005): separación de absorción y dispersión por corrimiento térmico.
- [21] M. R. E. Lamont, Y. Okawachi, A. L. Gaeta, Opt. Lett. 38, 3478 (2013): modelo LLE usado.
- G. Moille et al., arXiv:2109.03291 (2021): Sellmeier por razón NH₃:DCS; cita a Luke como modelo de rango extendido.
