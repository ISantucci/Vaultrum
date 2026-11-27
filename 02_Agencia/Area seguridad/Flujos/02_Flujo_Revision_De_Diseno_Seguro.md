## Propósito

Revisar un diseño contra las diez preguntas antes de que se construya.

---

## Entrada del flujo

- El artefacto que diseña: un `SOL`, una skill, la ficha de un rol o de un conector.
- La declaración del área dueña de qué hace lo diseñado: navega, guarda llaves, expone algo o actúa solo.

Si falta el artefacto escrito, no se revisa de memoria: se devuelve.

---

## Transformación que realiza

```txt
tomo 09 (las diez preguntas)  +  un tomo, el de la decisión
   ↓
por cada pregunta: ¿aplica? ¿por dónde entra? ¿qué alcanza? ¿qué lo frena?
   ↓
frenos que faltan, con dueño
   ↓
SEG de revisión
```

El orden importa: primero **qué alcanza** un engaño que funciona, después cómo evitarlo.

---

## Salida esperada / formato

```txt
## Diseño revisado (artefacto y versión)
## Tomo cargado
## Caminos — pregunta · por dónde entra · qué alcanza · qué lo frena
## Frenos que faltan — cuál · de quién es
## Juicio declarado
## Decisión: pasa / pasa con frenos pendientes / vuelve al dueño
```

---

## Criterios de aceptación

- Las diez preguntas están recorridas; la que no aplica dice por qué.
- Ningún camino está escrito como procedimiento.
- Cada freno que falta tiene dueño.

---

## Condiciones de avance

El artefacto revisado cita el `SEG`. Con frenos pendientes, los lista como deuda propia.

---

## Qué debe evitar

No revisar sin el diseño escrito. No cargar el estante entero. No rediseñar.

---

## Resultado final

El diseño sale con sus caminos de ataque nombrados y sus frenos asignados, antes de existir.
