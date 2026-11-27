## Que es

Dos entregas con **el mismo contenido** y forma distinta no son la misma entrega. `TL-002` entregó seis niveles completos, balanceados y jugables, construidos enteramente por script en runtime. El owner los vio y pidió lo contrario:

> *"quiero ver las cosas en la Hierarchy, no hagas todo por script, no tengo manera de modificar nada a mano".*

`TL-003` fue rehacer la forma de la entrega completa —escenas, prefabs, HUD autorado— **sin cambiar una sola regla de juego**. Una entrega entera de costo, cero cambio de contenido.

El criterio, en una línea:

> **Una entrega no se define solo por lo que hace: se define por dónde el que la recibe va a poder meter la mano.**

Y su consecuencia, que es la que la vuelve una pregunta de relevamiento y no una preferencia:

> **"Generado por script" optimiza para quien la produce. "Autorado en el editor" optimiza para quien la recibe. Son dos entregables distintos, y elegir mal cuesta la entrega entera.**

---

## Cuando aplica

En el relevamiento de Producción, **antes de escribir el primer `RQ`**. La pregunta es fija y no se deduce:

```txt
¿Dónde vas a querer tocar lo que entreguemos?
   en el Inspector / la escena      → todo tiene que existir como objeto autorado
   en un asset de datos             → la fuente es un asset, el motor solo lo lee
   en código                        → puede vivir en el código, con nombres estables
   no lo vas a tocar                → generar es correcto, y es lo más barato
```

Las cuatro respuestas son válidas. La que no es válida es no haber preguntado: ahí la arquitectura de entrega la elige quien construye, que es exactamente quien no la va a usar.

---

## Que NO es

**No es "todo autorado a mano".** La cuarta respuesta existe y es legítima: si nadie va a tocar el resultado, generarlo es más barato, más consistente y más fácil de regenerar. Lo que la regla prohíbe es **suponer** la respuesta.

**No es lo mismo que `La superficie del ejecutor`.** Esa nota pregunta si quien ejecuta **puede** producir el artefacto —escritura, herramienta, red, permiso—. Ésta pregunta dónde quien lo recibe va a **modificarlo**. Una mira hacia atrás en la cadena; la otra, hacia adelante.

```txt
La superficie del ejecutor   ¿puede producirse?     mira al que construye
La superficie de autoría     ¿puede modificarse?    mira al que recibe
```

**No es cosmético.** La editabilidad del resultado es una *table-stake* en el sentido de `Baseline de entregable`: no es una funcionalidad extra, es la condición para que el entregable sirva a quien lo pidió. Un nivel que no se puede tocar no es un nivel austero: es un nivel cerrado.

---

## Como se usa

La respuesta se escribe en el cuaderno del proyecto, en el relevamiento, y **condiciona la `SOL` antes de que se escriba**. Al cerrar, el `VE` la verifica de la forma más barata que existe: abrir el entregable donde el owner dijo que lo iba a tocar, y tocar una cosa.

Si la respuesta cambia a mitad de camino, eso es un cambio de alcance con su costo, no un ajuste.

Decisión del maintainer (2026-11-27): **se respetan las buenas prácticas de cada herramienta, y nada va fijo en el código salvo que sea realmente necesario.** Un valor que el que recibe puede querer cambiar vive donde esa herramienta espera que se lo cambie.

---

## De donde salio

Dos entregas consecutivas del mismo proyecto, medidas una contra la otra:

| | `TL-002` | `TL-003` |
|---|---|---|
| contenido | 6 niveles, balance simulado, HUD, estados | **el mismo** |
| forma | construido por script en runtime | escenas, prefabs y HUD autorados |
| motivo del re-trabajo | — | el owner no podía modificar nada a mano |
| reglas de juego cambiadas | — | ninguna |

---

## Regla final

La forma de la entrega la elige quien la va a usar, y se le pregunta antes del primer requerimiento.

Si nadie preguntó, la eligió quien construye.
