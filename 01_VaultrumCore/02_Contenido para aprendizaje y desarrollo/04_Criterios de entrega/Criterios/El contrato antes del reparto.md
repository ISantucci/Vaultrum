## Que es

Investigación del catálogo, documentación, game feel, UI y harness de compilación corrieron **en paralelo**, como ejecutores separados. Funcionó, y se sabe por qué funcionó porque hubo un caso que no:

```txt
contrato exacto     GameFeel.Attach(...) · LevelUI.BuildGameplay(...) · esquema JSON con
                    campos y valores permitidos · C# 7, namespace global, APIs reales
                    → volvió integrable, sin re-trabajo

contrato vago       "traeme los stats del juego de referencia"
                    → volvió con nulos, y hubo que rehacerlo
```

> **Antes de repartir trabajo entre ejecutores se firma el contrato: nombres, firmas, esquema y restricciones. Un contrato vago se paga con re-trabajo exactamente igual que un requerimiento vago.**

Lo que se firma no es una descripción de la tarea. Es **la superficie por donde las piezas se van a tocar**: cómo se llama, qué recibe, qué devuelve, qué forma tiene el dato, y qué está prohibido usar.

---

## La tercera pregunta de la delegacion

El Core ya tiene dos de las tres, y ésta es la que falta:

```txt
La superficie del ejecutor   ¿PUEDE producirlo?   herramienta, escritura, red, permiso
El contrato antes del reparto ¿QUÉ exactamente?    nombres, firmas, esquema, restricciones
La decisión en ausencia       ¿QUIÉN decide?       cuando el que decide no está
```

Las tres se contestan antes de delegar, y ninguna reemplaza a las otras. Un ejecutor que puede, con un contrato exacto, y sin autoridad para decidir, se traba. Uno con autoridad y sin contrato, vuelve con algo que no encastra.

---

## Cuando aplica

Cuando el trabajo se reparte entre más de un ejecutor —agentes, áreas, personas— y las salidas tienen que encastrar entre sí. La señal de que hace falta es simple: **si dos piezas se van a tocar, la línea donde se tocan se escribe antes.**

Y el corolario que habilita la paralelización, que es lo que estaba faltando escrito:

> **Lo secuencial de la cadena de la Agencia es el *gate*, no la *producción*.** Dos artefactos cuyo insumo ya está cerrado pueden producirse a la vez; lo que no se puede adelantar es el punto de sincronización.

---

## Que NO es

**No es escribir la implementación por adelantado.** El contrato es la frontera, no el contenido. Quien ejecuta decide cómo, dentro de las restricciones.

**No es un contrato por cada tarea.** Una tarea que no se toca con ninguna otra no necesita frontera: necesita un requerimiento claro, que es otra cosa y ya está cubierta.

**No convierte un pedido vago en uno bueno.** *"Traeme los stats"* con firma exacta sigue siendo vago: el contrato define la forma del dato, no su procedencia. Para eso está la marca de verificación por registro (`La fidelidad del sustituto`).

---

## Como se usa

Antes de repartir, una sección corta —cinco líneas alcanzan— con cuatro campos:

```txt
Nombres y firmas   cómo se llama lo que devolvés y qué recibe
Esquema            la forma exacta del dato, con los valores permitidos
Restricciones      versión del lenguaje, namespaces, APIs prohibidas, estilo
Qué NO tocar       lo que ya existe y no es tuyo
```

Si la respuesta a cualquiera de los cuatro es *"como te parezca"*, esa es la parte que va a volver mal.

---

## De donde salio

Dos entregas con cinco frentes en paralelo. Cuatro salieron con contrato exacto —firmas, esquema del dato con sus valores permitidos, restricciones del lenguaje— y volvieron integrables. Uno salió con un pedido vago y volvió con nulos; quedó declarado como riesgo en los dos gates de calidad siguientes. Otra lectura del mismo trabajo señaló el hueco desde el otro lado: la cadena no decía qué se podía correr en paralelo.

---

## Regla final

Si dos piezas se van a tocar, la línea donde se tocan se escribe antes de repartir.

Lo que quede en "como te parezca" es lo que vuelve mal.
