# Licencias y medios

> Política del corpus para fotos, videos e ilustraciones. Spec §7.3.

## Regla de oro

Solo entra material que **ya tenga licencia libre**. **No se piden permisos por escrito** ni se
escribe a autores (decisión de Sergio, 6 dic). Licencia dudosa = el medio no entra.

## Licencias admitidas

Se escriben exactamente así en la columna `licencia`:

| Licencia | Valor | Nota |
|---|---|---|
| Dominio público | `dominio-publico` | |
| CC0 | `CC0 1.0` | |
| CC BY | `CC BY 4.0` (o 1.0, 2.0, 2.5, 3.0) | Atribución obligatoria; aplica igual a las demás |
| CC BY-SA | `CC BY-SA 4.0` | Lo derivado se comparte igual |
| CC BY-NC | `CC BY-NC 4.0` | `no_comercial: si` |
| CC BY-NC-SA | `CC BY-NC-SA 4.0` | `no_comercial: si` |
| CC BY-ND | `CC BY-ND 4.0` | **Solo sin modificar** (nada de recortes ni animarlo) |
| CC BY-NC-ND | `CC BY-NC-ND 4.0` | `no_comercial: si` y solo sin modificar |

**No comerciales:** se admiten mientras ningún canal esté monetizado ni promocione un negocio.
`verificar.py` las lista aparte para revisarlas el día que eso cambie.

**Generado con IA:** `generado_por_ia: si`, y en el producto se dice. Nunca se presenta como foto
real.

## Dónde buscar

1. **Wikimedia Commons** — la licencia está en la página del archivo.
2. **iNaturalist** — la licencia va **por observación y por foto**; filtra por licencia en la
   búsqueda y confírmala en la foto.
3. **Flickr** — filtro "Creative Commons" en la búsqueda; confirma en la página de la foto.
4. **YouTube** — filtro "Creative Commons" en la búsqueda; la licencia aparece en la descripción
   del video ("Licencia de Creative Commons Atribución").
5. **Internet Archive** — revisa el campo de licencia de cada ítem.
6. **Artículos de acceso abierto** — figuras y videos suplementarios con CC BY (revisa la
   licencia del artículo, no la de la revista).

La licencia se confirma **en la página de origen del archivo**, nunca en el buscador.

## Registro (`medios/registro.csv`)

| Columna | Qué va |
|---|---|
| `id` | `s001`, `s002`… (lado de Sergio) o `j001`, `j002`… (lado de un colaborador). Nunca se cambia |
| `archivo` | Fotos: `<id>-<slug-corto>.<ext>` dentro de `medios/fotos/` (p. ej. `s001-gallipato-adulto.jpg`). Videos: nombre del archivo en la carpeta de Drive, o vacío si solo se enlaza |
| `tipo` | `foto` \| `video` \| `ilustracion` |
| `descripcion` | Qué se ve, en una frase |
| `autor` | Como lo firma en el origen |
| `fuente_url` | Página de origen (obligatoria en videos) |
| `licencia` | Valor exacto de la tabla de arriba |
| `atribucion` | Lista para copiar, formato **TASL**: "Título" por Autor, Fuente, Licencia (enlace) |
| `usos_permitidos` | p. ej. `blog, video, redes` y si se puede modificar |
| `no_comercial` | `si` \| `no` |
| `generado_por_ia` | `si` \| `no` |
| `agregado_por` | `agente-sergio`, `agente-colaborador`, `sergio`, `colaborador` |
| `revisado_por` | Distinto de `agregado_por`; se llena en el PR de verificación (regla 4 de `AGENTS.md`) |
| `fecha` | AAAA-MM-DD en que se confirmó la licencia |

Las fotos se guardan en `medios/fotos/` (en git), **máximo 5 MB** cada una (reduce el tamaño si
pasa). Los videos **no** van a git:

- De Wikimedia Commons, Internet Archive o artículos abiertos: se descargan desde el enlace de
  descarga del sitio y se suben a la carpeta compartida de Drive.
- De YouTube: **no se descargan con herramientas externas** (lo prohíben sus términos); se
  registra el enlace. Cómo usarlos en un producto se decide en la spec de ese producto.

**Carpeta de Drive de medios:** [Gallipato — medios](https://drive.google.com/drive/folders/1MIBYD57ut6jv3mNMsGFHyv1hXAYJJmRX)
(acceso restringido: la ven solo quienes estén invitados). Subcarpetas:

- `01-grabaciones`: lo que grabamos nosotros (voces, tomas a cámara).
- `02-videos-libres`: videos con licencia libre descargados de su sitio (nunca de YouTube).
- `03-animacion`: renders de la animación.
- `04-exportes`: piezas terminadas, listas para subir.
