---
titulo: "Dispersion engineering and frequency comb generation in thin silicon nitride concentric microresonators"
autores: "Kim, S.; Han, K.; Wang, C.; Jaramillo-Villegas, J. A.; Xue, X.; Bao, C.; Xuan, Y.; Leaird, D. E.; Weiner, A. M.; Qi, M."
anio: 2017
revista: "Nat. Commun. 8, 372"
doi: "10.1038/s41467-017-00491-x"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5575100/fullTextXML (PMC5575100)"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [Si3N4 300 nm, anillos concéntricos, acoplo resonante de modos, dispersión anómala, Lumerical, bombeo bicromático]
relevancia_proyecto: media
---

# Kim S. 2017: dispersión anómala en SiN de 300 nm con una pista doble (racetrack concéntrico)

## Resumen (3–5 líneas)
Dos pistas tipo racetrack concéntricas, de Si₃N₄ de **300 nm**, con caminos ópticos igualados (OPL_in = OPL_out) hibridan sus TE₀. El **modo antisimétrico** tiene dispersión anómala en una banda moderada cerca de 1548 nm, aunque cada guía por separado es fuertemente normal. Con un taper adiabático que excita solo ese modo (Q_int ≈ 10⁶) se generan peines coherentes con amarre de modos, con bombeo simple (~0.5 W) y bicromático (~0.55 W, umbral ~0.1 W).

## Pregunta y contexto
Los peines Kerr piden dispersión anómala, y en Si₃N₄ eso obliga a películas de 700–1000 nm, propensas a grietas. ¿Se puede obtener dispersión anómala en películas delgadas compatibles con fundición mediante acoplo resonante de modos controlado?

## Plataforma / dispositivo
- Fabricación (Métodos): oblea de Si <100>; 3 µm de óxido térmico; **Si₃N₄ LPCVD estequiométrico de 300 nm**; litografía por haz de electrones a 100 kV con HSQ; ICP-RIE con CHF₃/O₂; recocido a 1150 °C durante 3 h en N₂; 3 µm de LTO como cladding superior (**cladding de óxido**). Acopladores de borde de 6 dB por faceta.
- Dispositivo de las Figs. 1–2: h = 300 nm, R_out = 50 µm, g = 900 nm, w_in = 2750 nm, w_out = 1200 nm, L_st = 300 µm; bus de 1.2 µm, con 300 nm de gap al anillo exterior.
- Dispositivo de las Figs. 3–5: h = 300 nm, R_out = 100 µm, g = 600 nm, w_in = 3000 nm, w_out = 2000 nm. Taper en la zona de acoplo: w_in 3000 → 2000 → 3000 nm y w_out 2000 → 900 → 2000 nm, en arcos de 300.22 µm (interior) y 311.96 µm (exterior). Bus de 1.2 µm, gap de 200 nm, radio del bus de 130 µm. L_st = 200 µm en el pie de figura ("200 nm" en Métodos, una errata).
- FSR ≈ 152.4 GHz (periodo de 6.56 ps, Fig. 5e).

## Métodos
- **Simulación: los índices efectivos se calcularon con Lumerical** ("calculated with Lumerical Solutions Inc. www.lumerical.com", sección de Resultados, después de las ecs. 1–2, **no en Métodos**). Con ellos se calculan los OPL y el FSR (Fig. 1d) y los índices a lo largo del taper (Fig. 3b, λ₀ = 1550 nm).
- Modelo: dos modos acoplados con coeficiente κ_ω (ec. 3).
- Experimento: transmisión, ajuste de Q_int, FSR y D por familia de modos; bombeo con barrido de azul a rojo; ruido de RF; modelado línea por línea más autocorrelación por SHG no colineal.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| D del modo TE₁ᵢₙ (guía interior de 2750 nm × 300 nm), **medido** | **≈ −1200** (normal) | ps nm⁻¹ km⁻¹ | Fig. 2f, texto |
| β₂ equivalente (calculado: β₂ = −λ²D/2πc a 1550 nm) | ≈ +1530 | ps²/km | derivado |
| Sensibilidad del punto de igualación al L_st | Δλ_c/ΔL_st ≈ −0.0029 | — | Fig. 1c |
| Banda anómala (modo antisimétrico) | ≈ 1530–1548 | nm | Fig. 3d |
| Q_int (Figs. 1–2) | depende de la familia; Q_int ≥ 10⁶ hace falta para el peine | — | Fig. 2c |
| Q_int (dispositivo con taper) | ≈ 1 × 10⁶ en todo el rango | — | Fig. 3c |
| Peine tipo II, sin taper, Q_int de 1–2 × 10⁶ | ~180 nm, ruidoso | nm | Fig. S1 |
| Bombeos (Fig. 3e–g) | 1535.6 / 1550.6 / 1560.3 nm con 425 / 495 / 485 mW en el bus | mW | pie de la Fig. 3 |
| Bombeo simple (Fig. 4) | ~0.7 W, umbral ~0.2 W, 1542.2 nm | W | texto |
| Bombeo bicromático | ~0.55 W, umbral combinado ~0.1 W (1542.2 + 1543.4 nm) | W | texto |

