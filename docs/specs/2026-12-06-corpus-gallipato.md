# Diseño — Corpus de divulgación del gallipato (v1)

> **Actualización (8 dic 2026):** el colaborador con quien empezó el proyecto no participará. El proyecto
> sigue como proyecto personal de Sergio; el protocolo de `AGENTS.md` queda en genérico para colaboradores futuros.

- **Fecha:** 2026-12-06
- **Autores:** Sergio Monsalve y un colaborador; redactado con Claude
- **Tamaño:** L (proyecto nuevo, colaborativo)
- **Estado:** borrador para aprobación de Sergio
- **Colaborador:** un colaborador trabaja con Claude Code; empiezan el 2026-12-06

## 1. Intención y porqué

Sergio y un colaborador conocieron al gallipato (*Pleurodeles waltl*) por un reel de Instagram. Lo que
los enganchó fue su defensa: el animal rota las costillas y las saca por la piel, cargadas de
secreción tóxica. Quieren divulgarlo a un **público general curioso** en sus blogs, canales de
YouTube y redes.

No quieren una sola pieza. Quieren **un corpus primero**: hechos verificados con fuente, y fotos
y videos con permisos que permitan publicar. Sobre ese corpus harán **varias iteraciones entre
los dos** para sacar subproductos que valgan la pena compartir (texto para blog, guion de video,
animación, piezas cortas).

El corpus es la base común. Si está bien hecho, cada subproducto sale rápido y sin miedo a
publicar algo falso o con derechos ajenos.

**Ángulo propuesto (de Claude, a validar):** "lo que el reel no te contó". Las costillas no
están envenenadas: se untan del veneno de la piel al atravesarla. El corpus debe registrar esos
matices frente a lo que circula en redes.

## 2. Metas

1. **Hechos verificados:** notas atómicas, una idea por nota, cada una con fuentes, nivel de
   confianza y quién la verificó.
2. **Registro de medios:** cada foto o video con autor, licencia, enlace de origen, atribución
   lista para copiar y para qué usos sirve.
3. **Colaboración entre agentes:** instrucciones para que los agentes de Sergio y los de un colaborador
   trabajen sobre el mismo repo sin pisarse y verificándose entre sí.
4. **Página de revisión:** una vista legible del corpus (artifact) para que los humanos revisen
   sin abrir git.
5. **Chequeo automático:** un script que diga si el corpus está sano (frontmatter completo,
   fuentes existentes, licencias permitidas, archivos registrados).

## 3. No-metas (en esta fase)

- Producir los subproductos (blog, video, animación). Vienen en iteraciones posteriores, cada
  una con su propia spec corta.
- Montar un sitio público (Quartz u otro).
- Cubrir otras especies de urodelos más allá de lo necesario para comparar.

## 4. Anti-metas (fracaso aunque "funcione")

- Publicar o dejar marcado como usable un medio cuya licencia no está clara.
- Un hecho sin fuente, o respaldado solo por divulgación secundaria (reels, blogs, notas de
  prensa) cuando existe la fuente primaria.
- Repetir el mito viral ("costillas envenenadas") sin matiz.
- Presentar una imagen generada por IA como fotografía real, o sin marcarla como IA.
- Que el corpus termine siendo de un solo autor: la colaboración es el punto.

## 5. Restricciones

- Idioma: español. Nombres científicos en cursiva.
- Sigue el **Método IA** (`~/Code/metodo-ia/METODO.md`), **variante contenido** (C1–C8): nota
  atómica con título-proposición, madurez como metadato, divulgación del rol de la IA.
- Repo **privado** en GitHub bajo `serandmoncas/gallipato`, remoto vía alias SSH
  `github-serandmoncas`. un colaborador entra como colaborador.
- Registrar el proyecto en la cartera de la bóveda (lo hace la skill `aplicar-metodo`).
- Lo irreversible (merge a `main`, publicar, enviar correos) lo aprueba un humano.

