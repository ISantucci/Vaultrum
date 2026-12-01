# RA-013 — Animacion de personaje 3D: peso, lenguaje y gesto se miden desde la camara

**Insumo:** el trabajo de un corto y su video de gameplay, animados por claves en Blender y operados por agentes (2026-11): las devoluciones del docente y del owner, y las auditorias de otro modelo sobre cada bloque. Integrado por la cosecha de `ARQ-041` el 2026-12-01.
**Estado:** Vigente.

## Lo que paso

```txt
el docente: la carga no se sentia pesada               el cuerpo no bajaba; despues bajo y los muslos
                                                       tapaban la cadera
el docente: a veces humano, a veces robot              no habia un lenguaje elegido
pulido "cerrado" por instrumento                       a tamano real seguia congelado
lo que mas le gusto al docente en la segunda entrega   un gesto que encadena principios: frena,
                                                       derrapa, gira y carga
```

El corto saco 6. En el video de gameplay cada critica del docente paso a una condicion medible, otro modelo audito cada bloque, y la materia se promociono.

## Regla 1 — El lenguaje de movimiento se elige antes de animar, con sus dos bordes

Se escribe el lenguaje y lo que evita de cada lado: aca, "flexible con peso, sin goma". Lo que el owner aprobo fija la norma y lo demas se lleva a ella. Antes y despues de cada arreglo se cuentan los rebotes chicos de cadera por segundo: si suben, el arreglo agrego goma.

Por que: el docente critico un personaje que a veces era humano y a veces robot. Un arreglo general de cadera llevo esos rebotes de 0,38 a 0,76 por segundo en la carga que el owner habia llamado perfecta, y un auditor lo marco como goma.

**Avanza** `RA-010` §Regla 1 ("La identidad se fija antes de animar"): ademas de la forma, se fija el lenguaje de movimiento y se mide su borde.

## Regla 2 — El peso baja el cuerpo entero, y la cadera se sigue viendo

Bajan cadera, torso y pierna, no solo la mano. En el fondo, la cadera queda sobre la rodilla delantera en pantalla (+17 a +40 px a 1080); lo que la cadera no baja lo toma el torso. Los dos pies quedan plantados, a menos de 2 cm del piso. En una caminata, la cadera baja 3-4 cm y sube 2-3 por paso, con la rodilla de apoyo a ~20°.

Por que: primero el cuerpo no bajaba y el docente no sintio el peso. Despues bajo tanto que los muslos tapaban la cadera. Cerro bajarla ~20 % menos y pasar el peso al torso; la rodilla abierta hacia afuera metia la pelvis 32-36 mm en el muslo.

## Regla 3 — Una fuerza que viaja cede por partes, y antes se espera

La carga baja por muneca, codo y hombro, cada una con su rebote. Antes del impacto, 1,0-1,3 s de espera tensa con el brazo arriba y un temblor que crece al final.

Por que: el owner rechazo la carga que se juntaba en la mano; la que cede por partes la aprobo y la pidio igual en el video siguiente.

**Avanza** `05 - Continuacion y superposicion` §Idea central ("la cadera arranca, el torso la sigue, la cabeza llega ultima"): el mismo orden aplicado a una fuerza que entra por la mano, con la espera previa medida.

## Regla 4 — Ninguna pose quieta 9 cuadros o mas, y el apendice blando nunca esta quieto

Tramo quieto = 9 cuadros o mas (0,36 s a 25 fps) con cadera, pecho, cabeza y manos a menos de 8 mm y 2°, fuera de pausa y tutorial. Meta: al menos 4 px de movimiento en cada ventana de 16-24 cuadros. La vida va en capas aditivas; dentro de una camara lenta, esas capas corren en el tiempo del personaje. Un apendice blando (antena, cola): reposo ±3° con periodo de 40-60 cuadros; al frenar, pasada de 15-20° y 2-3 oscilaciones; al recibir un golpe, 25-30° y 3 oscilaciones en ~0,5 s.

Por que: una auditoria encontro nueve sostenes de 18 a 130 cuadros con el personaje igual. Un arreglo que pasaba el instrumento seguia congelado a tamano real. Con la definicion de 9 cuadros, los tramos quietos bajaron de 41 a 8, todos en el menu.

**Avanza** `08 - Accion secundaria` §Especificación para videojuegos ("aditivas sobre la locomocion, no clips nuevos"): agrega la medida de quietud y la regla de la camara lenta.

**Convive con** `05 - Continuacion y superposicion` §Errores comunes ("Continuacion que no se asienta: el pelo sigue oscilando en el idle."). Caso de esta: el apendice de un personaje de video que nadie controla y que no puede leerse congelado. Caso de aquella: la continuacion de un personaje de juego que tiene que asentarse en su idle. Porqué: en el video un apendice rigido en los sostenes se marco como defecto; en un juego, la oscilacion sin fin se lee como continuacion sin cierre.

