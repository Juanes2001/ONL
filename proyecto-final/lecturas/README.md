# Lecturas del proyecto final: fichas por artículo

Biblioteca de **fichas de lectura**: un `.md` por artículo, con toda la información importante del paper. Sirve para no tener que volver a leer el artículo y para dar contexto a agentes futuros.

## Organización

```
proyecto-final/lecturas/
├── README.md                     ← este índice
└── AAAA-MM-DD/                   ← fecha de lectura
    ├── INDICE.md                 ← tabla de todas las fichas de esa fecha
    └── NN-tema/
        ├── _resumen-grupo.md     ← tabla del grupo, no accesibles y contradicciones con la guía
        └── AAAA-primerautor-palabraclave.md   ← una ficha por artículo
```

Cada ficha empieza con un encabezado YAML con estos campos:
- `titulo`, `autores`, `anio`, `revista`, `doi`, `arxiv`;
- `acceso`: `LEÍDO COMPLETO`, `LEÍDO VÍA arXiv` o `NO ACCESIBLE (solo resumen)`;
- `url_leida`, `fecha_lectura`, `tema`, `palabras_clave`, `relevancia_proyecto`.

Después vienen siempre las mismas secciones:
1. resumen;
2. pregunta y contexto;
3. plataforma o dispositivo;
4. métodos;
5. tabla de resultados con su procedencia (sec./fig./ec.);
6. ecuaciones clave en LaTeX con su número;
7. figuras clave;
8. limitaciones;
9. relevancia para el proyecto;
10. frases textuales;
11. referencias que vale la pena seguir.

## De dónde salen los PDF

Juanes deja los PDF nuevos en `bibliografia/papers/por-leer/` (la cola). Se leen, se escribe o completa su ficha aquí, y al final se mueven a `bibliografia/papers/leidos/AAAA-MM-DD/` con la fecha de la tanda. **`por-leer/` siempre queda vacía.** Las reglas están en `bibliografia/papers/README.md`.

## Cómo usarlas (para personas y agentes)

- **Buscar por tema:** la carpeta `NN-tema`, o `grep -l "palabras_clave:.*n2" -r proyecto-final/lecturas`.
- **Buscar por relevancia:** `grep -l "relevancia_proyecto: alta" -r proyecto-final/lecturas`.
- **Qué falta descargar:** `grep -l "NO ACCESIBLE" -r proyecto-final/lecturas`, o la sección "Por descargar" de la guía impresa.
- Los datos de una ficha con `acceso: NO ACCESIBLE` salen solo del resumen público. No se citan como si se hubiera leído el texto completo.
- Al leer el PDF de un artículo NO ACCESIBLE (bajado por el proxy de la UNAL a `bibliografia/`), **se completa su ficha en el mismo archivo**: se cambia el campo `acceso` y se anota la nueva `fecha_lectura`. No se crea una ficha nueva.

## Contexto del proyecto (para un agente nuevo)

- **Plataforma:** Si₃N₄ LPCVD de 400 nm (fundición ANT), bombeo en 1550 nm y anillo add-drop sensor con cladding de agua (Q_L ≈ 10⁴).
- **Objetivos:** supercontinuo en una guía de dispersión normal (GNLSE) y dinámica del anillo (LLE add-drop). Los parámetros salen del FDE de Lumerical (`proyecto-final/simulaciones/seccion_v1/`).
- **Síntesis impresa:** `proyecto-final/guia-estado-del-arte/estado-del-arte-SiN-no-lineal.pdf`.
- **Informes de origen:** `proyecto-final/reports/`.

## Lecturas registradas

| Fecha | Carpeta | Artículos | Origen |
|---|---|---|---|
| 2026-11-19 | `2026-11-19/` | 44 (4 temas), todos leídos; 9 con PDF en `bibliografia/papers/leidos/2026-11-19/` | Referencias de la guía del estado del arte |
