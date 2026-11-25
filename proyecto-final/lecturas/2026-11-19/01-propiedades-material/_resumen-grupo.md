# Grupo 1: propiedades del material y modelado de γ (lecturas del 2026-11-19)

Cada ficha es autosuficiente. Plantilla: `formato-fichas` (una ficha por artículo).

## Tabla

| # | Archivo | Cita corta | Acceso | Por qué importa |
|---|---|---|---|---|
| 1 | `2019-sinclair-n2-tpa-si-temperatura.md` | Sinclair et al., PR Applied 11, 044084 (2019) | arXiv:1809.00237 | Juego de referencia del Si a 1.55 µm: n₂ = 5.2×10⁻¹⁸ m²/W y β_TPA = 0.76 cm/GW, para el contraste Si/SiN |
| 2 | `2021-moille-estequiometria-dispersion-sin.md` | Moille et al., arXiv:2109.03291 (2021) | arXiv | Sellmeier por razón NH₃:DCS; la estequiometría mueve la dispersión tanto como ~10 nm de espesor |
| 3 | `2013-moss-plataformas-cmos-sin-hydex.md` | Moss, Morandotti, Gaeta & Lipson, Nat. Photon. 7, 597 (2013) | arXiv:1404.3775 | Tabla I a-Si/c-Si/SiN/Hydex; justifica que la GNLSE del SiN no lleve TPA |
| 4 | `2022-gao-n2-sin-fototermico.md` | Gao et al., Nat. Commun. 13, 3323 (2022) | LEÍDO (PMC9184588 + arXiv:2111.00105) | n₂(Si₃N₄ LPCVD) = (2.2 ± 0.1)×10⁻¹⁹ m²/W, separado del efecto térmico; piso de absorción de 0.12 dB/m |
| 5 | `2007-lin-modelado-guias-silicio.md` | Lin, Painter & Agrawal, OE 15, 16604 (2007) | LEÍDO (PDF en la web del autor) | Ecuaciones y constantes del Si (ρ, σ_a, ς, Raman); corrige varias constantes atribuidas a Lin |
| 6 | `2008-ikeda-n2-sin-pecvd-anillos.md` | Ikeda et al., OE 16, 12987 (2008) | LEÍDO (PDF) | Primer n₂ del SiN (2.4×10⁻¹⁹ m²/W, sin incertidumbre) medido en el anillo **all-pass** (Q = 35 600) de SiN **PECVD** 500 × 1000 nm; método pump-probe 100 kHz / 1 GHz para separar térmico y Kerr |
| 7 | `2009-afshar-gamma-vectorial.md` | Afshar & Monro, OE 17, 2298 (2009) | arXiv:0812.1824 | γ vectorial (Ec. 39) y A_eff (Ec. 41) para el Paso 2; fórmula de la guía verificada |
| 8 | `2015-luke-sellmeier-sin-mir.md` | Luke et al., OL 40, 4823 (2015) | LEÍDO (PDF) | Sellmeier del Si₃N₄ LPCVD recocido (ec. 1, 310–5504 nm); coeficientes del repo verificados contra el PDF, n(1.55 µm) = 1.996280 |
| 9 | `2026-tian-n2-microrresonadores-estequiometria.md` | Tian et al., OL 51, 4424 (2026) | LEÍDO (PDF) | Método SPM/XPM de dos modos; n₂ = 1.62–2.44×10⁻¹⁹ m²/W para n₀ = 1.907–1.995 (Tabla 1, verificado); Miller con pendiente 4.044 |
| 10 | `2022-lafforgue-revision-sc-silicio.md` | Lafforgue et al., Photonics Res. 10, A43 (2022) | LEÍDO (PDF de researching.cn vía Wayback) | Revisión de SC en Si/SiGe/SiN con tabla comparativa transcrita; teoría del régimen normal y OWB |
| 11 | `2007-laegsgaard-dispersion-perfil-modal-gnlse.md` | Lægsgaard, OE 15, 16110 (2007) | LEÍDO (página del editor vía Wayback) | Forma correcta de γ(ω) en la GNLSE: M-GNLSE con A_eff^{1/4}(ω) |

## NO ACCESIBLES (descargar a mano)
- Ninguno. Ikeda 2008, Luke 2015 y Tian 2026 se leyeron completos el 2026-11-19 desde el PDF descargado por Juanes.

## Contradicciones y correcciones respecto a la guía `estado-del-arte-SiN-no-lineal.tex`
1. **Ikeda 2008 es SiN PECVD, no LPCVD.** La guía lo presenta como el "valor clásico" medido en anillos add-drop y dice que Gao queda "8 % por debajo de Ikeda". Pero esa comparación cruza procesos (LPCVD recocido frente a PECVD). Además, Ikeda usó anillos add-drop (Q = 12 900) **y** all-pass (Q = 35 600). El 24×10⁻²⁰ m²/W "reportado" en la Tabla 1 de Gao es justamente Ikeda.
2. **Constantes del Si atribuidas a Lin 2007:**
   - ρ se define como **3χ₁₁₂₂/χ₁₁₁₁** (≈ 1.27), no como 2χ₁₁₂₂/χ₁₁₁₁;
   - **k_c = 1.35×10⁻²⁷ m³, μ ≈ 7.5 y f_R ≈ 0.043 no aparecen en Lin**. Lin usa la FCI con ς ≈ −5.3×10⁻²⁷ m³ (μ equivalente ≈ 30);
   - g_R va de 4.3 a 76 cm/GW (no 10–20);
   - n₀ = 3.48 y no hay dn/dT;
   - sí se confirman σ_a = 1.45×10⁻²¹ m² (∝ λ²), Ω_R/2π = 15.6 THz, Γ_R/π ≈ 105 GHz, τ₂ ≈ 3 ps y τ₁ ≈ 10 fs.

   Sinclair 2019 usa σ_FCA = 3.7×10⁻²² m² (Drude), ~4 veces menos.
