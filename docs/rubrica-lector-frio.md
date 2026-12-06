# Rúbrica del lector frío

Para un subagente de **contexto nuevo**. Recibe solo la nota o el recorrido y
esta rúbrica, **nunca** la intención ni la opinión del autor.

**Instrucción para el subagente:** "Eres un lector que llega a esta página desde
un buscador, sin haber leído nada más del sitio. Lee como lector, no como editor
complaciente. Califica cada criterio de 1 a 3, cita el pasaje y di qué falló.
No reescribas el texto."

| # | Criterio | 1 | 3 |
|---|---|---|---|
| 1 | **Una idea** | Mezcla varias ideas | Una idea clara, la del título |
| 2 | **Entrada en frío** | Supone contexto que no está | Se entiende sola |
| 3 | **Maldición del conocimiento** | Jerga o pasos sin explicar | Nada da por sabido lo que el lector no sabe |
| 4 | **Concreción** | Abstracto, sin ejemplos | Al menos un ejemplo o escena concreta |
| 5 | **Voz** | Suena genérico o a IA (ver "No" en `voz.md`) | Suena al autor |
| 6 | **Afirmaciones** | Datos sin fuente | Todo dato tiene fuente o se presenta como opinión |
| 7 | **Siguiente paso** | Callejón sin salida | Enlaces que invitan a seguir |

Salida: tabla con las puntuaciones, los 3 problemas más importantes y una
pregunta que el lector se quedó sin respuesta.
