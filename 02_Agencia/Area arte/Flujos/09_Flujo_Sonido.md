## Propósito

Hacer la banda de un video animado, atada a sus cuadros, con un sonido por significado. Su dueño es `09_Sonidista`.

---

## Entrada del flujo

- La tabla de eventos y los contactos exportados de `08_Flujo_Animacion`.
- El mapa de cuadros insertados, cada vez que cambia.

Corre en paralelo a `08_Flujo_Animacion` y se vuelve a correr con cada mapa de cuadros nuevo. El montaje cambia hasta el final, y una banda editada a mano no lo sigue.

---

## Transformación que realiza

- Asigna una familia a cada significado de la tabla.
- Genera la banda desde la tabla. Los tiempos no se editan en el audio: se regenera.
- Aplica el mapa de cuadros a lo que la tabla no nombra.
- Pone cada paso en su contacto exportado.
- Mezcla con un solo limitador sobre todos los stems.

---

## Salida esperada / formato

```txt
## Banda
   WAV, stems, y la versión de tabla y de mapa que usa
## Parecido avisos-eventos
## Niveles del WAV
## Sincronía
   evento — cuadro — alineado / no alineado — causa
## No escuchado
```

---

## Criterios de aceptación

- Cada aviso está medido contra cada evento, y ninguno se le parece.
- La suma de los stems da la mezcla.
- Cada evento sale alineado en el detector de ataques, o declarado con su causa.
- La banda usa el último mapa de cuadros.

---

## Condiciones para avanzar

Avanza a `07_Flujo_Entrega` con el parecido avisos-eventos, el limitador común y el detector de ataques medidos.

Vuelve a correr si llegan un mapa de cuadros o contactos nuevos.

Pasar acá no es estar escuchado. El agente no oye: la banda la escucha una persona en el control de Calidad.

---

## Qué debe evitar

No edita tiempos en el audio. No supone una cadencia para los pasos. No baja solo lo nuevo para que entre: un limitador para todos. No toma el pico del WAV como el del entregable: ese se mide en el MP4, en `07_Flujo_Entrega`. No llama escuchado a lo que midió.

---

## Resultado final

Una banda que cae en sus cuadros, con un sonido por significado, lista para armarse con el video.
