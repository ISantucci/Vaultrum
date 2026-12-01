# Modelo de prueba — Animación

El conocimiento acumulado sobre cómo falla una animación que se entrega como video o clip: movimiento, cámara, efectos, interfaz y sonido. No es un plan de prueba: es la materia prima con la que se escribe cualquier plan futuro sobre ella.

**Caso:** un video animado por claves en Blender, con personaje, cámara, efectos, interfaz y banda de sonido, armado por agentes y juzgado por alguien que no lo hizo. Lo carga `02_Analista_De_Riesgo` antes del pase, lo usa `03_Ejecutor_De_Pruebas` en el pase y lo actualiza `05_Validador_De_Gate` en la Captura.

**Lo primero que hay que saber de este modelo:** ningún control del caso vio el video en movimiento ni lo escuchó. Los auditores juzgaron cuadros fijos y números, y la banda no la escuchó nadie del sistema. Lo que una persona de afuera vio en una sola mirada no lo detectó ningún control. Ningún umbral de abajo está validado a la velocidad del video.

## Propósito del sistema

Contar una acción en un tiempo fijo. Lo que pasa en pantalla y lo que suena se tienen que entender a la velocidad del video, sin pausa y sin volver atrás.

## Valor crítico para el jugador

Quien mira no puede pausar ni preguntar. Un gesto que no se lee o un sonido que dice otra cosa se pierde en la primera mirada, que es la que juzga.

## Componentes

```txt
movimiento   poses, apoyos, empalmes entre acciones, lo que sigue a otra cosa
cámara       encuadre, cortes, lente, movimiento
efectos      formas, la luz que los acompaña, impactos
interfaz     carteles, paneles y texto sobre la escena
sonido       avisos, golpes, pasos, niveles de la banda
tiempo       velocidad del video, mapa de cuadros insertados, sincronía imagen-sonido
```

## Estados y transiciones

```txt
bloque abierto -> bloque congelado -> render -> armado con la banda -> entregado
lo aprobado por el owner    queda "no tocar" en todas las versiones que siguen
un cambio de tiempo         mueve todo lo que viene después: imagen, sonido, eventos y cámara
```

## Integraciones

Llega de Arte: `08_Animador` (movimiento, cámara, efectos, luz, interfaz), `09_Sonidista` (la banda), `07_Integrador_Entrega` (render, armado y medición del video) y `05_Guardian_Visual`, que mide cada bloque antes del siguiente. Calidad recibe el video armado con su banda y no construyó nada de eso.

## Modos de falla

- El cuerpo corre y el mundo no avanza a la par: corre en el lugar.
- Un aviso suena como otro evento.
- Un empalme entre dos acciones gira más que el interior de las dos.
- Un pico de un cuadro que, con el personaje grande en pantalla, se ve.
- Un cambio de tiempo desfasa imagen, sonido o eventos en algún tramo.
- Un arreglo general toca algo que el owner ya había aprobado.
- Un corte, un negro o un cuadro congelado que nadie pidió.

## Defectos históricos

- **La carrera "corría en el lugar".** La notaron quienes vieron el video, después de 29 controles que no la marcaron.
- **El aviso de poca vida parecía un golpe.** Se notó al ver el video con sonido; ninguna de las versiones de la banda había sido escuchada.
- **Una métrica de quietud aprobó un cuerpo quieto con la antena viva.** Tomaba el máximo de varios puntos.
- **Un pico de un cuadro, arreglado, quedó repartido en dos.**
- **Un arreglo general de cadera agregó goma a una carga que el owner había llamado "perfecta".**

Por qué: los controles miraban cuadros fijos y números. Nadie vio movimiento ni oyó sonido antes de que lo hiciera alguien de afuera.

## Límites

**Empalmes.** Por cada borde de tira, el giro máximo por cuadro de cada grupo de huesos en ±8 cuadros, contra el interior de las acciones que une y contra la versión anterior. Un borde que supera a los dos es candidato. En la carrera del caso, el interior daba 66,9° por cuadro en las piernas y 25,7° en los brazos.

