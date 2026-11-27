## Que es

Un cuaderno de proyecto enlazaba 49 artefactos al mismo escalón, y 33 de esos artefactos devolvían una arista hacia arriba: cada requerimiento a su timeline, cada spec de diseño a su requerimiento, cada ejecución a su solución. Todos esos links eran razonables uno por uno y estaban amparados por un corolario escrito.

Al ordenarlo apareció que el problema no era el exceso de links: era que **dos relaciones distintas se estaban dibujando con el mismo tipo de arista.**

```txt
CONTENCION   quien decidio que esto exista y donde vive
             indice → artefacto,  timeline → sus requerimientos
             es un ARBOL: un padre por nota, y siempre baja

CADENA       de que insumo salio cada cosa
             RQ → GDS → UXS → SOL → EJ
             NO es un arbol: converge (siete RQ entran en un SOL) y cruza carpetas
```

El criterio, en una línea:

> **Solo la contención se enlaza. Un link es la respuesta a "¿de quién cuelga esto?", nunca a "¿de dónde salió?".**

Y su prueba, que es la que lo hace decidible sin discutir:

> **Si una relación puede hacer que una nota tenga dos padres, o que un hijo apunte al padre, esa relación no es contención: se nombra, no se enlaza.**

---

## Por que la cadena no admite ninguna de las dos direcciones

Es lo que hace que el criterio no sea una preferencia. La cadena es un grafo que converge, y no hay forma de dibujarla con aristas sin romper una de las dos reglas:

| Si la cadena se enlaza… | Qué pasa |
|---|---|
| hacia abajo (`RQ` → su `GDS`) | el `GDS` queda con dos padres —su índice de área y su `RQ`— y la solución técnica, con siete |
| hacia arriba (`GDS` → su `RQ`) | el hijo apunta al padre |

No es que enlazarla esté mal de estilo: **no entra en un árbol.** La información no se pierde por nombrarla — sigue escrita en cada artefacto con backticks, dibujada entera en la *secuencia de trabajo* del timeline, y trazada una por una en la validación de entrega. Lo que se pierde es la arista, que era justamente lo que ensuciaba el mapa.

---

## La regla operativa

> **El que sabe primero es el que enlaza.**

Cuando Producción define qué se va a hacer, ahí mismo sabe en qué requerimientos se parte: por eso el timeline enlaza sus `RQ` y el `RQ` no enlaza de vuelta. Aplicado a cualquier par: si el padre puede nombrar al hijo en el momento en que lo crea, el link va en el padre. Si el hijo tiene que explicar de dónde salió, eso es prosa con backticks.

Y su corolario de forma, que evita el descanso vacío:

> **Un escalón existe si separa algo. Un índice que solo reenvía no es un escalón, es un descanso.**

---

## Cuando aplica

Al emplazar cualquier estructura donde conviven una jerarquía y un flujo: la carpeta de un proyecto y su cadena de producción, un área y sus salidas, una biblioteca y sus referencias cruzadas. Las tres preguntas:

```txt
1. ¿Esta relacion es "de quien cuelga" o "de donde salio"?
2. Si la enlazo, ¿alguna nota queda con dos padres?
3. ¿Quien de los dos sabe primero que el otro existe?
```

---

## Lo que corrigio

Este criterio reemplazó un corolario del Área de Arquitectura que decía:

```txt
"la cadena si puede cruzar de rama: una salida declara su insumo directo,
 en una linea rotulada"
```

Ese corolario era el permiso bajo el cual entraban decenas de aristas laterales en el cuaderno de cada proyecto. Quedó así: la cadena cruza de rama **nombrando**, no enlazando. La información no se pierde: sigue escrita en cada artefacto con backticks, dibujada en la secuencia de trabajo del timeline y trazada en la validación de entrega.

Decisión del maintainer (2026-11-27): **la cadena se respeta siempre, y cada cosa la escribe su encargado.** Nombrar el insumo no es saltearlo: el artefacto sigue sin existir hasta que su insumo está cerrado.

---

## Regla final

Un link contesta de quién cuelga algo. De dónde salió se dice con palabras.

Si una nota queda con dos padres, alguna de las dos aristas era cadena.
