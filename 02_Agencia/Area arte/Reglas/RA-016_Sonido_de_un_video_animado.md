# RA-016 — Sonido de un video animado: cada sonido cae en su cuadro y significa una sola cosa

**Insumo:** la banda de sonido del mismo trabajo que `RA-013`: hecha por sintesis, atada a cuadros y regenerada en doce versiones mientras cambiaba el montaje, y la devolucion de una persona que vio el video.
**Estado:** Vigente, en el Area de Arte **por ahora**: decision del owner, 2026-12-01, "por ahora". Se revisa cuando un trabajo pida sonido de juego (interactivo, en motor) y no solo la banda de un video, o cuando el sonido llegue a una segunda regla `RA`. La revision la abre Produccion con un `ARQ`.

## Lo que paso

```txt
el aviso de poca vida se hizo con la receta del golpe   una persona que vio el video sintio que le
                                                        pegaban sin que le pegaran
el montaje cambio de duracion muchas veces              la banda se regenero desde una tabla, no se
                                                        edito a mano
ninguna version de la banda fue escuchada               todo se verifico midiendo; el unico error que
                                                        llego al publico fue de significado
```

## Regla 1 — Un sonido por significado

Un aviso de estado (poca vida, listo, peligro) no reutiliza la receta de un evento. Antes de cerrar se compara el espectro de cada aviso contra cada evento (tercios de octava, 50 Hz a 10 kHz, ventanas de 300 ms); si se parecen, se cambia de familia, no de volumen.

Por que: el latido de poca vida se parecia 0,96 al golpe; el aviso nuevo, dos notas que bajan sin energia bajo 200 Hz, da 0,22 o menos.

**Avanza** `06 - Cada efecto afirma algo` §Especificación en Unity ("los tres eventos se distinguen por sonido con los ojos cerrados"): una medida de parecido entre avisos y eventos, que se corre antes de cerrar.

## Regla 2 — La banda sale de una tabla de eventos atada a cuadros

Cada sonido es una fila (id, cuadro, familia, stem, ganancia, paneo); segundo = (cuadro − 1) / fps. Los tiempos no se editan en el audio: se regenera la banda.

Por que: con 152 a 652 filas, cada cambio de montaje fue un corrimiento de la tabla y no un retrabajo; dos corridas dieron el mismo archivo.

## Regla 3 — Cada insercion de cuadros se guarda en un mapa acumulado

Toda operacion "desde T, correr N" se registra y se aplica a los sonidos que la tabla no nombra. Se comprueba que el mapa reproduce la numeracion nueva con 0 diferencias.

Por que: sin mapa se perdieron pasos y cargas, con huecos de 24-32 cuadros sin pasos.

## Regla 4 — Los pasos salen de los contactos que exporta la animacion

La animacion entrega una tabla con cuadro y pie de cada pisada; cada paso va en su cuadro de contacto. Si la locomocion cambia, se vuelve a correr todo con la lista nueva.

Por que: una cadencia supuesta (un paso cada 6 cuadros) dejo pasos fuera de los pies cuando se rehizo la carrera.

## Regla 5 — Para cambiar un sonido horneado, se reproduce y se resta

Se regenera la capa vieja con las mismas semillas, ganancias y cadena de mezcla, se resta y se valida el residuo.

Por que: asi se sacaron el latido, un pitido y 140 pasos viejos sin tocar el resto; el residuo quedo en −67,8 dB contra un stem de −22,9.

## Regla 6 — Un solo limitador, con la misma ganancia, sobre todos los stems

La suma de los stems tiene que dar la mezcla.

Por que: agachar solo lo nuevo hizo desaparecer sonidos bajo la descarga; con la ganancia comun quedaron entre −10 y 0 dB.

## Regla 7 — En camara lenta, el mundo se estira y la interfaz no

Efectos estirados y graves; ambiente y musica con un pasa bajos que cierra en 5-6 cuadros; la interfaz suena en tiempo normal. La vuelta lleva un aire que termina en el ultimo cuadro de la ventana.

Por que: el mundo a 25 % baja el sonido dos octavas; la interfaz que el jugador simulado mira no se frena. Es diseno medido: nadie lo escucho.

## Regla 8 — La interfaz no suena como metralleta

Maximo 4 ataques cada 12 cuadros; una cascada mas densa se liga en un arpegio. Tono distinto por elemento; el toque cae en el asentamiento, no en el pico de la pasada.

Por que: un tutorial con 6 a 10 cajas cada 2-3 cuadros se resolvio con 12 uniones. Diseno medido, no escuchado.

**Avanza** `07 - Todo efecto tiene frecuencia y techo` §Especificación en Unity ("un contador de voces por evento"): el techo de ataques de interfaz por ventana de tiempo, y como ligarlos cuando se pasa.

## Regla 9 — La sincronia se mide con un detector de ataques por bandas

RMS de 5 ms en tres bandas (40 Hz, 250 Hz, 3 kHz); un evento esta alineado si sube 6 dB o mas dentro de ±1 cuadro. Lo que falla se declara con su causa.

Por que: con una sola banda quedaban 8 eventos sin alinear; con la de 3 kHz, 2. En la ultima version, 42 de 42.

## Regla 10 — Niveles de la banda que se entrega en un video

−16 LUFS integrados; pico real del WAV de −1,5 dBTP o menos; 0 muestras recortadas; los momentos de carga, lo mas fuerte. El pico del archivo entregado se mide aparte, en el MP4 (`Render y entrega de video`).

Por que: salio −15,9 a −16,1 LUFS en todas las versiones; ni el docente ni el publico cuestionaron niveles.

**Convive con** `16_Audio_como_gameplay` §Baseline numérico ("-18 a -16 LUFS; picos ≤ -1 dBTP"). Caso de esta: la banda de un video que se entrega en MP4. Caso de aquella: el audio de un juego. Porqué: la codificacion del video sube el pico, y el video no tiene sliders de volumen.

## Regla 11 — Antes de un impacto grande, un silencio corto

Llamado, temblor, 5 cuadros de silencio (0,2 s), impacto. La musica baja ~9 dB fijos durante la carga.

Por que: con 3 cuadros se juzgo corto, sin oirlo; con 5, el silencio midio −32,3 a −45,8 dB contra −13,3 a −15,0 del temblor.

**Convive con** `16_Audio_como_gameplay` §El modelo ("**corte total** de 1–2 s pegado al impacto"). Caso de esta: un espectador que mira. Caso de aquella: un jugador que tiene que reaccionar. Porqué: el jugador necesita tiempo para decidir; el espectador solo necesita el contraste.

## Verificacion

Se mide sin oir: parecido entre avisos y eventos, LUFS y pico real, muestras recortadas, detector de ataques contra la tabla, residuo de cada resta. Lo que no mide ninguna de estas —si un sonido dice lo que tiene que decir— lo juzga una persona que escucha la banda entera con el video, antes de entregar (`Modelo_de_prueba_Animacion`).

## Fuentes

- `16_Audio_como_gameplay` (Biblioteca) — niveles y silencio del audio de juego.
- `06 - Cada efecto afirma algo` y `07 - Todo efecto tiene frecuencia y techo` (Core, principios de game feel).
- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): una banda por sintesis, atada a una tabla de eventos y regenerada con cada cambio de montaje; una persona que vio el video confundio el aviso de poca vida con un golpe.
