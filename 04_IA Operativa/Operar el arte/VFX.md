# VFX

## Qué hace Vaultrum acá

Especifica un efecto —un impacto, una explosión, un brillo de recolección, polvo al aterrizar— y verifica lo que vuelve: que se lea, que dure lo que tiene que durar y que no cueste más píxeles de los que paga.

## El pedido de un efecto

Un efecto sin propósito tapa el juego. Antes de pedirlo, cinco datos:

```txt
que comunica     el golpe conecto, se junto algo, algo va a explotar
cuanto dura      en cuadros o segundos, dentro del tiempo del gameplay
que tamano tiene en pantalla, a la distancia de juego
sobre que fondo  el real (Color en contexto)
cuanto puede     particulas y area de pixeles transparentes: el costo de un efecto es
costar           sobre todo overdraw
```

## El timing de un efecto

Un efecto es energía que aparece y se disipa. Como punto de partida:

```txt
el impacto     llega de golpe: el primer cuadro ya es el pico
la expansion   rapida
la disipacion  mas lenta que la expansion, y no tapa lo que viene despues
```

Es `09 - Timing` y `10 - Exageracion` aplicados a algo que no tiene cuerpo (`66_Elemental_Magic`).

## Con qué opera la IA

```txt
en Blender     particulas y simulaciones por Python, y renders a cuadros para un efecto
               2D (Blender por MCP)
por cuadros    un flipbook pedido a un generador sigue el circuito de Sprites y animacion 2D
en un motor    la especificacion de arriba, para que el sistema de particulas del motor la
               implemente; la IA verifica contra ella
```

## Blender sin simulación

**Caso:** efectos en Blender cuando el pedido excluye simulaciones y partículas ("nada por código"), o cuando el efecto tiene que repetirse exacto y auditarse. Salió de un corto y su video de gameplay animados por claves (2026-11). Si el proyecto admite simulación, valen igual las reglas de lectura (2, 4, 8 y 11).

1. **Un rayo son formas que se turnan.** Mallas en zigzag emisivas; cada forma dura 2 cuadros como máximo. Un chorro sostenido de ~1 s usa 8 formas que cambian cada 1-2 cuadros, más grueso al arrancar y afinándose. Visibilidad con claves `CONSTANT` (salto seco, sin interpolar).
   Por qué: da vibración sin simulación, y el owner pidió que el disparo "dure unos frames más como para darle sensación de poder".
2. **El grosor depende del plano.** En plano cercano, zigzag que se afina hacia el extremo; en gran angular, ~1,65 veces más grueso y con pulsos.
   Por qué: los auditores, sobre cuadros fijos, marcaron las formas rectas o finas como "palo blanco", "barra recta" y "columna plana".
3. **El efecto toca su origen y su destino.** Se mide el extremo contra el objetivo en cada cuadro (0,0 mm). Un haz que absorbe termina en la puerta o la ventana, no en el techo. Cómo se arma la restricción: `Rigging y skinning` §Para animar por claves.
   Por qué: los haces que iban "al cielo" no dejaban leer la casa que absorbía.
4. **El efecto del piso es translúcido, bajo y escalonado.** Primero el anillo, el polvo 3-4 cuadros después; el polvo no pasa la rodilla y no tiene el valor del personaje. El anillo entra entero en cuadro.
   Por qué: el owner vio que "hay una vez que no se ve bien" el piso: era un polvo sólido, del valor del cuerpo, que tapaba cadera y piernas.
5. **El polvo nace chato, crece rápido y muere lento.** Un cuadro antes, chato y chico; en 3 cuadros llega al 85 %; se disuelve en 16-20; se aleja 0,3-0,5 m en sentido contrario al empuje y apenas sube. En una carrera, un puff cada 2 pasos; en cada paso es adorno.
   Por qué: es el timing de arriba medido en un efecto de piso; un auditor pidió polvo en la carrera "si es chico y espaciado".
6. **La consecuencia tiene que pasar, y la gobierna una sola curva.** Si el rayo llega a una casa, la casa hace algo. Una curva de intensidad, sacada de la barra de progreso, mueve arcos, halos y chispas; cada tirón suma un pico y el remate estalla en el cuadro del destello de la barra. La luz lleva una copia de esas claves (×240 W) que se vuelve a pegar cada vez que la curva cambia: sin controladores, Blender no ata la energía de una luz a otra curva.
   Por qué: "el rayo llega a la pared y no pasa nada" fue, para un auditor, lo que más sumaba arreglar.
7. **Nada aparece ni se va cambiando de tamaño.** Nubes a tamaño fijo, solo traslación, entrando y saliendo lentas por los costados y escalonadas.
   Por qué: el owner rechazó nubes que se achicaban.
8. **Antes de entregar, alguien que no hizo el efecto dice qué ve.** Si nombra otra cosa que la pedida, se corrige.
   Por qué: un auditor leyó un polvo de frenada como "disco blanco que parece luz" y unos halos planos como "pegatina".
9. **Un disparo largo cierra con un fogonazo.**
   Por qué: la revisión independiente del corto marcó que un disparo largo pedía un cierre. La luz del rayo, que destella y decrece, está en `RA-015` regla 9.
10. **Todo con claves y mallas compartidas.** Objetos con claves Bézier en escala, posición, giro y color de objeto, visibilidad constante, materiales existentes.
    Por qué: así se cuenta, se compara cuadro a cuadro y no queda nada "por código". Polvo y humo son posiciones del mundo: ahí las claves calculadas se aceptan.
11. **El impacto de un video llega en dos tiempos.** Estrella chica en el cuadro del contacto, grande al siguiente, onda a los 2-3 cuadros; chispas desde el contacto hacia donde sale despedido el cuerpo. La respuesta del cuerpo en ese cuadro está en `RA-013` regla 6.
    Por qué: con el efecto 4-6 cuadros tarde, el golpe se leía como otro evento; en el contacto exacto, se leyó como un golpe.
    **Convive con** §El timing de un efecto ("el impacto     llega de golpe: el primer cuadro ya es el pico"). Caso de esta: un impacto de video animado por claves, que mira un espectador. Caso de aquella: el efecto de juego que confirma un golpe al jugador. Porqué: el espectador necesita ver el contacto antes del estallido; el jugador necesita la confirmación en el primer cuadro.

Fuente: trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): rayos, polvo, chispas y electricidad sin un solo sistema de partículas.

## Qué verifica

```txt
se mide     duracion; cuantos cuadros tapa a la figura que importa; area de pixeles
            transparentes que cubre (el costo esta en Overdraw y transparencias, del Core)
se juzga    si se lee lo que tiene que comunicar
```

## Cómo pedírselo

```txt
"Efecto de <evento> para <juego>: comunica <que>, dura <tiempo>, ocupa <tamano>,
 sobre <fondo>, presupuesto <particulas / area>."
```

## Lo que no hace

No decide si el evento necesita un efecto: la cadena de feedback la diseña Game Design y su canal UI/UX.
