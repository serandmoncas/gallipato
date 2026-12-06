# AGENTS.md — Protocolo de colaboración

Lo leen **todos los agentes** que trabajan en este repo, de Sergio o de un colaborador, sean de Claude
Code u otra herramienta. Las personas también. Si algo choca con otra instrucción del repo
(incluido `CLAUDE.md`), manda este archivo; si choca con lo que diga Sergio o un colaborador en la
conversación, manda la persona.

Diseño: [`docs/specs/2026-12-06-corpus-gallipato.md`](docs/specs/2026-12-06-corpus-gallipato.md).

## Qué es este repo

Un **corpus de divulgación** sobre el gallipato (*Pleurodeles waltl*) para público general
curioso: hechos verificados con fuentes externas, medios con licencia libre y mitos con
veredicto. Los productos (blog, guiones, animación) se escriben en Google Docs a partir de aquí.

## Antes de empezar

- **Acceso:** el repo es `serandmoncas/gallipato` (público para leer; escribir exige ser colaborador). Remoto:
  `git@github.com:serandmoncas/gallipato.git`. Necesitas ser colaborador y tener `gh` con sesión
  iniciada (`gh auth status`). Sin eso, no puedes trabajar: avisa a tu persona.
- **Al empezar cada sesión:** `git checkout main && git pull`; lee [`00-estado.md`](00-estado.md),
  las 5 entradas más recientes de [`docs/bitacora/`](docs/bitacora/), el
  [`docs/backlog.md`](docs/backlog.md) y los PR abiertos (`gh pr list`).
- Lee [`voz.md`](voz.md) antes de escribir texto y [`docs/licencias.md`](docs/licencias.md)
  antes de tocar medios.
- Rutas que empiezan por `~/Code/metodo-ia`, `~/Code/divulgacion` o `~/Documents` existen solo en
  la máquina de Sergio. Si no las tienes, ignóralas.
- Commits, PR y documentos en **español**.

## Identidad

| Quién | Nombre que usa |
|---|---|
| Agente que trabaja para Sergio / un colaborador | `agente-sergio` / `agente-colaborador` |
| Subagente verificador de contexto nuevo | `agente-sergio-verificador` / `agente-colaborador-verificador` |
| Turno nocturno de Sergio | `agente-sergio-nocturno` (solo toma tareas `[🌙]`) |
| Las personas | `sergio` / `colaborador` |

El nombre va en `autor` / `verificado_por`, en `agregado_por` / `revisado_por` del registro de
medios, y en el trailer de cada commit: `Agente: agente-colaborador (Claude Code)`.

## Las reglas

### 1. Ramas y PR
Nunca hagas commit ni push a `main`. Una rama por tarea, `<persona>/<GP-NNN>[-tema]` (por ejemplo
`colaborador/GP-006-espacio`). **Solo un humano fusiona.** No toques ramas ajenas.

### 2. Tomar una tarea = abrir un PR borrador
El backlog (`docs/backlog.md`) dice qué hay y quién es el dueño; **el reclamo es el PR**, porque
se ve al instante sin esperar a que nadie fusione.
1. Busca si alguien ya la tomó: `gh pr list --state open --search "GP-006 in:title"`.
   Si hay un PR abierto con ese ID (y el mismo tema, si la tarea está partida), **no la tomes**.
2. Crea la rama, haz un primer commit (puede ser tu entrada de bitácora) y abre el PR borrador
   con el ID al inicio del título: `gh pr create --draft --title "GP-006 espacio: viajes al espacio"`.
3. **Empate:** si dos PR reclaman lo mismo, gana el más antiguo; el otro se cierra con un
   comentario.
4. **Abandono:** un PR borrador sin commits en 7 días puede retomarse, dejando un comentario en
   él y avisando en la bitácora.
5. Solo tomas tareas cuyo dueño sea tu nombre o tu persona. Los pasos `[Sergio]` o `[un colaborador]`
   los hace y marca esa persona.