## Ecuaciones clave
- (1) $\mathrm{OPL_{in}}=\mathrm{OPL_{in}^{st}}+\mathrm{OPL_{in}^{bent}}=2L_{st}n_{\rm in}^{st}+2\pi R_{\rm in}n_{\rm in}^{bent}$
- (2) $\mathrm{OPL_{out}}=2L_{st}n_{\rm out}^{st}+2\pi R_{\rm out}n_{\rm out}^{bent}$
- (3) $\omega_{a,s}=\dfrac{\omega_m+\omega_n}{2}\pm\sqrt{\dfrac{(\omega_m-\omega_n)^2}{4}+\kappa_\omega^2}$
  - ω_m y ω_n son las resonancias sin acoplo (OPL_in = mλ_m, OPL_out = nλ_n); κ_ω es el coeficiente de acoplo.
  - El signo + corresponde al modo antisimétrico ω_a y el − al simétrico ω_s.
- Criterio de dispersión: $D_\lambda=\dfrac{\partial}{\partial\lambda}\left(\dfrac{1}{\mathrm{FSR}_\nu(\lambda)L}\right)>0$ es anómala. Esta es la convención D > 0 anómala, la misma de la guía.

## Figuras clave
- **Fig. 1:** b) OPL de las secciones rectas y curvas. c) Corrimiento de λ_c con L_st. d) FSR simulado de los modos antisimétrico (decrece con λ, anómalo) y simétrico.
- **Fig. 2:** transmisión; Q_int de tres familias (antisimétrica, simétrica y TE₁ᵢₙ); FSR y D medidos. El TE₁ᵢₙ tiene D ≈ −1200 ps/(nm·km).
- **Fig. 3:** dispositivo con taper; FSR y D del modo antisimétrico; peines con bombeo en 1535.6, 1550.6 y 1560.3 nm. Los peines de los extremos son coherentes y asimétricos; el del centro, con D grande y anómalo, es estrecho e incoherente.
- **Fig. 5:** bombeo bicromático, autocorrelación con periodo de 6.56 ps.

## Limitaciones y advertencias de los autores
- La banda anómala es local (decenas de nm) y el ancho del peine es menor que el de las demostraciones de una octava.
- El Q_int queda limitado por el taper.
- No se confirma un solitón único en todo el espectro.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Verificación del "D ≈ −1200 ps/(nm·km) del TE de 300 nm": el valor es correcto, pero no corresponde al TE₀ de una guía strip típica.** Es el D **medido del modo TE₁ᵢₙ** (primer orden superior) en la guía interior de **2750 nm × 300 nm** con óxido. El artículo lo llama "a typical dispersion value for 300 nm thick Si₃N₄ resonators". No debe citarse como β₂ del TE₀ de 300 nm × ~1 µm.
- Si se usa como cota: D = −1200 ps/(nm·km) equivale a β₂ ≈ +1530 ps²/km. Con 400 nm cabe esperar un valor menos normal; el rango de +400 a +800 ps²/km de la guía es plausible pero sigue sin publicar.
- **¿Usaron Lumerical?** Sí, para los n_eff (Lumerical Solutions, citado en Resultados, no en Métodos). Es la misma herramienta del proyecto: el procedimiento de OPL y FSR con n_eff de MODE es directamente replicable.
- Confirma "pistas concéntricas en 300 nm (Kim 2017)" en la guía.

## Frases textuales útiles
- El TE₁ᵢₙ "has high normal dispersion (around −1200 ps nm−1 km−1), which is a typical dispersion value for 300 nm thick Si3N4 resonators that prevents frequency comb generation" (Resultados).
- "The n is the effective refractive index of each waveguide mode (calculated with Lumerical Solutions Inc.)" (Resultados, ecs. 1–2).
- "The anomalous dispersion comes only from the resonant mode coupling" (Resultados).

## Referencias que vale la pena seguir
- Soltani, Matsko & Maleki, *Laser Photon. Rev.* 10, 158 (2016), doi:10.1002/lpor.201500226: anillos compuestos.
- Liu, Y. et al., *Optica* 1, 137 (2014), doi:10.1364/OPTICA.1.000137.
- Xue, X. et al., *Laser Photon. Rev.* 9, L23 (2015), doi:10.1002/lpor.201500107.
- Xuan, Y. et al., *Optica* 3, 1171 (2016), doi:10.1364/OPTICA.3.001171: SiN de alto Q de Purdue.
- Lobanov et al., *Opt. Express* 23, 7713 (2015): bombeo bicromático y platicones.
