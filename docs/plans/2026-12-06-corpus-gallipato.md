# Corpus del gallipato v1 — Plan de implementación

> **Para agentes:** SUB-SKILL OBLIGATORIA: usa superpowers:subagent-driven-development (recomendada) o superpowers:executing-plans para ejecutar este plan tarea por tarea. Los pasos usan casillas (`- [ ]`).

**Objetivo:** dejar listo el repo colaborativo del gallipato (Método IA, protocolo de agentes, chequeo automático, página de revisión) y sembrar el núcleo del corpus: el mecanismo de defensa, sus medios libres y los mitos del reel.

**Arquitectura:** un repo de Markdown, YAML y CSV. Dos scripts de Python sin servidor: `verificar.py` lee y valida el corpus y `pagina.py` reusa sus cargadores para generar un HTML. Las dependencias se declaran inline (PEP 723) y se corren con `uv run`, así un colaborador no instala nada a mano.

**Stack:** Python ≥3.12, PyYAML, pytest (vía `uv run --with`), git y GitHub (alias `github-serandmoncas`).

**Spec:** `docs/specs/2026-12-06-corpus-gallipato.md`. Léela antes de cada tarea: los valores exactos salen de ahí.

## Restricciones globales

- Todo en español: documentos, commits y mensajes de los scripts. Los nombres científicos van en cursiva en Markdown.
- Licencias admitidas: dominio público, CC0, CC BY, CC BY-SA, CC BY-NC, CC BY-NC-SA, CC BY-ND, CC BY-NC-ND. Cualquier otra, o una licencia dudosa, deja el medio fuera.
- `no_comercial: si` es obligatorio si la licencia contiene NC. Las licencias ND se marcan "solo sin modificar".
- **No se piden permisos por escrito.** No se escriben correos a autores.
- Un hecho deja de ser `semilla` solo con `verificado_por` no vacío y distinto de `autor`.
- `confianza: alta` exige ≥1 fuente `articulo-revisado` o ≥2 fuentes de tipo `institucion`/`base-de-datos`.
- Valores de `estado`: `semilla|brote|perenne`. De `confianza`: `alta|media|baja`. De `revision_humana`: `no|pendiente|<persona>`. De `veredicto`: `cierto|matizado|falso`.
- Nadie empuja a `main` después de la Tarea 4. Se trabaja en ramas `<persona>/<GP-NNN>` y por PR, y solo un humano fusiona.
- Trailer de commit de agentes: `Agente: agente-sergio (Claude Code)`, además del `Co-Authored-By` habitual.
- Requieren aprobación explícita de Sergio en el momento: crear el repo en GitHub, el primer push, invitar a un colaborador, compartir la carpeta de Drive y publicar el artifact.
- Metas del corpus v1 (las informa `verificar.py`, no lo hacen fallar): 15 hechos verificados, 10 medios, 3 mitos.

## Foco de revisión

1. **YAML de frontmatter mal formado o ausente** en un hecho. Debe salir un error con la ruta del archivo, no un traceback. Prueba: `test_frontmatter_roto_es_error_legible` (Tarea 3).
2. **Nombres con tildes o ñ** (`cañada.jpg`): macOS guarda los nombres en NFD y el CSV en NFC, y un archivo registrado parece "no existir". Hay que comparar normalizando a NFC. Prueba: `test_archivo_con_tilde_nfd_coincide` (Tarea 3).
3. **CSV guardado desde Excel o Sheets** con BOM o separador `;`. Debe leerse con `utf-8-sig`, y un separador incorrecto se reporta como "columnas faltantes". Prueba: `test_csv_con_bom_se_lee` (Tarea 3).
4. **Error de tipeo en un id de fuente** (`heis2009`). Se reporta con el hecho y el id. Prueba: `test_fuente_inexistente` (Tarea 3).
5. **Texto con `<`, `&` o comillas** en un título o una atribución. La página no debe romperse ni inyectar HTML. Prueba: `test_escapa_html` (Tarea 5).

---

### Tarea 1: Andamiaje con el Método IA

