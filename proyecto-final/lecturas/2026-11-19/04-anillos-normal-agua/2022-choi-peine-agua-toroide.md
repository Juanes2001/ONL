---
titulo: "Optical frequency combs in aqueous and air environments at visible to near-IR wavelengths"
autores: "Choi, G.; Gin, A.; Su, J."
anio: 2022
revista: "Opt. Express 30, 8690–8699"
doi: "10.1364/OE.451631"
arxiv: "—"
acceso: "LEÍDO COMPLETO"
url_leida: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8970704/"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [peine en agua, microtoroide de sílice, 780 nm, D2, cruce de modos, LLE, efectos térmicos]
relevancia_proyecto: media
---

# Choi 2022: el único peine Kerr generado en agua, en un toroide de sílice de 500 µm a 780 nm

## Resumen (3–5 líneas)
Un microtoroide de SiO₂ de ~500 µm de diámetro, con Q ~10⁸ en aire, genera peines a 780 nm **sumergido en agua con ~20 mW de bombeo** y también en aire, donde llega a > 300 nm de ancho. En agua el ancho de línea se duplica (Q ~ 5 × 10⁷), la dispersión es normal (D₂/2π de −0.5 a −1.2 MHz) y el peine primario aparece anclado a cruces evitados de modos (AMX). La LLE con un modelo de AMX de dos parámetros reproduce el peine primario.

## Pregunta y contexto
Para el biosensado con peines hay que operar en líquido: el confinamiento cae, las pérdidas suben y la dispersión cambia. ¿Se puede generar un peine en agua y cómo cambia frente al aire?

## Plataforma / dispositivo
- SiO₂ térmico de 6 µm sobre Si. Microdisco de ~700 µm → reflujo con láser de CO₂ → **toroide de ~500 µm** de diámetro mayor. Los toroides de ~100 µm, que dan un FSR de ~700 GHz, son los que se usan en biosensado.
- Q cargado en aire ~1 × 10⁸ (pie de la Fig. 1c). En agua el ancho de línea se duplica, típicamente (Q ~ 5 × 10⁷).
- FSR: D₁/2π = 170.71 GHz en agua (Fig. 2a, c) y ≈ 214.80 GHz en aire (Fig. 3).

## Métodos
- Experimento: barrido de 765–781 nm (≈ 8 THz); calibración con un MZI de FSR = 17.5 MHz.
- Numérico: **LLE** (detalles en el Suplemento §2) con dispersión de un **modelo de AMX de dos parámetros** (ref. 20 del artículo), ajustado a la Fig. 2e: AMX fuerte en μ = 20 y débil en μ = 5. Simulación con 780 nm y 50 mW.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Q en aire | ~1 × 10⁸ (> 10⁸ "routinely") | — | Fig. 1c |
| Q en agua | ~5 × 10⁷ (ancho de línea ×2) | — | Sec. 3 |
| D₂/2π en agua (Fig. 2a) | −1.1877 (simulado: ≈ −1.63) | MHz | Fig. 2a |
| D₂/2π en agua (Fig. 2c) | −0.5158 | MHz | Fig. 2c |
| D₂/2π en aire | −1.41 y −1.51 | MHz | Fig. 3a, d |
| Bombeo para el peine en agua | ~20 mW a ~780 nm | mW | Sec. 4 |
| Peine primario en agua | λ > 773 nm (AMX en λ > 772 nm) | nm | Fig. 2b |
| Ancho del peine en aire | > 300 nm (otro modo: > 200 nm) | nm | Fig. 3c, f |
| Primeras líneas en aire | a 63 FSR (~30 nm) y 48 FSR (≈ 788 nm) | — | Fig. 3 |
| Umbral paramétrico | no reportado | — | — |
| Absorción del agua usada | no reportada en el artículo | — | — |

## Ecuaciones clave
- $\omega_\mu=\omega_0+D_1\mu+\tfrac12D_2\mu^2+\dots$ y $D_{\rm int}=\omega_\mu-\omega_0-D_1\mu$ (Sec. 4).
- La LLE y el modelo de AMX están en el Suplemento (no leído).

## Figuras clave
- **Fig. 1:** fabricación del toroide; ancho de línea en aire frente a agua.
- **Fig. 2:** D_int medido en agua para tres modos bombeados, con sus peines primarios. En la Fig. 2e, el AMX fuerte impide ajustar D₂.
- **Fig. 3:** D_int y peines en aire (> 300 nm).
- **Fig. 4:** simulación LLE con AMX en μ = 20 y μ = 5.

## Limitaciones y advertencias de los autores
- El calentamiento intracavidad mueve los AMX.
- En agua el peine es fuertemente asimétrico y estrecho, de pocas líneas.
- La conclusión habla de un FSR de 200 GHz, que no coincide con los 170–215 GHz medidos.
- No reportan el umbral ni el número de líneas.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- **Confirma la guía**: es el único peine en agua, en un toroide de SiO₂ a 780 nm, con Q ~ 5 × 10⁷ y 20 mW. Su Q en agua es unas 5000 veces el del anillo del proyecto (~10⁴). Con P_th ∝ 1/Q², eso explica por qué allí basta con mW y aquí harían falta ~10² W.
- Muestra que en agua el arranque en dispersión normal también se apoya en AMX (como en Xue 2015). En la LLE del proyecto, un AMX se modela con un desfase o corrimiento local en ciertos μ.
- A 780 nm la absorción del agua es ~0.1 dB/cm (dato de la guía, no de este artículo). A 1550 nm es de 47.5 dB/cm. El resultado no se traslada a 1550 nm.

## Frases textuales útiles
- "Frequency comb generation in water was observed by pumping a resonance at ∼780nm at a pump power of ∼20mW" (Sec. 4).
- "Typically the linewidth broadens by around a factor of two when the cavity is immersed in a liquid" (Sec. 3).
- "If the surrounding air is replaced by a liquid (n > 1.33), the light loses strong confinement" (Sec. 2).

## Referencias que vale la pena seguir
- Ref. 20 del artículo: modelo de AMX de dos parámetros.
- Trabajos previos del grupo de J. Su sobre biosensado con microtoroides (ver la lista del artículo).
