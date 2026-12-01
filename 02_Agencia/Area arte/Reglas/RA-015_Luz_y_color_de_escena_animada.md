# RA-015 — Luz y color de una escena animada: la luz responde a su causa y no se lee como falla

**Insumo:** el mismo trabajo que `RA-013`, renderizado en EEVEE con AgX; aca, los pedidos del owner sobre ventanas, farolas y noche, y las mediciones de color y luminancia por cuadro.
**Estado:** Vigente.

## Lo que paso

```txt
subir la emision para saturar                el amarillo salia dorado y el rojo, blanco
un velo blanco delante de la interfaz        lavaba las descargas; parecia la niebla y no era
una farola que cambiaba cada 1-3 cuadros     un auditor la llamo "estrobo"
la luz de la casa con su propia curva        se desincronizaba del efecto que la causaba
```

## Regla 1 — Bajo AgX, la saturacion se gana bajando intensidad

AgX es la transformacion de color de Blender: subir la emision lleva a blanco. El color se mide en el render, no en el material.

Por que: el amarillo salia dorado (206, 167, 86); bajando la emision de (1,05; 0,56; 0) a (0,5; 0,45; 0) quedo ≈(171, 157, 38).

## Regla 2 — El destello se hace con luz, no con un velo delante de la interfaz

El destello de un disparo lo hacen la luz de la mano y un borde detras de la interfaz. Un plano blanco de pantalla completa queda en alfa 0.

Por que: con el velo el promedio del cuadro daba (167, 174, 181), gris; sin el, (130, 138, 148). Se aislo midiendo: no era la niebla.

## Regla 3 — En el destello de un impacto, se baja el blanco del piso

20-30 % menos de blanco en el suelo y el disco del destello a la mitad, para que el cuerpo siga leyendose.

Por que: el piso iluminado se comia cadera y piernas en el cuadro de mas fuerza de la carga.

## Regla 4 — Ninguna luz ni tecla que titila pasa de 3 cambios por segundo

En una luz que falla: intervalos irregulares de 8 cuadros o mas, maximo 3 cambios en 25 cuadros, y varias luces no se apagan en el mismo cuadro. Una tecla titila con ciclo de 10-12 cuadros.

Por que: un auditor llamo "estrobo" a una farola que cambiaba cada 1-3 cuadros; se le consulto al owner y no lo objeto. Con 9 cambios en 3 s quedo "al limite"; con 7 irregulares, separados 8 cuadros o mas, cerro.

## Regla 5 — Un parpadeo suelto necesita reaccion

Para leerse como intencion, un destello tiene que durar, repetirse o tener respuesta del personaje.

Por que: un revisor leyo como error un destello de 1 cuadro sin nadie que reaccionara.

## Regla 6 — Las luces que "recalculan" se escriben a mano, con un ritmo que se calma

Tramos que bajan de intensidad (violento, medio, calmo, fijo), sin dos ventanas con el mismo patron. Prenden cuando ocurre la causa —durante el disparo, no durante la carga— en orden de distancia a la fuente, con un cuadro a ~2,5 veces su valor.

Por que: el owner dio el orden: "mientras el rayo dispara a la luz, ahí es cuando se van prendiendo las luces de la casa en orden", "no mientras carga"; diez apagones sueltos se quitaron al reverificar.

**Avanza** `18_Cine_y_montaje_del_corto_animado` §R36 ("El encendido sincroniza"): el encendido de muchas luces, con orden, ritmo y un pico por luz.

## Regla 7 — Ningun salto de luz de un cuadro sin evento

Se mide la luminancia de cada cuadro. Una caida grande en un cuadro, sin un evento que la cause, se corrige.

Por que: una caida de 27 % en un cuadro (117,6 → 86,3) un auditor la leyo como "apagon".

## Regla 8 — En cada corte se compara la luz a los dos lados

Un cambio de luz sin motivo en la tabla de eventos se corrige o se motiva.

Por que: un auditor marco como corte sin motivo un paso de luz azul a sol.

**Avanza** `18_Cine_y_montaje_del_corto_animado` §R35 ("Luz motivada: toda luz visible tiene fuente en cuadro o sugerida"): la motivacion se controla tambien en el corte, no solo dentro del plano.

## Regla 9 — La luz de un rayo destella y decrece

Destella solo en los cuadros de destello y en el sosten baja (de 4200 a 850 W en el corto).

Por que: el owner pidio que el disparo "dure unos frames mas" para dar sensacion de poder; un sosten a pleno se leia plano.

## Regla 10 — Antes de arreglar una luz rara, se mide de donde viene

Por que: el "polvo que brilla" era el piso iluminado por la luz de la mano, no el polvo.

## Regla 11 — La oscuridad que trae un evento se va con el

Si una tormenta trae la noche, el dia vuelve cuando se van las nubes. La luminancia del cielo baja y sube sin escalones.

Por que: el owner lo pidio explicito: "no quiero que termine de noche".

**Convive con** `18_Cine_y_montaje_del_corto_animado` §R34 ("El paso de atardecer a noche es gradual y no retrocede"). Caso de esta: una noche traida por un evento de la historia. Caso de aquella: el paso natural del tiempo. Porqué: la noche del evento se va con su causa; la del reloj no vuelve atras.

## Verificacion

Se mide sobre los cuadros renderizados: color en pixeles, luminancia por cuadro, cambios por segundo de todo lo que titila, luz a los dos lados de cada corte. La luz que responde a la curva de un efecto (una copia de sus claves que se vuelve a pegar) esta en `VFX` §Blender sin simulacion.

Que el tope de 3 por segundo alcance para fotosensibilidad no esta probado: es criterio del proyecto, sin fuente externa.

## Fuentes

- `18_Cine_y_montaje_del_corto_animado` (Biblioteca) — R34, R35, R36.
- Trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): el owner ordeno el encendido de las ventanas y pidio que la noche se fuera con la tormenta; los auditores midieron color, luminancia y titileo.