## 6. Enfoques considerados

| Enfoque | Ventaja | Costo | Decisión |
|---|---|---|---|
| **A. Proyecto propio `~/Code/gallipato` con Método IA** | Trazabilidad de fuentes y licencias; productos leen de una sola fuente; historial por iteración | Algo de estructura inicial; un colaborador necesita acceso al repo | **Elegido por Sergio** |
| B. Carpeta dentro de `~/Code/divulgacion` | Rápido, skills a mano | Es el taller privado de Sergio; compartirlo expone todo; el corpus excede una pieza | Descartado |
| C. Doc vivo (Claude Docs / Google Docs) + Drive | Cómodo para editar y comentar | El registro de licencias se desordena; sin trazabilidad hecho→fuente | Descartado |

**GitHub para el corpus, Google Docs para redactar los productos** (decisión de Sergio y un colaborador, 6 dic): los textos y guiones se escriben y comentan juntos en Docs; los hechos, fuentes y medios viven en el repo.

Las skills de Divulgación (`guion-pieza-madre`, `adaptar-pieza`, `voz.md`) se usan **desde**
este repo cuando toque hacer piezas; no se copian.

## 7. Estructura del repo

```
gallipato/
├── AGENTS.md              # Protocolo de colaboración entre agentes (lo leen todos)
├── CLAUDE.md              # Método IA + "lee AGENTS.md primero"
├── PROYECTO.md            # Ficha: intención, apetito, corte, abandono
├── 00-estado.md           # Lo que aún no se sabe
├── README.md
├── hechos/                # Notas atómicas, una por hecho
│   └── el-gallipato-saca-las-costillas-por-la-piel-para-defenderse.md
├── fuentes/
│   └── fuentes.yaml       # Catálogo de fuentes con id estable
├── medios/
│   ├── registro.csv       # Un renglón por medio
│   ├── fotos/             # Archivos de imagen (en git)
│   └── videos/            # Ignorado por git; los videos viven en una carpeta compartida de Drive
├── mitos/                 # Afirmaciones que circulan y su veredicto
├── productos/             # Iteraciones futuras: productos/NN-<nombre>/vX/
├── scripts/
│   ├── verificar.py       # Chequeo del corpus
│   └── pagina.py          # Genera la página de revisión (HTML)
└── docs/
    ├── specs/  plans/  decisiones/
    ├── backlog.md         # Tareas con dueño
    ├── bitacora/          # Traspasos: un archivo por sesión
    ├── licencias.md       # Política de licencias y dónde buscar medios libres
    └── aprendizajes.md
```

### 7.1 Nota de hecho (`hechos/*.md`)

```yaml
---
titulo: El gallipato saca las costillas por la piel para defenderse
estado: semilla        # semilla | brote | perenne
confianza: alta        # alta | media | baja
fuentes: [heiss2009]   # ids de fuentes/fuentes.yaml
ia: redactora          # rol de la IA (escalera C5)
autor: agente-sergio   # quién la escribió
verificado_por: agente-colaborador  # distinto de autor; vacío si no se ha verificado
verificado_fecha: 2026-12-07
revision_humana: "no"  # "no" | pendiente | <persona>; "pendiente" si quedó duda
temas: [defensa, anatomia]
---
Cuerpo: la idea en lenguaje llano (2–6 párrafos), con cita en línea [@heiss2009], enlaces a
otras notas y una línea "Para el público" con la frase más simple posible.
```

### 7.2 Fuentes (`fuentes/fuentes.yaml`)

Cada fuente lleva: `id`, `tipo` (articulo-revisado, libro, institucion, base-de-datos,
divulgacion), cita completa, `doi` o `url`, `acceso` (abierto/cerrado) y `consultado`
(fecha). La divulgación secundaria se admite solo para ubicar la primaria o para documentar un
mito.

