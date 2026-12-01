---
name: genera-contextualizacion
description: Generar un handoff (traspaso de contexto) del trabajo hecho en la sesión y guardarlo con fecha en notas/handoffs/, para que otro agente o una sesión nueva continúe sin la conversación y ahorrando tokens. Úsala SIEMPRE que Juanes diga "Genera contextualizacion" (con o sin tilde, en cualquier mayúscula), "genera el handoff", "haz el traspaso" o pida dejar el contexto listo para otro agente o para cerrar la sesión.
---

# Genera contextualización: handoff fechado

Orden de Juanes (2026-11-29): **"Genera contextualizacion"** significa siempre crear un handoff
nuevo con las 5 secciones fijas y guardarlo en `notas/handoffs/`. Sirve para pasarle todo el
contexto a cada agente o sesión y seguir trabajando sin releer la conversación.

## Quién lo escribe

El **modelo principal** lo escribe directamente. Solo él conoce lo que pasó en la sesión, incluidos
los intentos fallidos. No se delega a `documentalista`: el encargo tendría que contener el
handoff entero. Esta es una excepción explícita al reparto de `CLAUDE.md`.

## Pasos

1. **Reunir hechos, no recuerdos.** Antes de escribir:
   - `git status --short` y `git log --oneline -5`: qué cambió y qué no tiene commit;
   - el último handoff de `notas/handoffs/`, si existe: qué se heredó y qué se cerró;
   - la primera entrada de `notas/bitacora-sesiones.md` y el `ESTADO.md` del estudio activo
     (lo nombra `CLAUDE.md`, sección "Proyecto final: decisiones vigentes").
   Las cifras se copian de `salida.json`, `ESTADO.md` o la salida real de los comandos, nunca de
   memoria. Lo que no se pudo comprobar se marca "sin verificar".
2. **Nombre del archivo:** `notas/handoffs/AAAA-MM-DD_HHMM_<tema-corto>.md`. La hora sale de
   `date +%Y-%m-%d_%H%M`. El tema va en kebab-case, por ejemplo `anillos-paso12`. No se sobrescribe
   nunca un handoff anterior: cada orden crea uno nuevo.
3. **Escribirlo con la plantilla de abajo**, en español. El texto es denso y se escribe para un
   agente que no vio nada: rutas completas desde la raíz del repo, cifras con unidades y comandos
   exactos.
4. **Actualizar el índice** `notas/handoffs/README.md` con una línea al principio:
   `- [AAAA-MM-DD HH:MM — tema](archivo.md) — una frase`.
5. **Responder a Juanes** con la ruta del handoff y la frase con la que una sesión nueva debe
   arrancar:
   > Lee `notas/handoffs/<archivo>.md` y continúa con el primer paso de la sección 5.

## Plantilla (las 5 secciones son obligatorias y van en este orden)

```markdown
# Handoff AAAA-MM-DD HH:MM — <tema>

Rama: `<rama>` · Último commit: `<hash> <mensaje>` · Handoff anterior: `<archivo o "ninguno">`

## 1. Objetivo
El objetivo del proyecto en 2–3 líneas, y el objetivo concreto de esta sesión.

## 2. En qué estado terminó todo
Qué funciona y está validado, con sus cifras clave. Qué quedó a medias.
Qué espera una decisión de Juanes. Qué procesos quedan corriendo (o "ninguno").

## 3. Qué archivos se cambiaron y qué se tocó
Tabla con columnas: archivo | qué cambió | ¿commit?
También los archivos generados (figuras, PDF, resultados) y los que se leyeron como fuente clave.

## 4. Qué intentos fallaron
Para cada intento: qué se intentó, por qué falló (error exacto si es corto) y cómo se resolvió o
por qué se abandonó. Incluye también lo que el sistema de permisos bloqueó. Así el siguiente
agente no lo repite.

## 5. Próximos pasos
Lista numerada y priorizada. Cada paso es ejecutable: qué hacer, en qué archivo y con qué criterio
de terminado. Al final, las reglas que el siguiente agente debe respetar en esos pasos.
```

## Reglas

- **El repo es público.** Un handoff nunca lleva IP, cuenta ni licencia del cluster, contraseñas,
  el correo de Juanes ni índices o límites del PDK de ANT.
- No sustituye a la bitácora. Si la sesión se cierra, también se registra en
  `notas/bitacora-sesiones.md`, como pide `CLAUDE.md`.
- No hace commit. El handoff queda como archivo nuevo hasta que Juanes pida el commit.
