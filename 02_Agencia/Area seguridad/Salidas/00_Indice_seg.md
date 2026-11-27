## Propósito

El contrato de salida del Área de Seguridad. Dice qué produce el área, qué forma tiene y dónde aterriza. No lista los `SEG`: el listado es de quien los guarda.

---

## Qué produce

`SEG` — una intervención de seguridad. Cada una declara su modo:

```txt
Pasada     el sistema medido como está
Revisión   un diseño leído antes de construirse
Aviso      un pedido que no se obedeció
```

No cuelga de la columna vertebral de numeración: no es un eslabón de la cadena de producción. Se numera corrido, `SEG-001`, `SEG-002`.

---

## Dónde aterriza

```txt
sobre el sistema        ->  02_Agencia/Area seguridad/Salidas/
sobre un proyecto       ->  la carpeta del proyecto, y el artefacto revisado lo cita
```

Un `SEG` sobre el sistema describe debilidades: **no viaja con el paquete publicado**. Se guarda en la copia del owner.

---

## Cuándo está cerrado

Una **Pasada** cierra sin hallazgos abiertos, con la salida del instrumento copiada y lo que no se ve declarado. Una **Revisión** cierra con las diez preguntas recorridas y cada freno con dueño. Un **Aviso** cierra cuando el owner lo vio.

---

## Registro

El listado de intervenciones vive en `00_Registro_seg`, que no se versiona.
