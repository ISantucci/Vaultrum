# RA-011 — Locomocion por apoyos: cada pierna se sigue por separado

**Insumo:** la caminata de Miles con Codex. Dos correcciones del owner: la caminata **repetia la misma pierna**, y otra version **parecia correr**. Integrado desde el `Manual del animador de Vaultrum` el 2026-09-25.
**Insumo 3D:** el trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): una carrera que "corria en el lugar" aunque el pie no patinaba, y persecuciones con personajes secundarios. Integrado por la cosecha de `ARQ-038` el 2026-12-01.
**Estado:** Vigente.

## Lo que paso

```txt
dos movimientos parecidos no son dos apoyos alternados   -> la misma pierna, dos veces
una caminata no se define por la velocidad                -> zancada larga + vuelo = carrera
```

Las dos se veian bien en la vista previa. Las dos se ven mal apenas se sigue un pie cuadro por cuadro.

## Regla 1 — Los miembros se nombran por anatomia

**I = izquierda del personaje. D = derecha del personaje.** Cerca o lejos de camara son descripciones adicionales, no sustitutos. Durante la revision se pueden usar marcas de color temporales que no van en la entrega.

## Regla 2 — El ciclo se aprueba por contactos, y despues se intercala

Esquema de trabajo de ocho poses para una caminata convencional —no es obligacion de usar ocho cuadros ni tiempos iguales—:

```txt
01  contacto I     I llega adelante; D termina atras
02  descenso I     se acepta el peso sobre I; la pelvis baja un poco
03  paso D         D cruza junto al apoyo I; rodilla flexionada
04  elevacion I    I impulsa; D avanza hacia el proximo contacto
05  contacto D     D llega adelante; I termina atras
06  descenso D     se acepta el peso sobre D
07  paso I         I cruza junto al apoyo D
08  elevacion D    D impulsa; I prepara el contacto 01
```

En una caminata siempre hay algun apoyo, y suele haber doble apoyo en los cambios. Una carrera incorpora **vuelo**, y ademas cambia postura, impulso y energia: no es la caminata reproducida mas rapido.

## Regla 3 — La revision sigue un pie, despues el otro

```txt
1  seguir el pie I por todos los cuadros; despues el D
2  cada uno pasa por avance, contacto, apoyo y salida
3  la rodilla se lee sin alargar el paso de mas
4  oposicion de brazos y piernas, si el estilo la pide
5  08 -> 01: continuidad de posicion y de direccion
6  NO exportar una copia de 01 como ultimo cuadro: en bucle es una pausa
7  probar con el desplazamiento real del juego, para ver si patina
```

## Regla 4 — In-place o root motion, y quien mueve al personaje

**In-place**: el ciclo no se desplaza; lo mueve el juego. En un ciclo in-place el pie apoyado **retrocede respecto del cuerpo**, y eso no es patinaje: tiene que quedar quieto respecto del mundo al sumarle el avance del personaje.

```txt
primera referencia   velocidad ~= distancia recorrida por ciclo / duracion del ciclo
despues              se ajusta mirando los contactos, no la formula
```

**Root motion**: el desplazamiento de la raiz de la animacion conduce al personaje. Elegirlo es coordinar animacion y movimiento; no se suma por accidente al desplazamiento del controlador. Ver la documentacion de Epic sobre root motion.

## Regla 5 — Cada accion trae sus poses y su control

```txt
idle             base · respiracion · regreso       no deriva, no cambia de tamano, se interrumpe
saludo 1 mano    levantar · saludo · bajar          el otro brazo NO repite el gesto
correr           apoyos alternos · impulso · vuelo  no es una caminata acelerada
                 · recepcion
salto brazos     preparacion · despegue · ascenso   brazos legibles; aterriza con el contacto real
abiertos         · apice · caida · aterrizaje
golpe arriba     preparacion · extension · impacto  puno sobre la cabeza; alcance compatible
                 · recuperacion                     con la hitbox
agacharse        entrada · pose sostenida · salida  pies anclados; cambio de collider acordado
pulsar boton     aproximar · palma abierta          la mano llega sin atravesar; el EVENTO
                 · contacto · retirada              ocurre en el contacto
dano             impacto · reaccion · recuperacion  recuperacion visual != fin de invulnerabilidad
```

**Saltos de duracion variable:** ascenso, caida y aterrizaje separados, no un clip fijo. Un techo puede cortar el ascenso antes del apice, y el animador tiene que saberlo.

**Combate:** preparacion, actividad y recuperacion se acuerdan con Game Design, igual que cancelaciones y prioridades. El momento de dano **se documenta como evento**; no se deduce de la pose mas extendida.

## En 3D, por claves

**Caso:** un personaje 3D animado por claves en Blender, con desplazamiento (caminata, carrera, persecuciones), en un video donde nadie lo controla. Las reglas 1 a 5 siguen valiendo; estas agregan lo que hizo falta en 3D, donde el pie apoyado quieto no alcanzo para que la carrera se leyera.

### Regla 6 — El ciclo va en sitio y el desplazamiento en `root`

`root` es el hueso que traslada todo. Otra Action mueve solo el `root`, a la velocidad del apoyo (zancada / duracion del ciclo), con asas alineadas a esa pendiente en los apoyos. Los giros grandes tambien van en una Action de solo `root`, sostenida.

