# Gallipato

**Lee [`AGENTS.md`](AGENTS.md) antes de cualquier tarea.** Es el protocolo compartido con un colaborador y sus agentes.

Este proyecto sigue el **Método IA** (`~/Code/metodo-ia/METODO.md`). La ficha del
proyecto está en [`PROYECTO.md`](PROYECTO.md): léela antes de proponer trabajo.

## Comandos

<!-- Lo más útil de este archivo: el comando que verifica. Una línea. -->
- Verificar el método: `~/Code/metodo-ia/scripts/verificar-proyecto.sh .`
- Verificar el corpus: `uv run scripts/verificar.py .`

## Convenciones

- Idioma de documentos y commits: español.
- Specs en `docs/specs/AAAA-MM-DD-<tema>.md`; planes en `docs/plans/`.
  Esto aplica también a superpowers: nunca uses `docs/superpowers/`.
- Decisiones en `docs/decisiones/ADR-NNN-<tema>.md`. No se borran: se marcan
  "reemplazado por".
- La spec se escala al tamaño del cambio: S, M o L (`docs/specs/TEMPLATE.md`).

## Reglas de trabajo

- **Puerta de plan:** en cambios M o L, el plan se aprueba antes de producir. Las tareas
  `GP-NNN` del backlog ya están aprobadas por la spec.
- **Revisor independiente:** la verificación de M y L la hace un subagente de
  contexto nuevo que recibe el artefacto y la spec, nunca tu conclusión.
- **Honestidad:** un fallo se reporta con su salida y un paso saltado se declara.
  Lo que revisaste a ojo se llama "verificado manualmente".
- **Lo irreversible** (push a main, deploy, publicar, borrar, enviar) pide
  aprobación explícita cada vez.
- **Estado = lo que aún no se sabe.** No reportes porcentajes.

## Memoria (escalera)

1. Algo salió mal o se aprendió algo: entrada fechada en `docs/aprendizajes.md`.
2. Se repite: pasa a **Gotchas** (abajo).
3. Se sigue ignorando o es crítico: se propone como chequeo automático.

## Gotchas

<!-- Vacío al inicio. Máx. ~15. Se podan en la revisión semanal. -->


## Contenido

- **La voz es del autor.** Lee [`voz.md`](voz.md) antes de tocar cualquier texto.
- **Escalera de roles de la IA** (de menor a mayor riesgo para la voz). Usa el
  más bajo que sirva y regístralo en el campo `ia` de la nota:
  `entrevistadora` → `editora` → `lectora` → `correctora` → `verificadora` →
  `redactora`.
- Como `redactora` solo trabajas si el autor lo pide. En `hechos/` y `mitos/` está
  autorizado por Sergio y un colaborador (spec §7.1); en productos, no.
- **Unidad = nota atómica** (`hechos/` y `mitos/`): una idea, título-proposición y
  enlaces de entrada y salida. Los **productos** (`productos/`) ordenan hechos para
  cada pieza.
- **Fuentes:** todo dato o cita lleva fuente verificada. Nunca inventes una
  referencia. Si no la encuentras, el hecho no entra (regla 3 de `AGENTS.md`).
- **Revisión:** un subagente "lector frío" de contexto nuevo, con
  `docs/rubrica-lector-frio.md`. No reemplaza a los lectores beta humanos.
- **Divulgación:** cada nota declara su campo `ia`; cada producto dice qué hizo la IA.
