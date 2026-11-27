## Propósito

Medir el estado de seguridad del sistema y dejarlo escrito en un `SEG`.

---

## Entrada del flujo

- El vault en el estado que se quiere medir.
- La última pasada, si existe, para comparar.

---

## Transformación que realiza

```txt
seguridad.py <raíz>
   ↓
hallazgos y avisos, cada uno con su pregunta
   ↓
preguntas de juicio (2, 4, 9), recorridas a mano
   ↓
comparación con la pasada anterior: qué se cerró, qué sigue, qué es nuevo
   ↓
SEG escrito
```

---

## Salida esperada / formato

```txt
## Medición (salida del instrumento, tal cual)
## Hallazgos — pregunta · qué · área dueña
## Avisos — pregunta · qué decisión hay detrás
## Preguntas de juicio
## Contra la pasada anterior
## Lo que esta pasada no ve
## Estado
```

---

## Criterios de aceptación

- La salida del instrumento está copiada, no resumida.
- Cada hallazgo tiene área dueña.
- Lo que es juicio está marcado como juicio.
- Lo que no se ve está declarado.

---

## Condiciones de avance

Con hallazgos, la pasada cierra en **Ajustar** y rebota al área dueña. Sin hallazgos, cierra en **Cerrado**, con los avisos a la vista del owner.

---

## Qué debe evitar

No cerrar en Cerrado con un hallazgo abierto. No esconder un aviso porque ya se conoce. No arreglar dentro de la pasada.

---

## Resultado final

Un `SEG` que dice qué se midió, qué se encontró y qué no se pudo ver.