**Regla de verificación:** un hecho llega a `confianza: alta` con al menos una fuente primaria
revisada por pares, o con dos fuentes institucionales independientes (UICN, AmphibiaWeb, museo
o universidad). Con menos se queda en media o baja y lo dice.

### 7.3 Registro de medios (`medios/registro.csv`)

Columnas: `id, archivo, tipo (foto|video|ilustracion), descripcion, autor, fuente_url,
licencia, atribucion, usos_permitidos, no_comercial (si|no), generado_por_ia (si|no), agregado_por,
revisado_por, fecha`.

**Fuentes de medios previstas:** Wikimedia Commons, iNaturalist (la licencia va por
observación), Flickr con licencia CC, YouTube con licencia Creative Commons, Internet Archive y figuras o
videos suplementarios de artículos de acceso abierto con CC BY. **No se piden permisos por
escrito** (decisión de Sergio, 6 dic: agrega demasiado tiempo); solo se usa material que ya
tenga licencia libre. La política completa vive en `docs/licencias.md`.

**Licencias admitidas:** dominio público, CC0, CC BY, CC BY-SA (y las no comerciales, abajo).
Cualquier otra licencia, o una licencia dudosa, deja el medio fuera del corpus.

**CC BY-NC y CC BY-NC-SA se admiten mientras los canales no estén monetizados** (decisión de Sergio, 6 dic). Esos medios llevan `no_comercial: si` en el registro y `verificar.py` los lista aparte, para revisarlos el día que algún canal se monetice o promocione un negocio. CC BY-ND solo se usa sin modificar.

### 7.4 Mitos (`mitos/*.md`)

Una nota por afirmación que circula. Incluye dónde se vio (enlace), el veredicto (cierto,
matizado o falso) y los hechos que la corrigen. Es materia prima directa del ángulo "lo que el
reel no te contó".

## 8. Colaboración entre agentes (`AGENTS.md`)

> **Nota (6 dic, tras la lectura fría del protocolo):** `AGENTS.md` es la versión vigente y
> detalla estas reglas: el reclamo de una tarea es un PR borrador con el ID en el título (no una
> edición del backlog), la bitácora es un archivo por sesión, los ids de medios llevan prefijo de
> lado (`s001`, `j001`) y la verificación va en un PR propio después de fusionar.

`AGENTS.md` es el archivo que leen todos los agentes, sean de Claude Code, Codex u otros, de
Sergio o de un colaborador. `CLAUDE.md` solo lo referencia.

1. **Identidad.** Cada agente se identifica como `agente-sergio` o `agente-colaborador` (o
   `agente-<persona>-<herramienta>`) en el frontmatter (`autor`), en el registro y en el
   trailer del commit: `Agente: agente-sergio (Claude Code)`.
2. **Ramas y PR.** Nadie empuja a `main`. Cada agente trabaja en `<persona>/<tarea>` y abre un
   PR. Solo un humano fusiona.
3. **Tareas con dueño.** `docs/backlog.md` lista tareas con ID (`GP-001`…) y dueño (`[Sergio]`,
   `[Colaborador]`, `[agente-sergio]`, `[agente-colaborador]`, `[🌙]` para el turno nocturno). Para tomar una
   tarea, el agente la marca `en curso: <quién> desde <fecha>` en un commit propio antes de
   trabajar. Una tarea tomada no se toca.
4. **Verificación por fuentes externas.** Verificar es contrastar la nota contra sus fuentes, no
   opinar. Un hecho o medio no pasa de `semilla` sin `verificado_por` distinto de `autor`; puede
   ser un agente, de preferencia del otro lado (lo de `agente-sergio` lo verifica `agente-colaborador` y
   al revés) y siempre de contexto nuevo: recibe la nota y las fuentes, no la conclusión del autor.
   **Revisión humana solo si queda duda:** fuentes que se contradicen, confianza media o baja, o un
   medio con licencia ambigua. Entonces el verificador marca `revision_humana: pendiente` y Sergio
   o un colaborador deciden (decisión de Sergio, 6 dic).