**Archivos:**
- Crear (con la skill `aplicar-metodo`, tipo **contenido**): `CLAUDE.md`, `PROYECTO.md`, `00-estado.md`, `README.md`, `voz.md`, `docs/{aprendizajes.md,DEFINITION_OF_DONE.md,chequeo-grafo.md,rubrica-lector-frio.md}`, `docs/decisiones/`, `docs/plans/.gitkeep`
- Crear: `.gitignore` (`medios/videos/*`, `!medios/videos/.gitkeep`, `.venv/`, `__pycache__/`, `.pytest_cache/`, `pagina/`)
- Crear: `hechos/.gitkeep`, `mitos/.gitkeep`, `productos/.gitkeep`, `medios/fotos/.gitkeep`, `medios/videos/.gitkeep`
- Modificar: la cartera la cartera de proyectos de Sergio (privada) (fila en Activos)

- [ ] **Paso 1:** `git init -b main` en `~/Code/gallipato` (el spec y este plan ya existen ahí).
- [ ] **Paso 2:** ejecuta la skill `aplicar-metodo`. En lugar de entrevistar, llena `PROYECTO.md` desde la spec:
  - **intención:** §1.
  - **para quién:** público general curioso.
  - **promesa:** las metas de §11.
  - **apetito:** "sin definir".
  - **fecha de corte:** "sin fecha (decisión de Sergio, 6 dic)".
  - **criterio de abandono:** "sin criterio por ahora; se revisa en la revisión semanal".
  - **Cynefin:** complicado.
  - **no-objetivos:** §3.

  En `voz.md` deja un borrador que remita a `~/Code/divulgacion/voz.md`, sin copiarlo.
- [ ] **Paso 3:** correr `~/Code/metodo-ia/scripts/verificar-proyecto.sh .`. Esperado: `OK — . cumple lo mínimo del método`.
- [ ] **Paso 4:** hacer commit solo de los archivos creados, incluidos el spec y el plan: `chore: aplica el Método IA al corpus del gallipato`.

### Tarea 2: Protocolo de colaboración y documentos de trabajo

**Archivos:**
- Crear: `AGENTS.md`. Las 8 reglas de la spec §8, redactadas como instrucciones a un agente. Incluye además:
  - las dos formas de nota (hecho §7.1, mito §7.4) con un ejemplo de frontmatter completo;
  - los comandos de la Tarea 3;
  - "Al empezar una sesión: lee `00-estado.md`, `docs/bitacora.md` (últimas 5 entradas) y `docs/backlog.md`".
- Modificar: `CLAUDE.md`. Primera línea bajo el título: "**Lee [`AGENTS.md`](AGENTS.md) antes de cualquier tarea.** Es el protocolo para todos los agentes (y para colaboradores futuros)." El archivo se mantiene en ≤200 líneas.
- Crear: `docs/backlog.md`. Una tarea por cada pendiente de la spec §11, en el mismo orden, como `GP-001`…`GP-008`, cada una con su dueño:
  - **GP-001:** `[agente-sergio]`.
  - **GP-002:** `[Sergio]` (crear y compartir la carpeta de Drive).
  - **GP-003 a GP-005:** `[agente-sergio]`.
  - **GP-006:** `[agente-colaborador]`.
  - **GP-007:** cruzado (cada lado verifica lo del otro).
  - **GP-008:** `[agente-sergio]`.
- Crear: `docs/bitacora.md`, con el formato de entrada (fecha · quién · hizo · dejó a medias · no se sabe aún) y la primera entrada de hoy.
- Crear: `docs/licencias.md`. Lleva:
  - la lista admitida (Restricciones globales);
  - la regla NC/ND;
  - "no se piden permisos";
  - dónde buscar: Wikimedia Commons, iNaturalist con filtro de licencia, Flickr CC, YouTube con filtro Creative Commons, Internet Archive, material suplementario CC BY de artículos de acceso abierto;
  - cómo escribir la `atribucion` (formato TASL: título, autor, fuente, licencia).
- Crear: `fuentes/fuentes.yaml` (lista vacía `[]` con un comentario que muestre el esquema de §7.2) y `medios/registro.csv` (solo el encabezado de §7.3, en ese orden).

