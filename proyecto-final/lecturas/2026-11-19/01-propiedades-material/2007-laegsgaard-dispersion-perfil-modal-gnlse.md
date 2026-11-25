---
titulo: "Mode profile dispersion in the generalized nonlinear Schrödinger equation"
autores: "Lægsgaard, J."
anio: 2007
revista: "Opt. Express 15(24), 16110–16123"
doi: "10.1364/OE.15.016110"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "http://web.archive.org/web/20210525055322/https://www.osapublishing.org/oe/fulltext.cfm?uri=oe-15-24-16110 (texto completo del editor archivado en Wayback; Optica tiene hoy un captcha)"
fecha_lectura: 2026-11-19
tema: "01-propiedades-material"
palabras_clave: [GNLSE, A_eff(omega), gamma(omega), dispersión del perfil modal, M-GNLSE, conservación de fotones, RK]
relevancia_proyecto: alta
---

# Lægsgaard 2007: cómo meter A_eff(ω) en la GNLSE; la M-GNLSE con A_eff^{1/4}(ω) conserva los fotones

## Resumen (3–5 líneas)
El autor deduce la ecuación 1+1D exacta para un modo cuyo perfil F(r⊥,ω) depende de la frecuencia (Ec. 16). En ella, el solape K(ω,ω₁,ω₂,ω₃) impide usar FFT. Desarrolla una expansión polinómica del modo (exacta pero ~50 veces más lenta) y una **GNLSE modificada (M-GNLSE)**, en la que el campo se escala con A_eff^{−1/4}(ω) (Ecs. 33–34). La M-GNLSE tiene el mismo costo que la GNLSE con γ(ω) ∝ 1/A_eff(ω), conserva el número de fotones y es exacta a primer orden en ω − ω_c. La GNLSE con A_eff(ω) "a secas" (Ec. 22) no conserva los fotones y se desvía apreciablemente.

## Pregunta y contexto
En las fibras de banda prohibida fotónica (y en guías de alto contraste) el perfil modal cambia mucho con ω. ¿Basta con poner A_eff(ω) dentro de γ, como hacen muchos autores? ¿Qué forma de la GNLSE es consistente?

## Plataforma / dispositivo
Caso de prueba: fibra PBG toda de sílice, con varillas dopadas con Ge (Δn = 0.02, d = 0.5Λ, Λ = 12 µm) y núcleo de un defecto. Tercera banda prohibida, V = 3.95–5.0. ZDW = 1.025 µm; D = 146 ps/nm/km a 1100 nm. Aproximación escalar: las componentes vectoriales descartadas llevan ≲ 10⁻³ de la energía.

## Métodos
- Modos por diferencias finitas semivectoriales (MATLAB) en 43 frecuencias, con malla de 250 × 250.
- Ajuste polinómico punto a punto de F(r⊥,ω) de orden M = 2 o 3 (Ec. 28).
- Propagación con un paso Bulirsch–Stoer, 2¹⁵ puntos de frecuencia, ventana de 0.91 a 1.15 µm.
- n₂ = 3.857×10⁻⁸ W⁻¹µm² según su definición (Ec. 19). Raman según la ref. [17] (Agrawal).
- Costo: M = 3 necesita 164 FFT complejas y 320 reales por evaluación, frente a 2 + 2 de la GNLSE; unas 50 veces más tiempo (28 h frente a 35 min).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Error del corrimiento Raman del solitón con la GNLSE de A_eff(ω) frente a la expansión M = 3 (P₀ = 100 kW, 10 m) | ≈ 8.4 % | — | Sec. 4, Fig. 5 |
| Ídem con P₀ = 10 kW | ≈ 2.5 % del corrimiento total | — | Fig. 5 (recuadro) |
| M-GNLSE frente a M = 3 | coincidencia casi perfecta (solitón y bombeo en la ZDW) | — | Figs. 5–7 |
| Bombeo en la ZDW | gaussiano de 0.93 ps FWHM, 50 kW, 1025 nm, 60 cm | — | Fig. 7 |
| Caso de MI (ninguna de las dos es exacta) | 11 ps, 40 kW, 1120 nm, 1.2 m | — | Fig. 8 |
| Energía integrada en el caso de MI: M = 3 / M-GNLSE / GNLSE | 471.4 / 471.3 / 465.3 | nJ | Sec. 4 |
| Solitón fundamental de 100 kW a 1100 nm | T₀ ≈ 32 fs | fs | Sec. 4 |

## Ecuaciones clave
Convención: campos ∝ exp[i(β(ω)z − ωt)] (Ecs. 3–4).

γ convencional, Ec. (1): $\gamma=\dfrac{3\chi^{(3)}_{xxxx}\,\omega^2}{8c^2\beta(\omega)A_{\rm eff}}$.

Ecuación completa con perfil dependiente de ω, Ecs. (16)–(19):
$$\frac{\partial\tilde G(z,\omega)}{\partial z}=\frac{in_2\omega^2e^{-i\tilde\beta(\omega)z}}{2\pi c^2\beta(\omega)}\iint d\omega_1d\omega_2\,G(\omega_1)G^*(\omega_1+\omega_2-\omega)G(\omega_2)R(\omega-\omega_1)\,K(\omega,\omega_1,\omega_1+\omega_2-\omega,\omega_2)$$
$$K=\int dr_\perp F(\omega)F(\omega_1)F(\omega_1+\omega_2-\omega)F(\omega_2),\qquad n_2=\frac{3\chi^{(3)}_{xxxx}}{4n_0\varepsilon_0c}$$
⚠ En la Ec. (19) n₂ se define con n₀ (no con n₀²) y n₀ = 1.45. Es distinto de la convención usual n₂ = 3χ⁽³⁾/(4n₀²ε₀c).