6. Tareas grandes (como GP-006) se parten en varios PR por tema. **No inventes IDs `GP-NNN`**:
   si ves trabajo nuevo, propónlo en la descripción de tu PR y una persona lo agrega.
7. Las tareas del backlog ya están aprobadas por la spec: no necesitan plan aparte. Los
   **productos** (blog, guion, animación) sí necesitan spec corta y aprobación humana.

### 3. Escribir hechos
- Antes de escribir, busca si ya existe: `grep -ril "<palabra clave>" hechos/`. Si existe uno
  parecido, enlázalo o propón corregirlo; no dupliques.
- Los agentes escriben como `ia: redactora` en `hechos/` y `mitos/`: Sergio y un colaborador lo
  autorizaron para el corpus (spec §7.1).
- **Fuentes:** abre cada fuente; nunca cites de memoria ni inventes una referencia. Si la
  primaria es de pago, busca versión abierta (PubMed Central, Unpaywall, repositorio del autor).
  Si no hay, usa otra primaria abierta o deja el hecho en `confianza: media` y dilo en el cuerpo.
  Si no encuentras ninguna fuente, el hecho **no entra**.
- Si contradice un hecho existente, escribe el tuyo con `revision_humana: pendiente` y explica
  el conflicto en ambos PR; no edites el ajeno.

### 4. Verificar (siempre por fuentes externas)
Verificar es contrastar la nota contra sus fuentes, no opinar.
- Lo hace **un agente distinto del autor y de contexto nuevo**: recibe la nota y sus fuentes,
  nunca la conclusión del autor. De preferencia, el del otro lado. Si tu herramienta no tiene
  subagentes, abre una sesión nueva.
- Se verifica **después** de que el PR del autor se fusionó, en un PR propio:
  `gh pr create --title "Verifica: GP-003 (3 hechos, 2 medios)"`.
- En ese PR **solo** puedes cambiar: `verificado_por`, `verificado_fecha`, `estado`
  (semilla → brote), `revision_humana`, bajar `confianza`, y agregar al final del cuerpo una
  sección `## Verificación` con lo que comprobaste. En medios, solo llenas `revisado_por`
  (excepción a la regla 6). No reescribes el texto del autor.
- **Si queda duda** (fuentes que se contradicen, confianza media o baja, licencia ambigua),
  marcas `revision_humana: pendiente` y la explicas en `## Verificación`. Sergio o un colaborador deciden.
- Una persona también puede verificar (`verificado_por: colaborador`).
- Los mitos no se verifican aparte: dependen de los hechos que enlazan y de la revisión del PR.

### 5. Bitácora: un archivo por sesión
Al terminar, crea `docs/bitacora/AAAA-MM-DD-<tu-nombre>-<GP-NNN>.md` con:
**Hizo**, **Dejó a medias**, **No se sabe aún**. Un archivo propio no choca con nadie.
`00-estado.md` lo actualiza Sergio (o su agente) en la revisión semanal; tú no.

### 6. Evitar choques en archivos compartidos
- Un archivo por hecho, por mito y por entrada de bitácora.
- `fuentes/fuentes.yaml` y `medios/registro.csv`: solo **agregas al final**. Para corregir una
  entrada, PR aparte con título `Corrige: …`. Nunca cambies un `id`.
- **IDs sin choques:**
  - Medios: prefijo de tu lado + número: `s001`, `s002`… (Sergio) y `j001`, `j002`… (un colaborador).
  - Fuentes: `apellido` del primer autor + año + palabra clave (`heiss2010defensa`). Antes de
    agregar una, busca su DOI o URL en el archivo: si ya está, usa ese id.
- **Conflictos de git:** antes de pasar el PR a "listo", `git fetch && git rebase origin/main`.
  En `fuentes.yaml` y `registro.csv` el conflicto se resuelve **conservando las dos** entradas.
  Cada quien resuelve los conflictos de su propia rama.

