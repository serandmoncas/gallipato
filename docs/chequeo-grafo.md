# Chequeo del grafo (especificación)

El script se implementa cuando exista el sitio (Quartz). Mientras tanto, esto es
lo que debe revisar. Es el sensor computacional de la variante contenido.

**Entrada:** la carpeta `notas/` (y `recorridos/`).
**Salida:** una lista de fallos y código 0 solo si no hay ninguno.

| Chequeo | Falla si… |
|---|---|
| Enlaces rotos | Un `[[enlace]]` no corresponde a ninguna nota existente |
| Huérfanas | Una nota no tiene ningún enlace de entrada (salvo las de portada) |
| Frontmatter | Falta `titulo`, `estado`, `confianza`, `ia` o `fuentes` |
| Valores | `estado` o `ia` tienen un valor fuera de la lista permitida |
| Pendientes | Una nota `perenne` contiene `[VERIFICAR]` o tiene `verificado: null` con fuentes |
| Islas | Hay componentes del grafo que no se alcanzan desde la portada |
| Recorridos | Un recorrido enlaza una nota inexistente o en estado `semilla` |