A_eff, Ec. (21): $A_{\rm eff}^{-1}=\int F^4dr_\perp\big/\big(\int F^2dr_\perp\big)^2$.

GNLSE "ingenua" con A_eff(ω), Ec. (22): la misma (16) con K → 1/A_eff(ω). Conserva $\int n_{\rm eff}A_{\rm eff}|G|^2/\omega\,d\omega$ (Ec. 36), **no** el número de fotones.

**M-GNLSE**, Ecs. (33)–(34):
$$\frac{\partial\tilde G(z,\omega)}{\partial z}=\frac{in_2\omega^2e^{-i\tilde\beta(\omega)z}}{2\pi c^2\beta(\omega)A_{\rm eff}^{1/4}(\omega)}\iint d\omega_1d\omega_2\,\bar G(\omega_1)\bar G^*(\omega_1+\omega_2-\omega)\bar G(\omega_2)R(\omega-\omega_1),\qquad \bar G(z,\omega)=\frac{G(z,\omega)}{A_{\rm eff}^{1/4}(\omega)}$$
Conserva el número de fotones $N\propto\int n_{\rm eff}(\omega)|G|^2/\omega\,d\omega$ (Ec. 35). Es exacta a primer orden si F varía linealmente con ω (Ecs. 37–41).

## Figuras clave
- **Fig. 1:** perfiles modales de la fibra PBG para V = 3.95, 4.5 y 5.
- **Fig. 2:** funciones base F₀, F₁ y F₂ (M = 2).
- **Fig. 3:** A_eff(V): exacta frente a M = 2 y M = 3. M = 3 coincide muy bien.
- **Fig. 4:** curva de dispersión con Λ = 12 µm (ZDW en 1.025 µm).
- **Fig. 5:** longitud de onda media del solitón frente a z (0–10 m) para 100 kW. El recuadro da el corrimiento a 10 m frente a P₀ (10–100 kW).
- **Fig. 6:** espectro del solitón a 10 m.
- **Fig. 7:** espectro a 60 cm del pulso de 50 kW bombeado en la ZDW: la GNLSE es cualitativamente correcta pero se desvía en cantidad; la M-GNLSE es perfecta.
- **Fig. 8:** caso de MI y espectro integrado acumulado.

## Limitaciones y advertencias de los autores
- La M-GNLSE "is not exact": no reproduce bien los solapes de FWM entre frecuencias con perfiles muy distintos. Ni la GNLSE ni la M-GNLSE reproducen la FWM de bombeo normal cerca de la ZDW ni la MI de pulsos de ps en el borde de la banda.
- Separa las frecuencias positivas y negativas: requiere un ancho espectral < ω₀/3.
- Es un análisis escalar, de un solo modo y una polarización.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Paso 4 (GNLSE RK4IP):** si se usa γ(ω), implementarlo como **M-GNLSE** (Ecs. 33–34). Dentro del término no lineal se usa el campo escalado Ḡ = G/A_eff^{1/4}(ω) (convoluciones por FFT), y el resultado se multiplica por el prefactor n₂ω²/(c²β(ω)A_eff^{1/4}(ω)), con A_eff(ω) tabulado desde el FDE. Así se conservan los fotones. Es la misma idea que la corrección de choque por dispersión de A_eff que usan códigos modernos (p. ej. el término −(1/ā)dā/dω de Lin 2007).
- En SiN 400 nm × ~1 µm, A_eff varía apreciablemente entre 1 y 2 µm. En un SC por SPM + OWB (normal), las componentes se separan rápido en el tiempo. Por el argumento de la sec. 2 (pulsos con chirp fuerte), la diferencia entre las formulaciones debería ser moderada. Vale la pena una prueba de sensibilidad: γ constante, GNLSE con A_eff(ω) y M-GNLSE.
- **Contraste con la guía:** la guía cita a Lægsgaard para "γ(ω) con A_eff(ω)". **Se confirma, con un matiz importante:** el artículo **desaconseja** la sustitución directa A_eff → A_eff(ω) (Ec. 22) y recomienda la forma A_eff^{1/4}(ω) (Ecs. 33–34).

## Frases textuales útiles
- "a correct account of mode profile dispersion in general necessitates a generalization of the effective area concept" (Resumen).
- "a simple reformulation of the GNLSE, expressed only in terms of the traditional frequency-dependent effective area, yields a good agreement with the more complete theory" (Resumen).
- "Since this procedure is obviously not well founded in light of Eq. (16), one may ask if it represents any improvement at all over Eq. (20)" (Sec. 2, sobre A_eff(ω) directo).
- "It is, however, important to keep in mind that the M-GNLSE is not exact" (Sec. 4).

## Referencias que vale la pena seguir
- P. V. Mamyshev & S. V. Chernikov, Opt. Lett. 15, 1076 (1990). Origen de la forma de la M-GNLSE, ref. [12].
- M. Kolesik, E. M. Wright, J. V. Moloney, Appl. Phys. B 79, 293 (2004). Ec. 1+1D, ref. [13].
- B. Kibler, J. M. Dudley, S. Coen, Appl. Phys. B 81, 337 (2005). A_eff(ω) en SC.
- J. M. Dudley, G. Genty, S. Coen, Rev. Mod. Phys. 78, 1135 (2006), ref. [1].
- G. P. Agrawal, *Nonlinear Fiber Optics*. Raman y FWM, ref. [17].