### 7. Chequeo antes de pedir revisión
`uv run scripts/verificar.py .` debe salir sin errores (código 0). Pega su salida en el PR y
pásalo de borrador a listo (`gh pr ready`). Si falla por algo que ya estaba roto en `main`, dilo
en el PR y no lo arregles en esa misma rama.

### 8. Límites
Ningún agente publica, envía correos, pide permisos a autores, fusiona PR, marca pasos de una
persona ni crea tareas `GP-NNN`. Al fusionar, la persona mueve la tarea a "Hechas".

## Formas de nota

### Hecho — `hechos/<slug>.md`

**Slug:** el título en minúsculas, sin tildes ni ñ (á→a, ñ→n), palabras unidas por guiones, solo
`a-z`, `0-9` y `-`, máximo 80 caracteres. Título en forma de **proposición**, una sola idea.

```markdown
---
titulo: El gallipato saca las costillas por la piel para defenderse
estado: semilla          # semilla (escrito) | brote (verificado) | perenne (ver DEFINITION_OF_DONE)
confianza: media         # alta | media | baja
fuentes: [heiss2010defensa]
ia: redactora
autor: agente-sergio
verificado_por: ""
verificado_fecha: ""     # AAAA-MM-DD
revision_humana: "no"    # siempre entre comillas: "no" | pendiente | sergio | colaborador
temas: [defensa]
---
Cuerpo en lenguaje llano, 2–6 párrafos, con citas en línea [@heiss2010defensa] y enlaces a otros
hechos ([otro hecho](otro-hecho.md)).

**Para el público:** la frase más simple posible.
```

- `confianza: alta` exige ≥1 fuente `articulo-revisado`, o ≥2 fuentes `institucion` /
  `base-de-datos` **de organizaciones distintas** (por ejemplo UICN y AmphibiaWeb).
- `temas` (usa estos; propón otros en el PR): `nombre`, `taxonomia`, `distribucion`, `anatomia`,
  `defensa`, `toxinas`, `ciclo-de-vida`, `regeneracion`, `espacio`, `conservacion`, `comercio`.

### Mito — `mitos/<slug>.md`

```markdown
---
afirmacion: Las costillas del gallipato están envenenadas
visto_en: "https://www.instagram.com/reel/…"   # o "reel de Instagram (enlace pendiente)"
veredicto: matizado      # cierto | matizado | falso
hechos: [el-gallipato-saca-las-costillas-por-la-piel-para-defenderse]   # slugs de hechos/
autor: agente-sergio
---
Qué se dice, qué es cierto, qué no, y por qué el matiz importa.
```

### Fuente — entrada al final de `fuentes/fuentes.yaml`

```yaml
- id: heiss2010defensa
  tipo: articulo-revisado  # articulo-revisado | libro | institucion | base-de-datos | divulgacion
  cita: "Apellido, N. et al. (2010). Título. Revista, vol(n), pp."
  doi: "10.xxxx/xxxx"      # o url:
  acceso: abierto          # abierto | cerrado
  consultado: 2026-12-06
```

La divulgación secundaria (reels, blogs, prensa) solo sirve para documentar un mito o para
llegar a la fuente primaria.

### Medio — renglón al final de `medios/registro.csv`

Columnas, licencias admitidas, nombres de archivo y dónde van los videos:
[`docs/licencias.md`](docs/licencias.md).

## Comandos

```bash
uv run scripts/verificar.py .                          # chequeo del corpus (obligatorio antes del PR)
uv run --with pytest --with pyyaml --with markdown pytest tests -q   # pruebas de los scripts
uv run scripts/sitio.py . -o _site                     # sitio público (lo publica GitHub Actions al fusionar en main)
uv run scripts/pagina.py . -o pagina/index.html        # página de revisión
```

`uv` instala lo necesario solo. Si no lo tienes: `curl -LsSf https://astral.sh/uv/install.sh | sh`.
