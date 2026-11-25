---
titulo: "Temporal solitons in microresonators driven by optical pulses"
autores: "Obrzud, E.; Lecomte, S.; Herr, T."
anio: 2017
revista: "Nat. Photon. 11, 600–607"
doi: "10.1038/nphoton.2017.140"
arxiv: "1612.08993"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://ar5iv.labs.arxiv.org/html/1612.08993"
fecha_lectura: 2026-11-19
tema: "04-anillos-normal-agua"
palabras_clave: [bombeo pulsado, DKS, Fabry-Perot de fibra, sincronización, umbral, modos acoplados]
relevancia_proyecto: media
---

# Obrzud 2017: solitones disipativos deterministas con bombeo de pulsos de ps, por debajo del umbral CW

## Resumen (3–5 líneas)
Se reemplaza el bombeo CW por un tren de pulsos de ~2 ps cuya tasa de repetición iguala el FSR de un microresonador Fabry–Pérot de fibra (FSR = 9.77 GHz, dispersión anómala). Así se generan **solitones de cavidad disipativos (DKS) de femtosegundos de forma determinista**, montados sobre el pulso de bombeo realzado. Se logra un solitón único con solo **3 mW de potencia media acoplada**, por debajo del umbral paramétrico CW y del de biestabilidad térmica. El solitón se amarra a la tasa de repetición dentro de un rango de ~60 kHz.

## Pregunta y contexto
Con bombeo CW, la generación de DKS es estocástica, pide potencias de centenas de mW y sufre inestabilidad térmica. ¿Reduce la potencia necesaria y hace determinista la generación un bombeo pulsado sincronizado?

## Plataforma / dispositivo
- **Microresonador Fabry–Pérot de fibra monomodo**: espejos de Bragg dieléctricos en las caras de la fibra. Es una cavidad de onda estacionaria, formalmente equivalente a un anillo. **No es un chip.**
- FSR = 9.77 GHz (9.8 GHz en la Fig. 3c); ancho de línea de 5.9 MHz (2.5 MHz en el dispositivo subacoplado de la Fig. 3c); κ/2π = 7 MHz en la simulación (Fig. 4a).
- Eficiencia de acoplo lineal: 60 %.
- **β₂ = −20 ps²/km a 1559 nm** (anómala); n₂ = 0.9 × 10⁻²⁰ m²/W; A_eff = 85 µm².
- Q y finesse no se dan. Derivados: Q ≈ 192 THz / 5.9 MHz ≈ 3.3 × 10⁷; finesse ≈ 1650.

## Métodos
- Bombeo: pulsos de 2.4 ps tras compensar el chirp (~2.1 ps tras ~10 m de fibra), con tasa de repetición f_rep = FSR = 9.77 GHz. Amplificados con un EDFA de hasta 1.5 W.
- Numérico (Sec. II.3): **ecuaciones no lineales de modos acoplados en el dominio de la frecuencia** (refs. Herr 2014, Lobanov 2016, Chembo 2010).
  - El bombeo pulsado se modela como **modos en fase espaciados por el FSR y de igual intensidad** (30–50 líneas; 31 en la Fig. 4).
  - El artículo no escribe la ecuación ni le asigna número.
  - El solitón simulado se usa como semilla. No se especifican el integrador ni la malla.
- Desajuste: Δ = f_rep − FSR (Sec. II.4).

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Solitón único, ≤ 100 mW acoplados | 137 | fs | Fig. 2c |
| Solitón único con 3 mW acoplados | 394 | fs | Fig. 3c |
| Dos solitones con 45 mW | 222 fs cada uno, separados 943 fs | fs | Fig. 3b |
| Energía de pulso con 3 mW | ~300 (pico derivado ≈ 0.14 W) | fJ | texto |
| Ancho del peine | > 1000 líneas dentro de 25 dB | — | Fig. 2c |
| Rango de seguimiento adiabático de f_rep | ~60 | kHz | Fig. 2e |
| dFSR/dν | 256 | Hz/GHz | Sec. II.4 |
| Corrimientos térmicos de 10–100 MHz | ≈ unos pocos kHz de cambio del FSR (dentro de la tolerancia) | — | Sec. II.2 |

## Ecuaciones clave
- No hay ecuaciones numeradas en el artículo. Las relaciones que da:
  - El corrimiento de frecuencia central del solitón que hace falta para seguir f_rep es $\Delta\cdot(d\mathrm{FSR}/d\nu)^{-1}$, con Δ = f_rep − FSR.
  - La potencia necesaria escala con el ciclo de trabajo del pulso; en la simulación, aproximadamente con el inverso del número de modos en fase.

## Figuras clave
- **Fig. 1:** concepto: un solitón sobre el pedestal del pulso realzado.
- **Fig. 2:** espectro del solitón (> 1000 líneas), autocorrelación de 137 fs y seguimiento de f_rep (Fig. 2e, ~60 kHz).
- **Fig. 3:** solitones con 45 mW y 3 mW.
- **Fig. 4:** simulación de modos acoplados: más potencia da solitones más cortos.
- **Fig. 5:** corrimiento del centro del solitón contra Δ; coinciden experimento y simulación.

## Limitaciones y advertencias de los autores
- Demostrado en un Fabry–Pérot de fibra con dispersión anómala. En dispersión normal (pulsos oscuros, platicones) solo se cita bibliografía y se sugiere usar los espejos de Bragg para diseñar la GVD.
- La extensión a chips integrados es una proyección: el método "is transferable to other nonlinear (micro-)resonators, including on-chip".
- El pie de la Fig. 1 pide una coincidencia "precisa" entre 1/f_rep y el tiempo de vuelta, pero las Secs. II.2 y II.4 muestran un amarre con tolerancia de decenas de kHz.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Para el anillo en agua (Q_L ≈ 10⁴, P_th CW ~ 10² W), el bombeo pulsado es la única vía teórica de bajar la potencia media. La reducción es del orden del ciclo de trabajo, pero exige f_rep = FSR. Con R ≈ 18 µm, el FSR ≈ 1.2 THz no es alcanzable con una fuente pulsada normal; habría que bombear cada N vueltas, lo que diluye la ventaja.
- En la LLE (paso 7) el bombeo pulsado se modela como un término F(φ) con M+1 modos en fase. Ver la ficha de Anderson 2021, que escribe esa ecuación explícitamente.
- **Precisión a la guía:** "Obrzud demuestra el solitón determinista bajo el umbral CW" es correcto, pero **en una cavidad Fabry–Pérot de fibra con β₂ anómalo y Q ≈ 3 × 10⁷, no en un chip**.

## Frases textuales útiles
- El método "is transferable to other nonlinear (micro-)resonators, including on-chip, integrated resonators" (Sec. III).
- El solitón único se forma con 3 mW, por debajo del umbral paramétrico y del umbral de biestabilidad térmica (Sec. II.2; paráfrasis).

## Referencias que vale la pena seguir
- Herr, T. et al., *Nat. Photon.* 8, 145 (2014), doi:10.1038/nphoton.2013.343.
- Lobanov, V. et al., *Opt. Express* 23, 7713 (2015), doi:10.1364/OE.23.007713: platicones en GVD normal.
- Xue, X. et al., *Nat. Photon.* 9, 594 (2015): pulsos oscuros.
- Obrzud, E. et al., "A microphotonic astrocomb", *Nat. Photon.* 13, 31 (2019).
