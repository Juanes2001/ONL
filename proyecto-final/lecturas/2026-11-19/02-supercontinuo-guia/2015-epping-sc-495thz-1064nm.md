---
titulo: "On-chip visible-to-infrared supercontinuum generation with more than 495 THz spectral bandwidth"
autores: "Epping, J. P.; Hellwig, T.; Hoekman, M.; Mateman, R.; Leinse, A.; Heideman, R. G.; et al. (van Rees, van der Slot, Lee, Fallnich, Boller)"
anio: 2015
revista: "Opt. Express 23(15), 19596–19604"
doi: "10.1364/OE.23.019596"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://ris.utwente.nl/ws/files/6572742/on-chip.pdf (versión editorial en el repositorio de la Univ. de Twente)"
fecha_lectura: 2026-11-19
tema: "02-supercontinuo-guia"
palabras_clave: [supercontinuo, Si3N4 1 µm, TriPleX, LPCVD, 1064 nm, dispersión anómala, ondas dispersivas, MM-NLSE, modo TM]
relevancia_proyecto: media
---

# Epping 2015: SC de 470 a 2130 nm (más de 495 THz) en Si₃N₄ de 1 µm de espesor, bombeado a 1064 nm

## Resumen (3–5 líneas)
Guías de Si₃N₄ LPCVD (TriPleX, LioniX) de **h = 1.0 µm** y w = 0.675–0.80 µm, de **5.5 mm**, bombeadas en el modo cuasi-TM a **1064 nm** con un láser de Yb de 115 fs y 41 MHz. Con w = 0.8 µm y **E_p = 590 pJ** acoplados, el SC va de **470 a 2130 nm a −30 dB** (más de 495 THz, más de 2.1 octavas). La dispersión es anómala entre dos ZDW (990 y 1560 nm con w = 0.8 µm). El modelo es una NLSE multimodo con TM₀₀ y TM₂₀, dispersión hasta el orden 18, A_eff(ω) en el término de choque y sin Raman, y reproduce las dos ondas dispersivas.

## Pregunta y contexto
- Extender el SC en chip al visible en una plataforma compatible con CMOS. Si queda descartado por la TPA y el corte en 1.1 µm; SiN y sílice son transparentes en el visible.
- Se necesita bombear a menor λ, y por eso la ZDW debe bajar hasta cerca de 1 µm, lo que exige películas gruesas (hasta unos 1 µm) sin grietas [29].

## Plataforma / dispositivo
- Si₃N₄ estequiométrico LPCVD en SiO₂ (TriPleX). Alto **h = 1.0 µm**. Ancho w = 0.675, 0.70, 0.725, 0.75, 0.775 y 0.80 µm. La parte inferior de la sección es redondeada (SEM de la Fig. 1a) y se tuvo en cuenta en el cálculo de modos.
- Longitud **5.5 mm**, con dos curvas que desplazan las facetas 0.6 mm para no recoger luz dispersada.
- Multimodo: a 1064 nm la guía soporta TM₀₀, TM₁₀ y TM₂₀.
- Pérdida medida en la bomba: **1.3 dB/cm**, con longitud efectiva de 5.1 mm.
- Umbral de daño hallado en otros experimentos con pulsos de 10 ps: 1 nJ acoplado.

## Métodos
- **Modos**: solver vectorial de diferencias finitas [31, Fallahkhair et al.], de 400 a 2500 nm, con perfil escalonado tomado del SEM.
- **Experimento**: Yb-fiber Ekspla LightWire FF200, 1064 nm, ≈ 115 fs, 41 MHz, 200 mW (máximo 5 nJ). Acoplamiento con lente asférica, unos **9 dB** de pérdida. Polarización cuasi-TM. Detección con OSA Ando AQ6315A más espectrómetro NIR Avantes.
- **Numérico**: **NLSE multimodo generalizada (MM-NLSE)** de Poletti y Horak [32], sin Raman ("justified in view of previous experiments with SCG in silicon nitride waveguides [19, 21]"). Usan:
  - 2 modos (TM₀₀ y TM₂₀) con la energía repartida 50/50;
  - dispersión hasta el **orden 18**;
  - A_eff(ω) introducida por el tiempo de choque (ec. A2);
  - pérdida de 1.3 dB/cm;
  - pulso limitado por transformada de 115 fs a 1064 nm.
  No dicen qué integrador usan.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sección | h = 1.0 µm; w = 0.675–0.80 µm | µm | Sec. 2–3 |
| ZDW con w = 0.70 µm | 1010 y 1410 | nm | Fig. 1b |
| ZDW con w = 0.80 µm | 990 y 1560 | nm | Fig. 1b |
| Ventana anómala ganada al pasar de w = 0.70 a 0.80 µm | +170 | nm | Sec. 2 |
| Bomba | 1064 nm, 115 fs, 41 MHz | — | Sec. 3 |
| Pérdida de acoplamiento | ≈ 9 | dB | Sec. 3 |
| E_p acoplada máxima (w = 0.8 µm) | 590 | pJ | Sec. 3, Fig. 3a |
| Ancho del SC | 470–2130 nm a −30 dB (497 THz en la figura) | nm | Fig. 3a |
| Onda dispersiva azul (w = 0.775 µm) | aparece a 355 pJ en 648 nm y se corre a 635 nm a 462 pJ | nm | Sec. 3, Fig. 4 |
| Luz azul hacia 480 nm | por encima de 248 pJ; el modelo no la explica | nm | Sec. 3–4 |
| A_eff del modo fundamental | 0.55 | µm² | Sec. 4 |
| γ a 1064 nm | 2.6 | W⁻¹m⁻¹ | Sec. 4 |
| L_NL | 0.15 | mm | Sec. 4 |
| D en la bomba | +60 (anómala) | ps/(nm·km) | Sec. 4 |
| L_D | 0.37 | m | Sec. 4 |
| n₂ usado | 2.4 × 10⁻¹⁹ | m²/W | Sec. 1 [24] |
| ODs calculadas por ajuste de fase | 710 y 2080 | nm | Sec. 4 |
| Longitud a la que se alcanza casi todo el ancho | ≈ 2 | mm | Fig. 6b |
| Energía útil en el modo fundamental | ≈ 300 (la mitad) | pJ | Sec. 5 |