- [ ] **Paso 1:** escribir los archivos.
- [ ] **Paso 2:** revisor de contexto nuevo. Recibe `AGENTS.md` y la spec, y responde: "Si fueras el agente de un colaborador y solo leyeras AGENTS.md, ¿qué harías mal o no sabrías hacer?". Corregir lo que reporte.
- [ ] **Paso 3:** correr `verificar-proyecto.sh .`. Esperado: OK.
- [ ] **Paso 4:** commit `docs: protocolo de agentes, backlog y política de licencias`.

### Tarea 3: `verificar.py`

**Archivos:**
- Crear: `scripts/corpus.py` (cargadores compartidos), `scripts/verificar.py` (CLI), `tests/test_verificar.py`, `tests/conftest.py` (fixture `corpus_minimo(tmp_path)` que arma un corpus válido: 1 fuente, 1 hecho, 1 foto registrada, 1 mito)

**Interfaces:**
- Produce (en `scripts/corpus.py`):
  - `cargar_hechos(raiz: Path) -> list[Nota]`
  - `cargar_mitos(raiz: Path) -> list[Nota]`
  - `cargar_fuentes(raiz: Path) -> dict[str, dict]`
  - `cargar_medios(raiz: Path) -> list[dict]`
  - `Nota` es un dataclass con `ruta: Path`, `slug: str`, `meta: dict`, `cuerpo: str` y `error: str | None`. Si el frontmatter no se pudo leer, `error` lleva el motivo y `meta` queda `{}`.
- Produce (en `scripts/verificar.py`):
  - `verificar(raiz: Path) -> Informe`, donde `Informe` es un dataclass con `errores: list[str]`, `avisos: list[str]` y `conteos: dict[str, int]`, con las claves `hechos`, `hechos_verificados`, `medios`, `no_comercial`, `mitos` y `revision_pendiente`.
  - CLI `uv run scripts/verificar.py [raiz]`: imprime los errores con `✗`, los avisos con `!`, los conteos frente a las metas (15/10/3) y la lista de medios NC. Sale con código 0 si no hay errores y 1 si los hay.
- Encabezado PEP 723 en los dos scripts: `requires-python = ">=3.12"` y `dependencies = ["pyyaml>=6"]`.

- [ ] **Paso 1: escribir las pruebas que fallan.** Todas parten de `corpus_minimo` y cambian una sola cosa:
  - `test_corpus_minimo_pasa`: no hay `errores`; `conteos["hechos"] == 1`.
  - `test_falta_campo_en_hecho`: se borra `confianza` → error que contiene la ruta y `confianza`.
  - `test_valor_invalido`: `estado: maduro` → error.
  - `test_frontmatter_roto_es_error_legible`: YAML inválido → error con la ruta; no lanza excepción.
  - `test_brote_sin_verificador`: `estado: brote`, `verificado_por: ""` → error.
  - `test_autoverificacion`: `verificado_por` igual a `autor` → error.
  - `test_confianza_alta_sin_respaldo`: única fuente de tipo `divulgacion` y `confianza: alta` → error.
  - `test_fuente_inexistente`: `fuentes: [heis2009]` → error que contiene `heis2009` y el slug del hecho.
  - `test_licencia_no_admitida`: `licencia: "Todos los derechos reservados"` → error.
  - `test_nc_sin_marca`: `CC BY-NC 4.0` con `no_comercial: no` → error.
  - `test_nd_avisa`: `CC BY-ND 4.0` → un aviso que contiene "sin modificar", y ningún error.
  - `test_foto_no_registrada`: hay un archivo en `medios/fotos/` sin renglón → error.
  - `test_foto_registrada_no_existe` → error.
  - `test_archivo_con_tilde_nfd_coincide`: archivo con nombre en NFD y renglón en NFC → sin errores.
  - `test_csv_con_bom_se_lee`: el registro está escrito con BOM → sin errores.
  - `test_video_sin_url`: `tipo: video` y `fuente_url` vacío → error.
  - `test_ids_duplicados`: id repetido en el registro o en las fuentes → error.
  - `test_mito_apunta_a_hecho_inexistente` → error.
  - `test_revision_pendiente_se_cuenta`: `revision_humana: pendiente` → `conteos["revision_pendiente"] == 1`, como aviso y no como error.
