---
titulo: "Octave-spanning dissipative Kerr soliton frequency combs in Si3N4 microresonators"
autores: "Pfeiffer, Herkommer, Liu, Guo, Karpov, Lucas, Zervas, Kippenberg"
anio: 2017
revista: "Optica 4, 684–691"
doi: "10.1364/OPTICA.4.000684"
arxiv: "1701.08594"
acceso: "LEÍDO VÍA arXiv"
url_leida: "https://arxiv.org/abs/1701.08594 (fuente LaTeX e-print; la versión del editor es acceso abierto)"
fecha_lectura: 2026-11-19
tema: "03-teoria-microanillos"
palabras_clave: [DKS, octava, Si3N4, Damascene, D4, dos ondas dispersivas, 1 THz FSR, tolerancia de espesor, 1.3 um]
relevancia_proyecto: media
---

# Pfeiffer et al. 2017 — DKS de octava en Si₃N₄ con FSR de 1 THz y dos ondas dispersivas

## Resumen (3–5 líneas)
Con el proceso Damascene fotónico se fabrican anillos de Si₃N₄ de FSR 1 THz ($r\approx23$ µm) con dispersión diseñada para emitir dos ondas dispersivas (~1 µm y ~2 µm, con $D_4<0$ dominante). Se obtienen DKS de octava con ~100 mW (bomba en 1.3 y 1.55 µm), incluido un solitón único de >200 THz con OD en 850 nm. Se cuantifica la sensibilidad al espesor: 10 nm de altura desplazan la OD de baja frecuencia 5 THz. La medida de respuesta a modulación (resonancias $\mathcal S$ y $\mathcal C$) identifica los estados solitónicos.

## Pregunta y contexto
Lograr peines DKS de octava con potencia baja y control litográfico de la posición de las OD, a escala de oblea.

## Plataforma / dispositivo
| Parámetro | Valor | Dónde |
|---|---|---|
| Proceso | Damascene fotónico (Si₃N₄ LPCVD, CMP) | sec. 2 |
| Radio del anillo | ≈ 23 µm (FSR 1 THz) | texto |
| Guía del anillo (diseño a 1.3 µm) | **altura 0.74 µm, ancho 1.425 µm**, totalmente cubierta de SiO₂, pared a 82° | sec. 2 |
| Guía bus | 0.5 µm × 0.67 µm (alta idealidad hacia TE₀₀) | Fig. 2f |
| $\kappa_0/2\pi$ | 100 MHz típico → $\mathcal F\approx10^4$ cargada en acoplo crítico | sec. 1 |
| $D_2/2\pi$ | $\mathcal O(20$ MHz) (HOD no medible con su montaje) | sec. 2 |
| Bomba | ECDL de 1.3 µm con SOA (máx. 0.75 W) o 1.55 µm; ~3 dB por faceta | sec. 2 |

## Métodos
- FEM de la dispersión del TE₀₀, FDTD 3D para el acoplador.
- Simulación LLE (cita a Coen 2013 y Lugiato 1987) de un anillo críticamente acoplado con $\kappa/2\pi=200$ MHz y 75 mW (Fig. 1b,c).
- Experimento: espectros con hasta 3 OSA, batidos con un láser de 1064 nm y respuesta a modulación de fase con VNA.

## Resultados principales
| Magnitud | Valor | Unidades | Dónde |
|---|---|---|---|
| Sensibilidad de la OD de baja frecuencia a la altura | 5 THz (Δλ ≈ 100 nm) por 10 nm | THz/10 nm | sec. 2 |
| Sensibilidad de la OD de alta frecuencia al ancho | ~25 THz por −50 nm de ancho | THz | sec. 2 |
| Dispersión entre chips de la OD baja | 5.5 THz alrededor del objetivo de 150 THz → ±10 nm de altura | THz | sec. 2 |
| Variación de altura en oblea (CMP) | máx. 25 nm para 800 nm | nm | sec. 2 |
| Solitón único a 1.55 µm | 24.85 THz a −3 dB (12.7 fs), $P_{bus}=455$ mW, desintonía ~7 GHz | — | sec. 5, Fig. 5a |
| Solitón único a 1.3 µm | >200 THz de extensión, OD en 850 nm | — | Fig. 5b |
| Estado multisolitón / uMI de octava | $P_{bus}=125$ mW | mW | sec. 4 |

## Ecuaciones clave
- $D_{int}(\mu)\equiv\omega_\mu-(\omega_0-D_1\mu)=\frac{D_2\mu^2}{2!}+\frac{D_3\mu^3}{3!}+\dots$ (ecuación sin número, sec. 1). **Errata de signo:** debe ser $\omega_0+D_1\mu$. Los DKS requieren $D_2>0$.
- Criterio de OD: $D_{int}(\mu)=0$ (aproximado; la OD de alta frecuencia simulada se desplaza respecto de él). Con $D_4<0$ dominante hay dos posiciones de OD.

## Figuras clave
- Fig. 1: SEM del anillo de 1 THz; potencia intracavidad simulada con dos OD (75 mW, $\kappa/2\pi=200$ MHz); espectro y $D_{int}/2\pi$ diseñado.
- Fig. 2: no uniformidad del CMP (*bow*, carga local), guía bus de 0.5 × 0.67 µm.
- Fig. 3: $D_{int}$ simulado para varias alturas y espectros uMI de octava de tres chips.
- Fig. 4: estados de peine con su respuesta $\mathcal S$/$\mathcal C$.
- Fig. 5: solitones únicos de octava a 1.55 µm y 1.3 µm.

## Limitaciones y advertencias de los autores
- Escalones en la transmisión no siempre son solitones (cambios entre estados no solitónicos, desdoblamiento de resonancias).
- Los solitones únicos aparecen cerca de AMX que deforman la envolvente sech².
- No se pudo medir la HOD.

## Relevancia para el proyecto (SiN 400 nm, dispersión normal, 1550 nm, agua, add-drop)
- Confirma la cifra de la guía "10 nm de espesor mueven la OD 5 THz" y que las octavas DKS requieren ~740–800 nm de espesor. Con 400 nm no aplica.
- Útil como ejemplo de cuánto importa el espesor real de la película en el FDE: un ±10 nm en la guía del proyecto cambia $\beta_2$ y $D_{int}$, así que conviene barrer el espesor en el paso 3 del plan.
- La LLE del artículo usa $\kappa/2\pi=200$ MHz y 75 mW. Es un caso de prueba posible con los $D_{int}$ de Fig. 1c, pero ese $D_{int}$ no está tabulado.

## Frases textuales útiles
- "a waveguide height deviation of only 10 nm causes a shift of the low frequency dispersive wave position by 5 THz (i.e. ca. Δλ=100 nm in wavelength)" (sec. 2).
- "we found that abrupt changes in the transmitted power do not necessarily originate from soliton formation" (sec. 4).

## Referencias que vale la pena seguir
- Pfeiffer et al., Optica 3, 20 (2016): proceso Damascene.
- Pfeiffer et al., Phys. Rev. Applied 7, 024026 (2017): idealidad del acoplo.
- Guo et al., Nat. Phys. 13, 94 (2017): respuesta $\mathcal S$/$\mathcal C$ y *backward tuning*.
- Li et al., Optica 4, 193 (2017): octava DKS en Si₃N₄ (NIST).
- Brasch et al., Science 351, 357 (2016): Cherenkov.
