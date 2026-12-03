# Actions y NLA

## Qué hace Vaultrum acá

Arma la animación de un personaje en Blender con `Action` (una animación con nombre propio) y el editor NLA (el que apila tiras de Actions en pistas), para poder corregirla sin romper lo que ya se aprobó.

**Caso:** un video o un clip animado por claves en Blender, con correcciones que llegan después de aprobar partes. Salió de un corto y su video de gameplay operados por agentes (2026-11).

## Con qué opera la IA

En Blender, por su consola de Python o por MCP (`Blender por MCP`):

1. **El NLA va por pistas con función.** Cuerpo (dos pistas alternadas con mezcla lineal), recorrido, mirada y correcciones en modo aditivo, respiración. Mezcla según la junta: 0 cuadros si encadenan, 4-6 con el reposo, ~8 entre caminar y correr. La pose de entrada de cada tira sale de la curva evaluada de la anterior. El NLA no extrapola ciclos ni deja partir una tira con transición pegada.
   Por qué: con asas automáticas las uniones "inventaban rebotes"; con la pose de entrada evaluada, 19 uniones dieron 0,0 mm.
   **Avanza** `18_Cine_y_montaje_del_corto_animado` §R45 y R47 ("las pistas se apilan y la superior manda", "Una acción por tira"; R45 es [M], releída en el manual 5.3 el 2026-12-03; el manual también deja mezclar las pistas): aquí además cada pista tiene una función y la mezcla depende de la junta.
2. **Se pule con capas aditivas de pocas claves.** Tiras en modo ADD, extrapolación NOTHING, claves de pose: 38 claves en 5 curvas alcanzaron. No se ponen claves cada 2 cuadros sobre una Action compartida.
   Por qué: un arreglo de cadera con claves cada 2 cuadros, casi horneado, duplicó los rebotes de cadera de la carga que el owner había aprobado; con capas aditivas, el auditor lo aceptó.
   **Avanza** `Curvas e interpolacion` §Menos claves ("A menos claves, más fácil de manipular"): la capa aditiva deja la Action original intacta y el arreglo, en pocas claves.
3. **Antes de tocar una Action compartida, se cuentan sus usos.** Usuarios y tiras recortadas (las que no arrancan en el primer cuadro de la Action). Se prueba en copia y se comparan las mismas tiras antes y después. El primer cuadro de una Action cíclica no se toca.
   Por qué: 29 de 127 picos nuevos aparecieron porque una clave de salida cayó adentro de tiras recortadas; tocar el primer cuadro de la carrera la rompió dos veces.
4. **Al rehacer claves, la base es el reposo nominal.** Escala 1 y posición 0 de la Action original, no el valor de la curva ya tocada. Una curva sin claves vale 0.
   Por qué: tomar el valor de la curva tocada como reposo dejó invisible un elemento y sin texto un cartel durante cinco versiones.

## Lo que se verifica por script, sin mirar

```txt
uniones          distancia de cada hueso entre el ultimo cuadro de una tira y el
                 primero de la siguiente
usuarios         cuantas tiras usan cada Action, y cuales estan recortadas
rebotes          rebotes chicos de cadera por segundo, antes y despues de un arreglo
                 (si suben, el arreglo agrego goma: `RA-013` regla 1)
igualdad         las tiras que no se tocaron dan 0 de diferencia en todos sus cuadros
```

## Cómo pedírselo

```txt
"Corregí <gesto> de <personaje> en <tramo> con una capa aditiva. Antes, contá los usos
 de la Action y medí los rebotes; después, compará las tiras que no tocaste."
```

## Lo que no hace

No decide la actuación: eso es `RA-013`. No arma el rig: eso es `Rigging y skinning`. No renderiza ni limpia la entrega: eso es `Render y entrega de video`.