- [ ] **Paso 2:** correr `uv run --with pytest --with pyyaml pytest tests -q`. Esperado: FALLA (los módulos no existen).
- [ ] **Paso 3:** implementar `scripts/corpus.py` y `scripts/verificar.py` con las interfaces de arriba. Las licencias se validan con la expresión regular `^(dominio-publico|CC0 1\.0|CC BY(-NC)?(-SA|-ND)? [1-4]\.0)$`. Para los nombres de archivo, comparar con `unicodedata.normalize("NFC", …)`. Leer el CSV con `encoding="utf-8-sig"`.
- [ ] **Paso 4:** correr las pruebas. Esperado: todas PASAN.
- [ ] **Paso 5:** `uv run scripts/verificar.py .` sobre el repo real. Esperado: código 0, y conteos en 0 frente a las metas 15/10/3.
- [ ] **Paso 6:** commit `feat: verificar.py valida hechos, fuentes, medios y mitos`.

### Tarea 4: Publicar el repo e invitar a un colaborador (pasos humanos marcados)

- [ ] **Paso 1 [Sergio]:** pasar el usuario de GitHub de un colaborador (la invitación ya está redactada en la conversación del 6 dic).
- [ ] **Paso 2 (con aprobación de Sergio en el momento):** `gh repo create serandmoncas/gallipato --private --source . --remote origin`, luego `git remote set-url origin git@github-serandmoncas:serandmoncas/gallipato.git` y `git push -u origin main`.
- [ ] **Paso 3 (con aprobación):** `gh api -X PUT repos/serandmoncas/gallipato/collaborators/<usuario> -f permission=push`.
- [ ] **Paso 4 (con aprobación):** proteger `main` para que exija PR: `gh api -X PUT repos/serandmoncas/gallipato/branches/main/protection` con `required_pull_request_reviews.required_approving_review_count=1`. Si el plan gratuito no lo permite en repos privados, anotarlo en `docs/aprendizajes.md` y confiar en la regla de `AGENTS.md`.
- [ ] **Paso 5 [Sergio]:** GP-002, crear la carpeta de Drive "Gallipato — videos" y compartirla con un colaborador. Pegar el enlace en `docs/licencias.md` mediante un PR.
- [ ] **Paso 6:** entrada en la bitácora y marcar GP-001 como hecho, en la rama `sergio/GP-001` con su PR.

### Tarea 5: `pagina.py`

**Archivos:**
- Crear: `scripts/pagina.py` y `tests/test_pagina.py`

**Interfaces:**
- Consume: los cargadores de `scripts/corpus.py` y `verificar()`.
- Produce: `generar_html(raiz: Path) -> str` y la CLI `uv run scripts/pagina.py [raiz] [-o pagina/index.html]`. El HTML es un solo archivo autónomo (CSS en línea, sin JS externo) con cuatro secciones:
  - **Hechos:** título, estado, confianza, verificador y la marca "revisión humana pendiente".
  - **Mitos:** afirmación, veredicto y enlaces a sus hechos.
  - **Medios:** miniatura de la foto (como data URI, ancho máximo 480 px), o un enlace si es video; con licencia, atribución y la marca NC/ND visibles.
  - **Pendientes:** las líneas de `docs/backlog.md` que no están marcadas como hechas.

- [ ] **Paso 1: escribir las pruebas que fallan.**
  - `test_contiene_cada_hecho`: el título de cada hecho de `corpus_minimo` aparece en el HTML.
  - `test_muestra_licencia_y_atribucion`: aparecen la licencia y la atribución de cada medio.
  - `test_escapa_html`: un título `Costillas <script>&"x"` aparece escapado; no aparece `<script>` literal.
  - `test_marca_nc`: un medio NC muestra el texto "No comercial".
- [ ] **Paso 2:** correr las pruebas. Esperado: FALLA.
- [ ] **Paso 3:** implementar con `html.escape` en todo el texto que venga del corpus.
- [ ] **Paso 4:** correr las pruebas. Esperado: PASA.
- [ ] **Paso 5:** commit en la rama `sergio/GP-008` y abrir el PR. La publicación del artifact espera a que haya contenido (Tarea 8).

### Tarea 6: Hechos del mecanismo de defensa (GP-003)

