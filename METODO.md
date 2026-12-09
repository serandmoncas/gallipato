# Método de divulgación con corpus verificado

> **Borrador v0 — piloto.** Propuesta de Sergio Monsalve, redactada con Claude.
> El gallipato es el caso 1. Este documento cambia con cada caso.

## La idea en una línea

**Primero se arma la verdad y después se cuenta.** En vez de escribir una pieza y buscar datos
que la respalden, se construye un **corpus**: hechos verificados, medios con licencia y mitos con
veredicto. De ese corpus salen **varias piezas** (blog, video corto, carrusel, animación) sin
volver a investigar y sin miedo a publicar algo falso o con derechos ajenos.

## Por qué

En redes circula mucho contenido de divulgación que es sorprendente pero inexacto. Al gallipato
lo conocimos por un reel que hablaba de "costillas envenenadas". La historia real es más
interesante: las costillas no tienen veneno, se untan del veneno de la piel al atravesarla.
**El matiz es el contenido.** Un método que obliga a verificar encuentra esos matices.

## El ciclo

```mermaid
flowchart LR
    A[1. Chispa<br/>una curiosidad real] --> B[2. Ángulo<br/>qué se lleva el público]
    B --> C[3. Corpus<br/>hechos · fuentes · medios · mitos]
    C --> D[4. Verificación cruzada<br/>otro agente, por fuentes]
    D --> E[5. Piezas<br/>una fuente, varias salidas]
    E --> F[6. Publicar<br/>con atribuciones y uso de IA]
    F --> G[7. Aprender<br/>qué funcionó]
    G -. mejora .-> C
    G -. nuevo caso .-> A
```

| Paso | Qué se hace | Quién | Qué queda |
|---|---|---|---|
| **1. Chispa** | Anotar qué nos sorprendió y dónde lo vimos | Personas | El gancho y el primer mito a revisar |
| **2. Ángulo** | Decidir para quién es y qué se lleva | Personas | Una frase de promesa al público |
| **3. Corpus** | Investigar: un hecho por nota, cada uno con fuente; medios solo con licencia libre; mitos con veredicto | Agentes | `hechos/`, `fuentes/`, `medios/`, `mitos/` |
| **4. Verificación** | Otro agente, sin ver la conclusión del autor, contrasta cada hecho con sus fuentes. Lo dudoso va a las personas | Agentes + personas en dudas | Hechos en estado `brote` y una cola corta de dudas |
| **5. Piezas** | Cada pieza dice qué hechos usa. Se adapta al formato, no se reinventa | Personas con ayuda de agentes | `productos/` (o Google Docs) |
| **6. Publicar** | Con atribuciones de cada medio y una línea sobre el uso de IA | Personas | La pieza publicada |
| **7. Aprender** | Qué gustó, qué se entendió mal, qué faltó en el corpus | Personas | Mejoras al corpus y al método |

## Qué hace que una pieza sea "valiosa"

Una pieza pasa si cumple las seis:

1. **Verdadera.** Cada afirmación remite a un hecho verificado del corpus.
2. **Sorprendente.** Abre con algo que el público no esperaba (el gancho).
3. **Comprensible.** La entiende alguien sin formación (lo prueba un "lector frío").
4. **Honesta.** Dice cuándo algo es incierto y corrige el mito en vez de repetirlo.
5. **Legal.** Cada imagen o video tiene licencia libre y su atribución.
6. **Trazable.** Cualquiera puede ir de la pieza al hecho y del hecho a la fuente.

## Cómo colaboramos

- **Varios agentes y un repo.** El corpus vive en GitHub; los agentes trabajan en ramas, un
  agente distinto verifica lo que escribió otro y una persona aprueba los cambios. Las mismas
  reglas sirven para sumar colaboradores, cada uno con sus agentes. Reglas en
  [`AGENTS.md`](AGENTS.md).
- **Las personas deciden; los agentes investigan, redactan borradores y verifican.** La voz
  final de cada pieza es de quien la firma.
- **Una revisión automática** (`scripts/verificar.py`) comprueba que no haya hechos sin fuente,
  fuentes inexistentes ni medios sin licencia.

## Qué se puede reusar en otro tema

Todo menos el contenido: la estructura del repo, `AGENTS.md`, las reglas de licencias, los
scripts y las plantillas de piezas. Para un caso nuevo (otro animal, una planta, un hongo), se
copia el repo vacío y se empieza por la chispa.

## Casos

| # | Tema | Chispa | Estado |
|---|---|---|---|
| 1 | Gallipato (*Pleurodeles waltl*) | Un reel sobre sus "costillas envenenadas" | Corpus en construcción; piezas de ejemplo en [`productos/`](productos/) |