5. **Traspaso.** Al terminar una sesión, el agente agrega una entrada en `docs/bitacora.md`:
   fecha, quién, qué hizo, qué dejó a medias y qué no se sabe aún.
6. **Archivos que evitan choques.** Un archivo por hecho y por mito. En `registro.csv` y
   `fuentes.yaml` solo se agregan renglones; para corregir uno existente se abre un PR que lo
   diga en el título.
7. **Chequeo antes de PR.** `uv run scripts/verificar.py .` debe pasar, y su salida va en el PR.
8. **Límites.** Ningún agente publica, envía correos ni marca pasos de un humano como hechos.

## 9. Página de revisión

`scripts/pagina.py` genera un HTML único con: lista de hechos (estado, confianza, verificador),
mitos con veredicto, galería de medios con licencia y atribución visibles, y pendientes del
backlog. Se publica como artifact privado de Sergio; él la comparte con un colaborador. Se regenera al
fusionar cambios.

## 10. Contenido semilla (lista de partida, no cerrada)

Identidad y nombre (por qué "gallipato"); distribución (península ibérica y Marruecos);
**mecanismo de defensa** (rotación de costillas, poros, secreción tóxica, cicatrización);
toxinas de la piel; tamaño y vida; ciclo de vida y metamorfosis; regeneración; viajes al espacio
como animal de laboratorio; estado de conservación (UICN) y amenazas; comercio como mascota y
especie exótica fuera de su rango (relevante para Colombia); mitos del reel.

## 11. Metas y pendientes priorizados (sin fechas)

**Sin fecha de corte ni criterio de abandono por ahora** (decisión de Sergio, 6 dic). Se
revisa en la revisión semanal de la cartera.

**Metas del corpus v1:** ≥15 hechos verificados, ≥10 medios con licencia clara (al menos 1 video
del mecanismo de defensa) y ≥3 mitos con veredicto.

**Pendientes, en orden:**
1. Montar el repo (Método IA), `AGENTS.md`, `verificar.py`, e invitar a un colaborador como colaborador.
2. Crear la carpeta compartida de Drive para videos.
3. Investigar y redactar los hechos del **mecanismo de defensa** (el núcleo) con sus fuentes.
4. Buscar medios libres del mecanismo, empezando por un video. Si no aparece ninguno con licencia
   libre, se anota como hallazgo: el mecanismo se mostrará con animación o ilustración propia en
   los productos.
5. Mitos del reel con veredicto.
6. Resto del contenido semilla (§10): identidad, distribución, ciclo de vida, regeneración,
   espacio, conservación, comercio como mascota.
7. Verificación cruzada de todo lo anterior y cola de revisión humana.
8. Página de revisión (`pagina.py`) publicada como artifact.

## 12. Decisiones de Claude (corregibles)

- Videos fuera de git (pesan). Viven en una carpeta compartida de Google Drive entre Sergio y un colaborador; en el registro van la URL de origen, el enlace de Drive y un hash. Así los dos pueden verificar el mismo archivo.
- Fuentes de pago: primero se busca versión de acceso abierto (repositorio del autor, PMC, Unpaywall). Si no hay, se busca otra fuente primaria abierta; si tampoco, el hecho queda en confianza media y lo dice. No se escriben correos a autores.
- `AGENTS.md` como protocolo neutro, para que sirva aunque un colaborador use otro agente.
- Formato YAML para fuentes y CSV para medios: ambos son fáciles de editar a mano y de leer
  por script.
- El ángulo "lo que el reel no te contó" queda como propuesta, no como decisión.

## 13. Lo que queda al constructor

Diseño visual de la página de revisión; detalles internos de los scripts; la redacción de
`AGENTS.md` y `docs/licencias.md` siguiendo esta spec; el orden de la investigación dentro del
contenido semilla.
