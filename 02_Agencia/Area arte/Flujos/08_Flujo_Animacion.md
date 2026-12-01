## Propósito

Animar por claves en Blender un video, en bloques que mide otro antes de que arranque el siguiente. Su dueño es `08_Animador`.

---

## Entrada del flujo

- El rig probado con poses, salido de `03_Flujo_Construccion` y `06_Flujo_Verificacion_Malla`. Lo que se anima sobre un rig sin probar se rehace.
- La referencia y el lenguaje de movimiento que fija el owner.
- El `UXS`, si hay interfaz. Cuánto entra y dónde no lo decide este flujo.

---

## Transformación que realiza

- Antes de la primera pose, `08_Animador` escribe la tabla de eventos: cuadro, qué se ve, motivo de cada corte, qué luz responde a qué causa.
- Parte el video en bloques. Cada bloque se anima, se congela su `.blend`, se renderizan los cuadros de control y pasa a `05_Flujo_Coherencia`.
- Exporta los contactos —cuadro y pie de cada pisada— y anota cada inserción de cuadros en un mapa acumulado. Los dos van a `09_Flujo_Sonido`.

---

## Salida esperada / formato

```txt
## Tabla de eventos
## Bloques
   bloque — rango — .blend congelado — medido por 05 — correcciones aplicadas
## Contactos exportados
   cuadro — pie
## Mapa de cuadros insertados
   desde T, corrido N — acumulado
## No visto
   lo que no se vio a velocidad real ni con sonido
```

---

## Criterios de aceptación

- La tabla de eventos existe antes de la primera pose, y cada corte tiene su motivo.
- Cada bloque cerrado tiene su `.blend` congelado y la medición de `05_Guardian_Visual`.
- Los contactos salen exportados de la animación, no de una cadencia supuesta.
- Cada inserción de cuadros está en el mapa.

---

## Condiciones para avanzar

**Un bloque por vez.** El siguiente arranca cuando `05_Flujo_Coherencia` midió el anterior y sus correcciones están aplicadas. Quien animaba se aprobó solo, y una revisión ajena le desarmó tres cifras: un bloque que arranca sobre otro sin medir hereda sus defectos.

La medición corre aparte, sobre los cuadros renderizados, no sobre el Blender que está animando: en cada Blender corre un solo bloque de trabajo por vez (`Blender por MCP`).

Con el último bloque medido, avanza a `07_Flujo_Entrega` con el `.blend` congelado. `09_Flujo_Sonido` corre en paralelo desde la primera tabla de eventos.

---

## Qué debe evitar

No anima sin tabla de eventos. No arranca un bloque sobre otro sin medir. No mide en el mismo Blender que está animando. No corre a mano el tiempo de todo el video: eso es una herramienta con su mapa (`Blender por MCP`). No declara en ley lo que no midió otro.

---

## Resultado final

Un video animado en bloques medidos, con su `.blend` congelado, su tabla de eventos y sus contactos listos para el sonido y la entrega.
