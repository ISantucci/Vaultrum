# Render y entrega de video

## Qué hace Vaultrum acá

Renderiza en Blender un video largo, lo arma y lo mide, y deja el `.blend` limpio para entregarlo: sin cuadros viejos, sin re-renderizar todo por cada cambio, y con lo que sobra encontrado por uso y no por purga.

**Caso:** un video de más de un minuto renderizado desde Blender por cuadros sueltos, con correcciones después del primer render, y un `.blend` animado que se entrega a un tercero. Salió de un corto y su video de gameplay operados por agentes (2026-11).

## Con qué opera la IA

Blender por su consola de Python, o como módulo de Python sin interfaz (`Blender por MCP`), y `ffmpeg` / `ffprobe` para el video.

### Render y armado

1. **El render corre sobre el archivo del disco, a carpeta propia, y no guarda.** Abre el `.blend` guardado; afirma rango, 25 fps, cámara y 1920×1080 al 100 %; PNG por cuadro con `use_overwrite` y `use_placeholder` apagados; renderiza por tramos; no guarda el archivo; escribe un estado (`renderizando`, `terminado`, `error`). El armado y la copia de entrega se niegan a correr si no dice `terminado`, y todo proceso largo se repite hasta que no quedan pendientes.
   Por qué: un render parcial dejó cuadros de una versión anterior en el video; con el estado escrito, el armado no puede usar un render a medias.
   **Convive con** `18_Cine_y_montaje_del_corto_animado` §R48 ("*Overwrite* apagado con *Placeholders* encendido permite repartir un render entre varias máquinas"). Caso de esta: un render a carpeta propia, por tramos y con estado escrito, donde los placeholders van apagados. Caso de aquella: un render repartido entre varias máquinas, con *Placeholders* encendido. Porqué: aquí un cuadro vacío no se confunde con uno renderizado, y el estado en disco dice qué terminó.
2. **Se re-renderiza solo lo que cambió, según un comparador.** Firma por cuadro: cámara activa, rigs, interfaz, luces y valores animados, con tolerancia. Sale una lista de rangos con 1 cuadro de margen.
   Por qué: una pasada de la carrera cambió uno de cada cinco cuadros, y solo esos se renderizaron.
3. **Un cambio "sin píxeles" se prueba con cuadros de control.** 14-17 cuadros fuera de lo tocado tienen que dar diferencia 0.
   Por qué: así se afirmó que una limpieza no cambió la imagen sin renderizar todo.
4. **El `.blend` del render se congela por copia exacta, y la versión siguiente parte de esa copia.** No de un guardado posterior al render.
   Por qué: un guardado después del render dejó ajustes en memoria que el render no tenía, y se descartó.
5. **Antes de prometer "el render da igual", se mide si se repite.** La igualdad se prueba con curvas y matrices; el render, solo donde es repetible.
   Por qué: con la luz de un rayo dentro de mallas que se turnan, dos renders del mismo archivo dieron distinto.
6. **El video se arma por tramos que se verifican.** Tramos de 400 cuadros con `libx264 -preset fast -crf 17 -pix_fmt yuv420p` a 25 fps, armados mientras el render sigue. Un tramo hecho se reutiliza solo si `ffprobe -count_packets` da exactamente sus cuadros.
   Por qué: el armado avanza en paralelo al render y aguanta que una llamada se corte.
   **Avanza** `18_Cine_y_montaje_del_corto_animado` §R49 ("25 fps, MPEG-4 y H.264 no los confirmé en el manual"): el comando que los produce y la medición de cada tramo.
7. **El armado final no recodifica el video y codifica el audio una sola vez.** Concatenación con `-c:v copy`; audio del WAV a AAC 192 kbps con limitador; `+faststart`. Se comprueba códec, tamaño, cuadros por segundo, cantidad de cuadros y duración.
   Por qué: recodificar el video pierde calidad y tiempo; el audio se codifica una vez y con tope, por la regla 8.