Por que: con el desplazamiento en `root` la deriva del pie apoyado quedo bajo 2 mm por apoyo. Un giro de 180° dentro de la Action del cuerpo hacia que el personaje volviera a mirar adelante al terminar la tira.

### Regla 7 — Se cuentan los pasos por segundo contra la velocidad, no solo el patinaje

Carrera sostenida: 2,6-3,0 pisadas por segundo, paso de ~1 m (≈ 2 veces el largo de pierna), 33-41 % de cuadros sin pie en el piso.

Por que: con 3,7-4,2 pisadas por segundo y paso de 0,6-0,7 m, una persona que vio el video dijo que "corria en el lugar", aunque el pie no patinaba y el control de patinaje daba bien.

**Avanza** `Medicina/05_Carrera` §Relaciones ("velocidad = largo de zancada × zancadas por segundo"): el control que se corre antes de entregar, con el rango que sirvio para un personaje estilizado.

### Regla 8 — La escala de la tira sale de la cuenta, y tiene tope

Escala = velocidad del `root` / velocidad de diseno del ciclo, dentro de ±12 %. Fuera de ese rango, el que falla es el recorrido o el ciclo.

Por que: las tiras tenian escalas de 0,53 a 2,08, fuera del ±12 %; reescalarlas a la velocidad real solo bajo el patinaje 15 %, porque el problema era el recorrido.

### Regla 9 — La fase avanza con la velocidad real del `root`, cuadro a cuadro

Se parte la tira si la velocidad varia mas de 3 %. Cada tira empieza en cuadro entero. El pie baja en los ultimos 0,8 cuadros y sube en los primeros 0,6 a la velocidad del piso, en LINEAR.

Por que: la velocidad que parecia mal era un promedio con una camara lenta adentro; lo que arrastraba era el pie que llegaba y se iba moviendose. La deriva mediana de un tramo largo bajo de 46 a 19 mm.

### Regla 10 — El recorrido se planifica atado al ciclo, fuera del editor

El `root` avanza hacia donde mira el ciclo y a la velocidad del ciclo que se ve; gira solo mientras camina; los giros en el lugar usan Actions propias. Nunca se gira el `root` con un pie apoyado.

Por que: girar el `root` con el pie apoyado lo arrastro y empeoro; replanificar el recorrido bajo los cuadros con patinaje de 1808 a 301.

### Regla 11 — La deriva se pasa a pixeles con la escala del plano

0,12-0,27 px por mm segun el tamano del personaje en camara: una deriva mediana de 16,7 mm son 2-5 px.

Por que: los mm solos no dicen si se ve; en camara lateral, alta o cercana la misma deriva se nota mas.

### Regla 12 — El derrape patina a proposito y se declara

6-8 cuadros de deslizamiento, pie adelantado, torso inclinado, camara que lo muestre. Su patinaje se informa como buscado y se excluye de la meta.

Por que: un auditor no leyo un derrape con la pose quieta y el piso liso; con el deslizamiento y la camara, "se entiende". Es el gesto que mas le gusto al docente.

### Regla 13 — Un personaje secundario tiene su ciclo, no el del protagonista

Para personas estilizadas: rebote de cadera 8-12 % del largo de pierna, balanceo de brazos 60-80°, arrastre de antebrazo 1-3 y de mano 3-4 cuadros. Si la silueta no cambia con los numeros, se cambia la pose base.

Por que: con numeros cercanos al robot la silueta seguia agazapada; hubo que enderezar la pose base.

**Convive con** `Medicina/04_Marcha_humana` §Al encargo ("Rebote vertical del cuerpo ≈2–2.5% de la estatura"). Caso de esta: un personaje estilizado, medido contra el largo de su pierna. Caso de aquella: la marcha humana real, medida contra la estatura. Porqué: el estilizado exagera para leerse en un plano de video; la marcha real es la referencia para no inventar.

## Verificacion

`animacion.py <carpeta> --in-place` mide lo mecanico de un ciclo de caminata o de idle: la **linea de apoyo** no deriva entre cuadros, el **ultimo cuadro no repite al primero**, y el **enlace ultimo -> primero** no salta mas que un paso tipico del ciclo. Una carrera tiene fase aerea y no se mide con `--in-place`.

Que la pierna que apoya en 05 sea la D no lo puede decir ningun instrumento de pixeles. Se verifica a mano siguiendo un pie y despues el otro, sobre la plancha numerada, y se escribe como juicio.

En 3D, por claves: pie apoyado = talon o punta a menos de 15 mm del piso durante 3 cuadros o mas; mas de 15 mm por cuadro es patinaje; meta p95 bajo 15 mm por tramo de 100 cuadros, con el derrape declarado aparte. La deriva se informa tambien en pixeles (regla 11) y las pisadas por segundo contra la velocidad (regla 7).

## Fuentes

- [Epic Games: Root Motion](https://dev.epicgames.com/documentation/en-us/unreal-engine/root-motion-in-unreal-engine) — movimiento derivado de la raiz.
- Historial de trabajo de Miles: la caminata que repetia la pierna y la que parecia correr.
- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): la carrera que "corria en el lugar" sin patinar, el patinaje de las persecuciones resuelto replanificando el recorrido, y el derrape que mas le gusto al docente.