3. **Fórmula vectorial de γ (Afshar–Monro): correcta, es la Ec. (39).** El artículo escribe |∫(e×h*)·ẑ dA|² y no (∫Re(...))². Ojo: en el arXiv, la Ec. (42) ($\overline{n_2}$) omite el factor 1/3 y es inconsistente con la (39). El "hasta ~2×" solo vale para nanohilos de Si de ~0.19 µm, no para SiN de 400 nm.
4. **Lægsgaard no avala poner A_eff(ω) directamente en γ (Ec. 22).** Recomienda la M-GNLSE con A_eff^{1/4}(ω) (Ecs. 33–34), que conserva los fotones.
5. **Sellmeier de Luke: VERIFICADO contra el PDF.** La ec. (1) está escrita con λ en nm: B₁ = 3.0249, C₁ = 135.3406 nm, B₂ = 40314, C₂ = 1239842 nm, válida de 310 a 5504 nm, película LPCVD recocida 3 h a 1200 °C. En µm son exactamente los coeficientes de `n_sin_sellmeier` (3.0249, 0.1353406, 40314, 1239.842). n(1.55 µm) = 1.996280 con ambas formas. **No hay que cambiar el repo**; la guía puede quitar el "falta cotejar".
6. **Tian 2026: pares (n₀, n₂) CONFIRMADOS** (Tabla 1): (1.6227 ± 0.0213), (2.2515 ± 0.0327), (2.3523 ± 0.0484), (2.4390 ± 0.0463) ×10⁻¹⁹ m²/W para n₀ = 1.9071, 1.9782, 1.9884, 1.9948. Las barras son solo repetibilidad (6 medidas). n₀ es índice del material recuperado por simulación desde n_g, no elipsometría. Geometría: 3000 × 250 nm, R = 912 µm, β₂ ≈ +1000 ps²/km.
   - **La regla "n₀ < 1.95 → bajar n₂" no está en el artículo**: no hay muestras entre 1.907 y 1.978. Lo que sí se justifica es la escala continua de Miller, n₂ ∝ (n₀²−1)⁴/n₀² (pendiente 4.044, R² = 0.9998). Anclada en la muestra D da n₂ ≈ 2.00×10⁻¹⁹ a n₀ = 1.95 y ≈ 2.39×10⁻¹⁹ a n₀ = 1.99 (cálculo propio). Conviene reescribir la regla en la guía como escala, no como umbral.
   - Tian cita a Gao et al. como Nat. Commun. 13, **4978** (2022); este grupo lo tiene como 13, **3323**. Verificar.
7. **Ikeda 2008 (PDF leído):**
   - **El n₂ se midió en el anillo all-pass (Q = 35 600), no en el add-drop.** El add-drop (Q = 12 900) solo se usó para demostrar y modelar la no linealidad **térmica** (respuesta a 100 kHz, ninguna a 4 GHz). La guía dice "medido en anillos add-drop, separando el efecto térmico del Kerr": corregir.
   - El n₂ = 2.4×10⁻¹⁹ m²/W **no tiene incertidumbre publicada** (una sola cadena M = 11.4, 2.6 W, Δλ = 0.001 nm, A_eff no declarada).
   - Película: SiN PECVD de doble frecuencia a 350 °C, n ≈ 1.99, **500 nm × 1 µm** (Moss 2013 dice "700 nm", que es incorrecto).
   - **No midieron dn/dT del SiN**: usaron constantes del SiO₂ fundido (dn/dT ≈ 1×10⁻⁵ K⁻¹, ρ = 2.2 g/cm³, C_p = 0.76 J/(g·K), k = 0.014 W/(cm·K)); el ajuste exige t_c 8 veces mayor (SiO₂ PECVD rico en H).
   - Errata en la ec. (5) (factor M all-pass): κ y 1 − κ intercambiados; la forma corregida reproduce M = 11.4. Además, α = 1.6 dB/mm daría Q_i ≈ 2.1×10⁴ < Q_L = 35 600 (inconsistencia interna, cálculo propio).
8. **Wang 2026 (grupo 02) usa el n₂ de Ikeda (PECVD) para SiN deuterado**: consistente con que ambos son de baja temperatura.
9. **Menores:**
   - Lafforgue da n₂(Si) ≈ 6.3×10⁻¹⁸ m²/W (la guía usa 5.2×10⁻¹⁸ m²/W de Sinclair) y n₂(SiN) ≈ 2.4×10⁻¹⁹ m²/W;
   - en Moille 2021, el texto da n = 1.967 para 15:1 a 1555 nm, pero sus coeficientes dan 1.955;
   - el título arXiv de Moss 2013 difiere del de Nat. Photon.
