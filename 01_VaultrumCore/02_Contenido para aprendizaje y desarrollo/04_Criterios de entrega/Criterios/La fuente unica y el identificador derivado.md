## Que es

Los seis niveles de la campaña viven en **un** archivo (`levels_spec.py`). De ahí salen cinco cosas distintas:

```txt
levels_spec.py  ──┬──►  assets de Unity (datos del nivel)
                  ├──►  escenas autoradas (YAML)
                  ├──►  la simulación de balance
                  ├──►  los mapas ASCII de los LDS
                  └──►  la página de resumen
```

Y los `GUID` y `fileID` de todo lo generado se derivan **por hash del nombre** (`uuid5`), no al azar. La consecuencia es la que importa: **regenerar es idempotente**, y ninguna referencia del motor se rompe al regenerar.

> **Un dato que necesita existir en dos formatos se escribe una vez y se genera N veces.**
> **Y los identificadores de lo generado se derivan de su contenido, nunca al azar — si no, regenerar invalida todo lo que ya apuntaba.**

La segunda mitad es la que casi nadie escribe, y es la que decide si la primera sobrevive a la segunda corrida. Un generador que produce identificadores nuevos cada vez sirve exactamente una vez: la siguiente regeneración rompe las referencias que la anterior creó, y a partir de ahí el equipo deja de regenerar y empieza a editar a mano lo generado. Ahí murió la fuente única, sin que nadie lo declare.

---

## Cuando aplica

Cuando el mismo dato tiene que existir en dos o más formatos que no se pueden fusionar: datos del motor y datos de la simulación, la spec y el asset, el contenido y su documentación.

Tres preguntas:

```txt
1. ¿Cuál de estos formatos es la fuente y cuáles son derivados? (si hay dos fuentes, hay un bug esperando)
2. ¿Regenerar es idempotente? Probarlo: generar dos veces y comparar.
3. ¿De dónde salen los identificadores? Si la respuesta es "aleatorio", el generador sirve una vez.
```

---

## Que NO es

**No es "generar todo".** La fuente única puede perfectamente ser el archivo **autorado a mano** —una escena, un asset del Inspector— y los derivados salir de ahí. Qué formato es la fuente lo decide `La superficie de autoría`: la fuente vive donde el owner va a tocar. Esta nota no elige el formato; prohíbe que el mismo dato se escriba dos veces.

**No es una regla de código.** Aplica igual a documentación: un número que aparece en la spec y en el índice, escrito dos veces, es la misma falla con otro traje.

**No pide un generador para dos formatos triviales.** Si copiar a mano cuesta menos que mantener el generador, copiar a mano está bien — pero entonces hay una sola fuente igual, y la copia se declara copia.

---

## Como se usa

El generador se archiva como **instrumento ejecutable** junto a la salida que produce, no como script suelto: en el proyecto, dentro de la carpeta del área dueña de esa salida. La prueba de que la regla se cumple es de una línea: **regenerar y ver que el diff sea vacío.**

Decisión del maintainer (2026-11-27): **un dato repetido es más costo y menos optimización.** En el vault, Arquitectura y Conocimiento responden de que no pase: una ubica cada dato en un solo lugar, la otra no deja entrar el duplicado.

---

## De donde salio

Una entrega donde seis niveles vivían en un solo archivo de especificación, y de él salían los datos del motor, las escenas, la simulación de balance, los mapas de la documentación y la página de resumen. Los identificadores de lo generado se derivaban del nombre con `uuid5`: regenerar dos veces daba el mismo resultado, y ninguna referencia se rompía.

Pertenencia: es criterio de arquitectura de datos tanto como de entrega. Vive en esta sección porque su prueba es de entrega —regenerar y ver el diff vacío— y porque es la contracara de `La superficie de autoria`, que decide cuál de los formatos es la fuente.

---

## Regla final

Un dato, una fuente. Lo demás se genera, y se puede volver a generar sin romper nada.

Si regenerar da miedo, la fuente única ya murió.