## Ecuaciones clave
- **MM-NLSE (Apéndice, ec. 1)**, sin Raman:
$$\frac{\partial A_p}{\partial z} = i(\beta_p^{(0)}-\beta^{(0)})A_p - (\beta_p^{(1)}-\beta^{(1)})\frac{\partial A_p}{\partial t} + i\sum_{n\ge2}\frac{\beta_p^{(n)}}{n!}\left(i\frac{\partial}{\partial t}\right)^nA_p + \frac{in_2\omega_0}{c}\sum_{l,m,n}\left\{\left(1+i\tau^{(1)}_{plmn}\frac{\partial}{\partial t}\right)2Q^{(1)}_{plmn}A_lA_mA_n^* + \left(1+i\tau^{(2)}_{plmn}\frac{\partial}{\partial t}\right)Q^{(2)}_{plmn}A_l^*A_mA_n\right\}$$
  Las Q son integrales de solapamiento, con $A_{{\rm eff},plmn} = 1/(2Q^{(1)}_{plmn} + Q^{(2)}_{plmn})$.
- **Tiempo de choque con A_eff(ω) (ec. 2):** $\tau^{(1,2)}_{plmn} = \dfrac{1}{\omega_0} + \left\{\dfrac{\partial}{\partial\omega}\ln Q^{(1,2)}_{plmn}(\omega)\right\}_{\omega_0}$
  En el caso de un solo modo equivale a $\tau_{\rm sh} = 1/\omega_0 - \frac{d\ln A_{\rm eff}}{d\omega}|_{\omega_0}$, la corrección habitual por dispersión del área modal.

## Figuras clave
- **Fig. 1(b)**: D(λ) entre 1000 y 2000 nm, eje de −200 a +200 ps/(nm·km), para el Si₃N₄ en bloque (normal) y para w = 0.70, 0.75 y 0.80 µm con h = 1.0 µm, todos con máximo cercano a +100 ps/(nm·km) hacia 1200–1300 nm.
- **Fig. 3(a)**: SC con w = 0.8 µm a 590 pJ, de 400 a 2400 nm y de −40 a +10 dB.
- **Fig. 4**: espectros a 53, 127, 248, 355 y 462 pJ con w = 0.775 µm.
- **Fig. 5**: espectros para w = 0.675–0.775 µm con 610 ± 25 pJ.
- **Fig. 6**: (a) modelo frente a experimento; (b) evolución en z de 0 a 5.5 mm, de 500 a 2000 nm.

## Limitaciones y advertencias de los autores
- El modelo predice un ligero corrimiento al rojo frente al experimento, atribuido a la incertidumbre de los índices, y no explica la luz a 480 nm.
- Solo la mitad de la energía entra en el modo fundamental; un taper de entrada mejoraría la eficiencia.
- La energía máxima está limitada por el acoplamiento (9 dB).

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Es una línea base del régimen **anómalo** con película gruesa (1 µm) y bomba de **1064 nm**, no de 1550 nm. La guía solo da "470–2130 nm" y debería añadir que el bombeo es a 1064 nm en el modo TM con h = 1 µm.
- Contraste útil: el Si₃N₄ en bloque tiene D < 0 en el NIR (Fig. 1b), y hacen falta h ≈ 1 µm y w ≈ 0.8 µm para tener anomalía a 1064 nm. Refuerza que el Si₃N₄ de 400 nm a 1550 nm queda en régimen normal.
- Ideas de modelado aplicables a la GNLSE del proyecto: incluir A_eff(ω) en τ_sh (ec. 2), despreciar Raman en SiN (con cita) y usar una expansión de β de orden alto o, mejor, β(ω) completo. La propia guía ya recomienda β(ω) completo.
- Posibles efectos multimodo: una guía de 400 nm × 1–1.5 µm puede ser multimodo en TE a 1550 nm. Conviene comprobarlo en el FDE y vigilar el acoplamiento a modos superiores.

## Frases textuales útiles
- "The generated spectrum extends from the blue, at 470 nm at a -30 dB level, and ends in the infrared at 2130 nm" (Sec. 3).
- "the waveguide supports three modes at the pump wavelength in the TM polarization" (Sec. 2).
- "We neglected the Raman effect, which appears justified in view of previous experiments with SCG in silicon nitride waveguides" (Sec. 4).
- "already after a propagation of 2 mm most of the bandwidth is obtained" (Sec. 4).

## Referencias que vale la pena seguir
- [32] F. Poletti y P. Horak, JOSA B 25, 1645 (2008): MM-NLSE.
- [29] J. P. Epping et al., Opt. Express 23, 642 (2015): guías gruesas de Si₃N₄ LPCVD de alto rendimiento.
- [30] K. Wörhoff et al., Adv. Opt. Techn. 4, 189 (2015): plataforma TriPleX.
- [21] H. Zhao et al., Opt. Lett. 40, 2177 (2015): SC visible–NIR en SiN.
- [19] R. Halir et al., Opt. Lett. 37, 1685 (2012).
- [24] K. Ikeda et al., Opt. Express 16, 12987 (2008): n₂.