**Pico de un cuadro.** 20° por cuadro o más, y el doble de los vecinos. Pesa según el tamaño en pantalla: un auditor juzgó que con el personaje a 330-480 px pesa y al 15-25 % del alto casi no. Es juicio, no medida. Arreglar un pico puede solo repartirlo en dos: se mide de nuevo después del arreglo.

**Chico en pantalla** no tiene número medido. El tamaño del gesto antes de pulir vive en `RA-014` regla 2.

## Combinaciones de alto valor

```txt
imagen × sonido        un aviso parecido a otro evento solo aparece con los dos juntos, a velocidad real
cuerpo × mundo         correr en el lugar: cada pose está bien y el avance no acompaña
tiempo × todo          un cambio de tiempo cruza imagen, sonido, eventos, cámara y lente
arreglo × lo aprobado  un arreglo general entra en lo que el owner ya dio por bueno
```

## Charters estándar

> Explorar **el video entero, a su velocidad y con sonido**, mirado por una persona que no lo hizo, de principio a fin y sin pausar, para descubrir **lo que no se lee o no suena como lo que es**.

Antes, una prueba de sincronía —cuadros numerados con la mezcla— confirma el cuadro de cada gran evento. El agente no oye: hace falta una persona. Si nadie lo vio así, el pase lo declara **no verificado**.

**Avanza** `03_Definicion_de_terminado` §Qué es y qué no es ("solo el entregable corriendo dice que funciona"): en un video, el entregable corriendo es el video entero, a su velocidad y con sonido, mirado por alguien que no lo hizo.

## Candidatos a regresión

**Todo cambio de tiempo se prueba con un comparador con mapa de cuadros.** La versión vieja en f contra la nueva en m(f), en todos los cuadros: objetos, huesos, luces, cámara y lente. Tolerancia 1e-4, el mismo paso de evaluación en los dos archivos y sin objetos ocultos. No ve ritmo, y en las pausas dio falsos positivos.

**Lo aprobado se protege con diferencia cero.** Lo que el owner dio por bueno se declara "no tocar", no se toca sin avisarle y se cierra con 0 px de diferencia.

**Avanza** `Area_control_de_calidad` §Regla operativa ("Después reverificar y proteger lo que se arregló."): protege también lo que el owner aprobó, y lo mide en píxeles.

## Candidatos a automatización

Lo que en el caso ya se midió con script y se repite igual en cada versión: la diferencia media entre cuadros, los empalmes, los picos, el comparador y la diferencia cero de lo aprobado. La mirada con sonido no se automatiza.

## Instrumentación útil

**Las hojas se arman para lo que hay que ver.** Panorámicas cada 10-24 cuadros, tiras de 2-8 cuadros seguidos en cada evento, recorte al 100 % para texto, fantasmas del cuadro anterior y del siguiente, y la versión anterior al lado. Una hoja no ve patinaje bajo ~3 px, temblor, cadencia, parpadeo ni sincronía.

**Avanza** `RA-011` §Verificacion ("sobre la plancha numerada, y se escribe como juicio"): de la plancha de un ciclo a las hojas de un video entero, con lo que cada hoja no puede ver.

**La diferencia media entre cuadros encuentra cortes, negros y congelados.** Sobre miniaturas de 240×135: normal 4-8, cámara lenta 1-1,7, congelado bajo 0,05. Un corte da más de 12 y más de 3 veces la de los vecinos. Un destello de luz, como un rayo, no es un corte.

## Anti-patrones conocidos

**El instrumento ubica; el cuadro a tamaño real decide.** Cada medida declara su umbral y su escala.

```txt
dar por visto un video mirando cuadros fijos o números
una métrica que el arreglo anula por construcción, presentada como mejora
el máximo de varios puntos como medida de quietud: aprueba un cuerpo quieto con un apéndice vivo
```

**Avanza** `Alcance del instrumento` ("Lo que esta nota exige es que la frontera entre lo medido y lo juzgado este escrita."): en una animación, el número dice dónde mirar y el cuadro a tamaño real decide.

## Fuentes

- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): lo que dos personas notaron viendo el video una vez no lo había detectado ninguno de 29 controles sobre cuadros fijos y números.