8. **El pico de audio se mide en el MP4, no en el WAV.**
   Por qué: la mezcla estaba en −1,6 dBTP y el AAC la llevó a +1,1 en una muestra; con un limitador al codificar quedó en −16,6 LUFS y −3,3 dBTP.
   **Avanza** `16_Audio_como_gameplay` §Baseline numérico ("picos ≤ -1 dBTP"): el pico se mide en el archivo entregado, después de codificar.
9. **Se presupuesta con el tiempo por cuadro medido.** Un render completo midió 1,22 s por cuadro. El desenfoque de movimiento sumaba 5-10 % y borroneaba los textos de la interfaz: se descartó.
   Por qué: con ese número se planificó cuándo arrancar el render completo y qué re-renderizar.

### Limpieza y copia del `.blend`

10. **"Nada por código" se traduce a un censo en cero.** 0 controladores, 0 modificadores de curva, 0 textos, 0 manejadores propios, 0 huérfanos, 0 `.001`, 0 nombres sin prefijo. Una curva con clave en cada cuadro es horneado.
    Por qué: el owner lo pidió desde el primer día y temía que lo sobrante le bajara puntos; el censo lo vuelve verificable.
    **Avanza** `Curvas e interpolacion` §Errores comunes ("Hornear la animacion y despues querer ajustarla."): el censo lo detecta antes de entregar.
11. **El censo de entrega pregunta a Blender quién usa cada dato.** Se quita lo que nada usa y cada borrado se compara en todos los cuadros contra la versión anterior (diferencia 0).
    Por qué: la purga de huérfanos daba cero y sobraban 67 objetos, 39 Actions, 3 armaduras, 4 luces y 3 cámaras.
    **Convive con** `RA-007` §Regla 3 ("purgar mallas con users == 0 ANTES de renombrar."). Caso de esta: la copia de entrega de un `.blend` animado, donde lo que sobra tiene usuario falso o está oculto. Caso de aquella: el export de un asset a `.glb`, donde una malla huérfana roba el nombre. Porqué: en un archivo animado la purga no ve lo que nadie usa pero tiene usuario; en un export, la purga alcanza.
12. **Las claves redundantes se quitan de a una, contra una copia intacta.** Tolerancias que sirvieron: posición 0,05 mm (mundo) y 0,001 mm (interfaz), giro 0,002°, escala 0,0001. Se restaura sin recalcular la curva.
    Por qué: sobraba una de cada cuatro claves; comparado en todos los cuadros, la diferencia máxima fue 0,123 px.
13. **La copia de entrega es una copia, con estado de apertura.** Render terminado; cuadro 1; consolas limpias con su historial; vistas en cámara; modo objeto, nada seleccionado; guardado como copia. El cambio de espacio de trabajo recién se aplica cuando Blender retoma su ciclo: el guardado va en un temporizador de una vez.
    Por qué: el owner abrió la copia en modo pose con una armadura elegida, movió una vista y dejó de ver la interfaz, que solo se ve desde la cámara.

## Lo que se verifica por script, sin mirar

```txt
estado del render   el JSON dice terminado antes de armar
tramos              ffprobe -count_packets = cuadros de cada tramo
MP4                 codec, 1920x1080, 25 fps, cantidad de cuadros, duracion, LUFS y
                    pico real medidos en el archivo
censo               controladores, modificadores, textos, huerfanos, .001 y sin prefijo
                    en 0; datos sin usuario en 0
igualdad            matrices de objetos, huesos, luces y camara en todos los cuadros,
                    antes y despues de cada limpieza
```

## Cómo pedírselo

```txt
"Renderizá los rangos que cambian contra <version anterior>, armá el MP4 y medí su
 pico. Después censá el .blend por uso, quitá claves redundantes contra una copia y
 dejá la copia de entrega en el cuadro 1, vista de cámara."
```

## Lo que no hace

No decide qué entra en la guía del paquete ni la defensa: eso es de Producción (`vaultrum-produccion`). No hace la banda de sonido: eso es `RA-016`. No juzga si el video se lee: eso lo mira una persona (`Modelo_de_prueba_Animacion`).
