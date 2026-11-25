# Papers: cola de lectura y papers leídos

Carpeta de trabajo para los artículos del proyecto final. Los PDF están ignorados por git
(`bibliografia/*.pdf` en `.gitignore`; el repo es público).

## Estructura

```
bibliografia/papers/
├── por-leer/                  ← COLA. Aquí se dejan los PDF nuevos. Debe quedar VACÍA después de cada tanda.
└── leidos/
    └── AAAA-MM-DD/            ← una carpeta por tanda de lectura (fecha en que se leyeron)
        └── *.pdf              ← los PDF de esa tanda, con su nombre original o AAAA-autor-palabraclave.pdf
```

## Flujo

1. Juanes deja los PDF en `por-leer/`.
2. Claude los lee (ver `proyecto-final/lecturas/README.md` para el formato de las fichas) y actualiza la ficha de cada artículo en `proyecto-final/lecturas/`.
3. Al terminar la tanda, Claude mueve los PDF a `leidos/AAAA-MM-DD/` con la fecha de lectura. `por-leer/` queda vacía.
4. Un PDF nunca se borra: pasa de la cola a `leidos/`.

Las fichas `.md` siempre se conservan. Los PDF de `leidos/` son la copia de referencia.
