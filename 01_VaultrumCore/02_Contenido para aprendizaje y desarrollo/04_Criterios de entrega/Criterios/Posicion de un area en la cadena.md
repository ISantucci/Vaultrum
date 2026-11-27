## Que es

Dos áreas de la Agencia tenían el mismo defecto y no lo sabían, porque el defecto no estaba en lo que hacían sino en **cuándo las dejaba entrar la cadena**.

```txt
Arquitectura   entraba cuando el grafo ya estaba sucio      → solo podía limpiar
UI/UX          entraba cuando el GDS ya estaba cerrado      → solo podía acomodar
```

En los dos casos el arreglo no fue hacer el área más rápida ni más estricta: fue **moverla en el tiempo**. Arquitectura pasó a dictar la forma antes de que se construya; UI/UX pasó a dictar el presupuesto de comunicación antes de que el sistema cierre.

El criterio, en una línea:

> **Un área que solo puede entrar después de que otra cerró está condenada a acomodar, no a decidir.**

Y su consecuencia económica, que es la que hace que valga la pena:

> **El costo se paga una vez al dictar, o muchas veces al reparar.**

---

## La segunda mitad: sin instrumento, adelantar solo adelanta la discusion

`ARQ-005` había llegado hasta acá. `ARQ-009` encontró lo que faltaba: **adelantar un área no alcanza si el área no trae un instrumento.**

Arquitectura pudo adelantarse porque tenía `grafo.py`. Cuando le dice a otra área *"esto rompe la Ley 2"*, eso se prueba, y por eso la instrucción es vinculante sin discusión.

UI/UX no podía. Su checklist de cierre tenía diez ítems y los diez eran juicio — incluidos contraste, tamaño de target y alternativa a color, que son de las cosas más triviales de medir que existen. Un área en esa posición no puede condicionar el trabajo de otra: puede opinar, y una opinión que llega antes es peor que una que llega después, porque bloquea sin poder demostrar.

> **La autoridad para condicionar el trabajo de otra área se sostiene en poder probar lo que se afirma. Sin instrumento, adelantar un área solo adelanta la discusión.**

Es la aplicación directa de `Gates verificables` —*un gate que no se puede verificar mecánicamente no es un gate, es una intención*— a la posición de un área y no solo a su cierre.

---

## Cuando aplica

Al diseñar o revisar un área de la Agencia. Las tres preguntas:

```txt
1. ¿Esta área solo puede entrar cuando otra ya cerró?
2. Si entrara antes, ¿qué decisión de la otra área cambiaría?
3. ¿Puede probar lo que afirma, o solo sostenerlo?
```

Si 1 es sí y 2 tiene respuesta concreta, el área está mal posicionada. Si 3 es *"solo sostenerlo"*, adelantarla sin construirle el instrumento va a producir un peaje, no un servicio.

---

## Que NO es

**No es "toda área debe entrar primero".** Producción entra primero por definición y Programación entra al final por definición: la posición correcta de un área es donde su decisión todavía cambia algo, no lo más temprano posible.

**No es una excusa para bloquear.** Un área adelantada que no entrega un procedimiento ejecutable se vuelve un peaje. Por eso `ARQ-005` escribió la regla de escape —editar el cuerpo de una nota existente no dispara ningún gate— y `ARQ-009` escribió la suya: cambiar el texto de una etiqueta en un `UXS` cerrado, tampoco.

**No es medir por medir.** El instrumento se construye para lo que el área afirma. Lo que la herramienta no prueba se sigue verificando a mano y **se declara como juicio**, no como medición.

**No congela lo que ya cerró.** Un área puede reabrir algo cerrado si propone algo que de verdad lo valga: la posición ordena quién decide primero, no prohíbe volver. Reabrir tiene su costo y se declara como lo que es, un cambio. (Decisión del maintainer, 2026-11-27.)

---

## Como se usa

Cuando un área nueva se define, o una existente se revisa, se declaran tres cosas en su charter: **cuándo entra**, **qué presta cuando entra antes**, y **con qué instrumento prueba lo que afirma**. Un área sin las tres está incompleta aunque produzca buenas salidas — que es exactamente lo que le pasaba a UI/UX, cuyas dos `UXS` son de las mejores salidas del vault.

---

## De donde salio

| Caso | Antes | Después | Instrumento |
|------|-------|---------|-------------|
| Arquitectura (`ARQ-005`) | entra cuando falla | está debajo de todas | `grafo.py`, 6 de 6 leyes probadas, hook de pre-commit |
| UI/UX (`ARQ-009`) | consume un `GDS` cerrado | dicta el presupuesto antes del cierre | `legibilidad.py`, 6 leyes y 2 corolarios probados |

La primera medición de `legibilidad.py` sobre las dos `UXS` ya escritas encontró tres hallazgos que dos lecturas cuidadosas no habían visto, y confirmó una afirmación que hasta entonces era solo una afirmación. Un caso es una anécdota; dos con el mismo arreglo y el mismo resultado es un patrón.

---

## Regla final

Un área se revisa por sus salidas y también por su lugar: cuándo entra, qué presta cuando entra antes, y con qué prueba lo que afirma.

Si falta la tercera, adelantarla es cobrar un peaje.