## Regla 5 — Se superpone por parte en cada llegada

Retrasos que sirvieron: pecho y cuello +1, cabeza +2, antena +2/+3, brazo +1, antebrazo +2, mano +3 cuadros. Nunca cuatro partes llegan en el mismo cuadro, salvo en un golpe.

Por que: el control de calidad encontro diez llegadas con 4 a 9 partes en el mismo cuadro, leidas como rigidas.

**Avanza** `05 - Continuacion y superposicion` §Idea central ("la cadera arranca, el torso la sigue, la cabeza llega ultima"): los retrasos por parte, en cuadros.

## Regla 6 — Todo golpe tiene respuesta de los dos lados

El que dispara retrocede 2-3 cuadros. El que recibe: torso ~10-12°, hombro ~15°, 2 cuadros de sostén en el pico y la cabeza que llega tarde. El efecto nace en el cuadro del contacto.

Por que: cuatro descargas iguales y un golpe recibido sin tropiezo se marcaron como defecto; con el efecto 4-6 cuadros tarde, el golpe se leia como otro evento.

## Regla 7 — Rodillas y codos nunca al tope

Al menos 12° de flexion en las zancadas. Al tocar el piso en un aterrizaje, al menos 25°, con 2-3 cuadros de aplastado.

Por que: una pierna clavada durante ~25 cuadros y aterrizajes con piernas rectas; el primer arreglo dejo 37-41° y se veia quebrada; con el tope en ~12,6° quedo natural.

**Avanza** `Medicina/06_Salto_y_aterrizaje` §Modelo ("Aterrizar es frenar con las articulaciones."): el piso de flexion para un personaje estilizado y el aplastado en cuadros.

## Regla 8 — El gesto que tiene que leerse se mide en pixeles desde la camara real

Saludo: codo a 83-109°, antebrazo vertical, mano fuera de la silueta de la cabeza. Dos piernas que se funden en una forma: se abre la postura hacia el lado que ve la camara, antes de mover la camara.

Por que: el owner vio las piernas pegadas al recibir el rayo; abrir la postura llevo la separacion de 40 a 73 px, de 65 a 98 y de 62 a 99, sin mover la camara. "El brazo se va para atras" era un saludo con el brazo estirado.

**Avanza** `RA-010` §Regla 3 ("Los adjetivos se traducen a condiciones visibles"): la condicion visible se mide en pixeles desde la camara que la va a mostrar.

## Regla 9 — Una multitud no se mueve en bloque

Desfases de 0-14 cuadros y velocidades de 0,55 a 1,0 entre personajes de la misma familia.

Por que: un auditor, sobre cuadros fijos, leyo como "clones" una fila con el mismo ciclo; el owner pidio dos veces que los secundarios tuvieran el estilo del protagonista.

## Regla 10 — Un arco ya animado se corrige por pose o por asa, nunca con una clave de quiebre

Se mide el desvio de la cuerda por tramo. Si no alcanza, se corrige la pose o se inclina un asa de una clave que ya existe, con tope de 35 %. No se agrega una clave a mitad del tramo.

Por que: la correccion automatica agrego 168 claves de quiebre y se leian como tirones; se rehicieron todas las acciones desde las poses.

**Convive con** `07 - Arcos` §Idea central ("es el pasaje (breakdown) el que lo decide"). Caso de esta: corregir un arco de una animacion ya hecha, en las curvas de Blender. Caso de aquella: construir el movimiento con sus pasajes desde el principio. Porqué: un quiebre agregado despues tironea; un pasaje pensado desde el bloqueo es el arco.

## Verificacion

Lo mecanico se mide sobre las Actions y sobre los cuadros renderizados desde la camara real: tramos quietos, rebotes chicos de cadera por segundo, flexion de rodillas y codos, pixeles del gesto, cuadro del efecto contra el cuadro del contacto, y desvio de arco por tramo.

Lo que no es mecanico —si el lenguaje es uno, si el peso se siente— se juzga mirando el video a su velocidad, y lo juzga alguien que no lo animo. Ninguno de estos umbrales se valido todavia a 25 fps: la revision en movimiento la pide `Modelo_de_prueba_Animacion`.

## Fuentes

- `Principios de animacion` (Core): `05 - Continuacion y superposicion`, `07 - Arcos`, `08 - Accion secundaria`.
- `Medicina/06_Salto_y_aterrizaje` — la flexion al aterrizar.
- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): el docente pidio peso, un lenguaje y arcos; el owner corrigio cargas, piernas y saludo; otro modelo audito cada bloque.
