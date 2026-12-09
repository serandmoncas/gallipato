# Primeras versiones (v1): qué salió y qué mejorar

Hechas el 6 dic de 2026 por agente-sergio para ver las piezas terminadas, no solo sus guiones.
Todo es borrador: nada de esto se publica sin revisión de Sergio y un colaborador.

| Pieza | Archivo | Cómo se rehace |
|---|---|---|
| Post del blog | publicado en sergiomonsalve.com (ver `01-post-blog/`) | a mano |
| Short 45 s | `02-guion-short/v1/short-v1.mp4` | `AZURE_ENV=<.env> uv run productos/02-guion-short/v1/generar.py` |
| Carrusel 6 láminas | `03-carrusel/v1/lamina-1..6.png` | `uv run productos/03-carrusel/v1/generar.py` |
| Animación 26 s | `04-storyboard-animacion/v1/animacion-v1.mp4` (+ `animacion.html` para verla en bucle) | `uv run productos/04-storyboard-animacion/v1/render.py` |

**Uso de IA:** Claude escribió los generadores, el texto en pantalla sale del corpus y de los guiones;
la voz del short es sintética (Azure, `es-CO-GonzaloNeural`) y está rotulada como borrador.
Lo dudoso lleva la etiqueta naranja **por verificar**, igual que en el blog.

## Qué mejorar (lo que se vio al hacerlas)

### Animación (v1.1, 26 s)
Hecho en v1.1: esquema más grande; vista de corte donde la punta empuja la piel, la rompe y sale por la verruga;
secreción que sale de glándulas de la piel; cierre de la herida; las costillas solo asoman fuera de la silueta.
Ya no se rotulan grados: Salvador 2015 lee 65° como ángulo final y Heiss 2010 como giro (ver PR de verificación).

Pendiente:
- Confirmar con Heiss 2010 si 65° es giro o ángulo final antes de volver a ponerlo en pantalla.
- La vista desde arriba aún es plana; una vista 3/4 o de costado ayudaría a entender que las costillas salen por los lados.
- Falta movimiento del animal (arquear el cuerpo, que está por verificar) y sonido.
- Ángulos, número de costillas y proporciones son ilustrativos (rotulado "no es a escala").

### Short
- La voz sintética sirve para medir tiempos (45,7 s), no para publicar: la versión final la graban Sergio y un colaborador.
- La escena 3 (foto s001) tiene una franja negra arriba porque la foto original tiene fondo negro: recortar o usar otra.
- El gancho ("se clava sus propias costillas desde adentro") es mejor que el del guion; pasarlo al guion.
- Falta música y subtítulos palabra a palabra (en redes se ve sin sonido).

### Carrusel
- La lámina 5 (hueso y gota en emoji) es la más débil: reemplazar por un dibujo del mecanismo sacado de la animación.
- La lámina 3 usa la ilustración DBCLS, que no muestra costillas: mejor un cuadro de la animación.
- Las etiquetas "por verificar" en láminas 2 y 6 cortan la lectura; decidir si van en la lámina o en el texto del post.

### Común a todas
- Ninguna foto libre muestra las costillas fuera: la animación es la pieza clave, conviene invertir ahí primero.
- Falta un sello de marca común (nombre del proyecto, colores) acordado con un colaborador.