**Rama:** `sergio/GP-003`

- [ ] **Paso 1:** buscar las fuentes primarias del mecanismo antipredador de *Pleurodeles waltl*:
  - estudios anatómicos y funcionales de la rotación de las costillas y la perforación de la piel (por ejemplo, el trabajo de Heiss y colegas sobre la función del mecanismo);
  - química de la secreción de la piel;
  - cicatrización.

  Además, AmphibiaWeb y la UICN como fuentes institucionales. Cada cita se verifica abriendo la fuente; no se cita de memoria. Para las de pago, buscar una versión abierta; si no hay, el hecho queda en confianza media.
- [ ] **Paso 2:** agregar las fuentes a `fuentes/fuentes.yaml`.
- [ ] **Paso 3:** escribir ≥5 hechos con título-proposición, `autor: agente-sergio`, `ia: redactora`, `estado: semilla` y la línea "Para el público". Temas mínimos:
  - las costillas rotan hacia adelante;
  - atraviesan la piel por los costados;
  - se untan de la secreción tóxica;
  - qué tan tóxica es la secreción y para quién;
  - la herida del gallipato se cierra.
- [ ] **Paso 4:** verificación. Un subagente de contexto nuevo (rol "verificador de fuentes") recibe cada nota y sus fuentes, no la conclusión del autor. Contrasta cada afirmación contra la fuente y llena:
  - `verificado_por: agente-sergio-verificador`;
  - `verificado_fecha`;
  - `revision_humana: pendiente` si hay duda.

  Si todo cuadra, sube el `estado` a `brote`.
- [ ] **Paso 5:** `uv run scripts/verificar.py .`. Esperado: código 0 y `hechos ≥ 5`.
- [ ] **Paso 6:** entrada en la bitácora, commit y PR.

### Tarea 7: Medios libres del mecanismo (GP-004) y mitos (GP-005)

**Ramas:** `sergio/GP-004` y `sergio/GP-005` (son independientes; pueden ir en paralelo).

- [ ] **Paso 1 (GP-004):** buscar en las fuentes de `docs/licencias.md`, empezando por un video del mecanismo y siguiendo con fotos del animal y de las verrugas laterales. Meta: ≥3 medios en esta tarea.
  - Las fotos se descargan a `medios/fotos/` y se registran.
  - Los videos solo se registran (URL) y se dejan anotados para subirlos a Drive.
  - La licencia se confirma en la página de origen del archivo, no en un buscador.
- [ ] **Paso 2 (GP-004):** si no aparece ningún video libre del mecanismo, se registra como hallazgo en `docs/aprendizajes.md` y en `00-estado.md`: "el mecanismo se mostrará con animación propia".
- [ ] **Paso 3 (GP-005):** ≥3 mitos en `mitos/`. El primero es "las costillas del gallipato están envenenadas" (veredicto: matizado). Cada uno enlaza los hechos de la Tarea 6 y anota dónde se vio (el reel, si Sergio pasa el enlace; si no, `visto_en: "reel de Instagram (enlace pendiente)"`).
- [ ] **Paso 4:** correr `verificar.py` (esperado: código 0), escribir en la bitácora, hacer commit y abrir un PR por rama.

### Tarea 8: Página de revisión publicada y traspaso a un colaborador

- [ ] **Paso 1:** cuando los PR de las tareas 5 a 7 estén fusionados por un humano, correr `uv run scripts/pagina.py . -o pagina/index.html`.
- [ ] **Paso 2 (con aprobación de Sergio):** publicar `pagina/index.html` como artifact privado y darle el enlace. Él lo comparte con un colaborador.
- [ ] **Paso 3:** actualizar `00-estado.md` (lo que aún no se sabe) y `docs/backlog.md`:
  - GP-006 (resto del contenido semilla) y GP-007 (verificación cruzada) quedan listos para `agente-colaborador`, con una nota en la bitácora dirigida a él.
  - Agregar el comando para regenerar la página.

---

**Fuera de este plan, ya en el backlog:** GP-006 (resto del contenido semilla, para el lado de un colaborador) y GP-007 (verificación cruzada). Los productos (blog, guion, animación) tendrán su propia spec corta.
