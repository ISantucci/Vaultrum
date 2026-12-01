# RA-014 — Camara y montaje de un video animado: el evento se ve entero y cada corte tiene motivo

**Insumo:** el mismo trabajo que `RA-013`; aca, las devoluciones sobre camara y cortes y las auditorias de oclusion, tamano y cortes sobre cuadros renderizados.
**Estado:** Vigente.

## Lo que paso

```txt
el docente: la camara no dejaba entender el peso           camara alta y lejos, mirando hacia abajo
camara adentro de un edificio, puerta y poste en cuadro    tres veces NO-GO por camara y staging
"cambios fuertes, de una, pero que tengan sentido"         el owner pidio cortes secos con motivo
el remate final a 45-50 px de alto                         no se leyo en ninguna revision
```

## Regla 1 — Nada entre la lente y el evento

En cada golpe, carga, descarga o absorcion: personaje visible, causa visible, nada en primer plano. La camara se calcula contra la oclusion fuera del editor (personajes como cilindros, casas, postes) y se mide en cada evento.

Por que: hubo cuadros negros y verdes con la camara adentro de un edificio y del pasto, una puerta que lleno 14 cuadros y escondio el golpe, y un poste que partio la descarga. Con la camara calculada quedaron 0 eventos tapados y 1,8 % de cuadros tapados en el resto.

**Avanza** `11_Camara_y_encuadre` §El modelo ("pull-in predictivo o fade del oclusor — nunca snap"): en un video la oclusion se resuelve antes, calculando la trayectoria, y se mide evento por evento.

## Regla 2 — El gesto que importa tiene un tamano minimo en pantalla, y se calcula antes de pulirlo

Cargas y absorciones: al menos 25 % del alto del cuadro. Antes de pulir un gesto se calcula cuanto ocupa en la toma real: si es chico, se acerca el plano o no se pule.

Por que: un auditor, sobre cuadros fijos, marco que al 7-20 % del alto el tiron del cuerpo no se lee, y otro que un remate a 45-50 px de 1080 tampoco. La caminata de los personajes secundarios, pulida en tres pasadas con el sujeto chico, no se distinguia en el video.

## Regla 3 — El peso se filma con el cuerpo entero y el piso

Camara baja (bajo el pecho), tres cuartos de frente (26-52° del frente), 20-28 mm, sin perfil ni espalda. El plano entra ~0,2 s antes del impacto y no corta sobre el.

Por que: el docente no sintio el peso con la camara alta; el owner pidio la carga "no de costado", con un angulo que le de "más peso al personaje". Con la camara baja de tres cuartos, el cuerpo que baja se ve con su piso.

## Regla 4 — Cada corte lleva su motivo escrito en la tabla de eventos

Antes de animar, cada corte tiene una fila con su motivo. El salto de escala sin cambio de angulo se reemplaza por un movimiento continuo o un cambio de angulo, y se corta a mitad de la accion.

Por que: el owner pidio cortes "fuertes, de una, pero que tengan sentido" y saco una transicion suavizada que no los tenia; la auditoria final dejo tres cortes de trece sin motivo.

**Avanza** `18_Cine_y_montaje_del_corto_animado` §R2 y R12 ("Corte en movimiento: cortá a mitad de la acción"): el motivo de cada corte queda escrito antes de animar, en la tabla de eventos.

## Regla 5 — En un corte, el personaje cae donde ya esta el ojo

Se mide la x del personaje en pantalla a los dos lados del corte y se corrige hasta que coincida.

Por que: un corte en el pico de un festejo hacia saltar al personaje de 0,41 a 0,52 del ancho, con los pies afuera; se corrigio.

## Regla 6 — En un dash, la camara se queda, alcanza y se pasa

El cuadro del impulso sale de la aceleracion del `root`. La camara se retrasa 2 cuadros, se pasa ~10 cm a los 5, vuelve 3,5 cm y asienta a los 12. Golpe de lente de 26 a 21,5 mm en 3 cuadros. Lineas de velocidad que entran en 2 cuadros y salen en 7. Sin desenfoque de movimiento: borronea la interfaz.

Por que: el owner pidio que en el dash la camara fuera "más brusca, no tan suave"; se aplico a 17 eventos, entre ellos el gesto que mas le gusto al docente.

**Convive con** `11_Camara_y_encuadre` §Baseline numérico ("+5 a +12°, retorno 200–300 ms"). Caso de esta: camara de un video que mira un espectador, asentada en 12 cuadros (480 ms). Caso de aquella: camara de juego, que el jugador necesita de vuelta enseguida. Porqué: el espectador no tiene que retomar el control; el jugador si.

## Regla 7 — Un alejamiento parejo se calcula en pantalla

El alto del personaje en pantalla baja ~1 % por cuadro, en curva exponencial, y se mide sobre el render.

Por que: el owner pidio una camara que se aleja de a poco; una grua anterior casi se frenaba y llevaba carteles fuera del margen.

## Regla 8 — La camara lenta es un golpe corto, no una espera

Entrada a 0,25 en 3-4 cuadros, sosten de 0,2-0,25, vuelta en 8 cuadros con ease-out. Dentro, el mundo y el personaje corren en el mismo tiempo.

Por que: una camara lenta "hasta que se ejecuta" dejo 0,25 durante 58 cuadros y se sintio pesada; un auditor leyo una salida de 2-3 cuadros como un "pop" del mundo.

## Regla 9 — Despues de mover una camara, se vuelve a medir el gesto clave

La mano que saluda a 115 px del eje de la cabeza y delante del pecho paso; a 36 px y detras del pecho, no. La orbita va hacia el lado al que gira la cabeza.

Por que: una camara movida "para que se vea mas de frente" escondio el saludo sin que nadie lo midiera; fue el unico defecto mayor de esa auditoria.

## Regla 10 — Un esquive se mide en pixeles de pantalla, no en metros

Se mide la separacion entre las cajas de los dos personajes en pantalla durante la accion.

Por que: el esquive "se leia como choque" con las siluetas fundidas; la separacion paso de −176 a +89 px y con +89 un auditor leyo la amenaza.

## Regla 11 — El ultimo plano se mueve hasta el fundido

Ningun tramo congelado antes del fundido (diferencia media entre cuadros bajo 0,05, el umbral de `Modelo_de_prueba_Animacion`).

Por que: el final fue defecto en todas las revisiones: un plano estatico largo, el personaje diminuto, carteles de ~12 px. Es lo ultimo que ve quien evalua.

**Avanza** `18_Cine_y_montaje_del_corto_animado` §R19 ("el final cierra con fundido de ≥1 s"): hasta el fundido, la imagen no queda congelada, medido con la diferencia entre cuadros.

## Verificacion

Se mide sobre los cuadros renderizados desde la camara real: eventos tapados, alto del personaje en el gesto, x del personaje a los dos lados de cada corte, angulo y escala de cada corte, separacion en pixeles de un esquive, diferencia media entre cuadros al final. La camara de juego como pivote que sigue al personaje por restriccion esta en `Rigging y skinning` §Para animar por claves; la luz a los dos lados de un corte, en `RA-015` regla 8.

Si se lee en movimiento no lo dice ningun instrumento: lo juzga una persona mirando el video a su velocidad.

## Fuentes

- `18_Cine_y_montaje_del_corto_animado` (Biblioteca) — R2, R12, R19.
- `11_Camara_y_encuadre` (Biblioteca) — oclusion y FOV kick de la camara de juego.
- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): el docente pidio que la camara deje ver el peso; el owner pidio cortes secos con sentido y una camara brusca en el dash; los auditores midieron oclusion, tamano y cortes.
