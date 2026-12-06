# Definición de hecho — corpus del gallipato

## Hecho: `semilla` → `brote`

- [ ] Título-proposición, una sola idea, slug válido.
- [ ] Cada afirmación tiene fuente abierta y revisada por quien la escribió.
- [ ] Lo verificó otro agente o persona, de contexto nuevo, contra las fuentes (regla 4 de `AGENTS.md`).
- [ ] `uv run scripts/verificar.py .` sin errores.

## Hecho: `brote` → `perenne`

Lo marca **una persona** (Sergio o un colaborador), no un agente, cuando además:

- [ ] Tiene al menos 1 enlace de entrada y 1 de salida a otros hechos.
- [ ] Se entiende si se llega en frío (lector frío con `docs/rubrica-lector-frio.md`).
- [ ] Se aplicó la hoja de estilo de `voz.md` y el campo `ia` es honesto.
- [ ] Se usó en un producto sin que hubiera que corregirlo.

## Medio

- [ ] Licencia admitida y confirmada en la página de origen (`docs/licencias.md`).
- [ ] Atribución TASL lista para copiar.
- [ ] `revisado_por` lleno por alguien distinto de `agregado_por`.

## Corpus v1

- [ ] ≥15 hechos verificados, ≥10 medios (al menos 1 video del mecanismo o el hallazgo de que no
  existe libre), ≥3 mitos con veredicto.
- [ ] Sin `revision_humana: pendiente` sin decidir.
- [ ] Página de revisión regenerada y compartida.
