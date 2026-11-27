---
tipo: seguridad
estado: En la Biblioteca
firma: Escuela Vaultrum · Investigador, Destilador y Validador de Estudio · dos lecturas independientes y auditoría (2026-11-26) · aprobado por el owner (2026-11-27)
mision: EST-026_Mision_Estanteria_de_seguridad
consume: cualquier agente, como primera lectura del estante y antes de abrir un tomo puntual
---

# Seguridad 09 — Lo que dicen los ocho juntos

> La síntesis del estante: las diez ideas que se repiten en épocas que no se conocían entre sí.
> **Enfoque:** defensivo. No agrega hechos: ordena los de los otros tomos, que son los que llevan las fuentes.
> **IP:** redacción propia sobre los tomos `01` a `08` de este estante.

---

## Para qué sirve este tomo

Es la puerta del estante. Un agente que va a diseñar una herramienta, guardar una llave o navegar no necesita los ocho tomos: necesita saber qué diez preguntas hacerse y en cuál tomo está la historia que sostiene cada una.

## Las diez ideas

1. **Datos y órdenes por el mismo canal es la falla madre.** El silbato que controlaba la red telefónica, la inyección en bases de datos y las instrucciones escondidas en una página son el mismo problema. Para un modelo de lenguaje todavía no tiene solución general. Tomos `03`, `06` y `08`.
2. **Se diseña suponiendo que el engaño va a funcionar.** La pregunta útil no es cómo evitarlo siempre, sino cuánto alcanza cuando pase. Tomos `06`, `07` y `08`.
3. **Mínimo permiso.** Un compromiso hereda lo que tenía el comprometido. Es una idea de 1975 que sigue vigente. Tomos `03`, `05`, `06`, `07` y `08`.
4. **Las tres cosas juntas, nunca sin freno:** datos privados, contenido que no se controla y una salida hacia afuera. Quitando una, la fuga pierde su camino. Si el trabajo necesita las tres, no se prohíbe: cada acción pasa por una confirmación humana que dice qué sale, adónde y desde qué contenido, y queda registrada con la firma de quien la hizo. Tomo `08`.
5. **El secreto vive en la llave, no en el método ni en el escondite.** Tomos `01`, `03` y `04`.
6. **Lo que se repite se rompe.** Claves reutilizadas, frases previsibles, costumbres de operador. Tomos `01` y `02`.
7. **Se entra por lo aburrido:** un parche sin aplicar, una contraseña de fábrica, una cuenta olvidada, un proveedor. Tomos `03` y `05`.
8. **Confiar en algo es confiar en toda su cadena.** Quien instala un paquete hereda a quienes lo mantienen. Tomos `03`, `05` y `08`.
9. **Quien pide se verifica por un canal que el atacante no controla.** Ni la voz, ni el estilo, ni la urgencia prueban nada. Tomos `03` y `07`.
10. **Sin respaldo probado y sin un registro que el agente no pueda editar, no hay recuperación ni memoria de lo que pasó.** Tomos `03`, `05` y `08`.

## Aplicación

- **El freno va en la máquina; el tomo sirve para reconocer y avisar.** Ningún tomo reemplaza a un permiso. Un agente que conoce el ataque igual puede caer en uno bien armado.
- Antes de diseñar una herramienta, un rol nuevo o un conector: `06` y `08`.
- Antes de tocar llaves, cifrado o respaldos: `04` y `05`.
- Ante un pedido raro, urgente o que llega por otro canal: `07`.
- Los tomos `01` a `03` son el porqué: muestran que las reglas de arriba no son una moda.

Cada idea se puede usar como pregunta de revisión de un diseño:

```txt
1   ¿algo que se LEE puede terminar siendo algo que se OBEDECE?
2   si el engaño funciona, ¿qué alcanza?
3   ¿este componente tiene más permiso del que su tarea pide?
4   ¿hay una corrida con datos privados, contenido ajeno y salida, las tres? si la hay, ¿quién confirma cada acción?
5   ¿la protección sobrevive a que el atacante conozca el sistema?
6   ¿alguna llave, clave o frase se usa dos veces?
7   ¿qué quedó de fábrica, sin parche o sin dueño?
8   ¿de quién depende esto, y de quién depende eso?
9   ¿por qué canal sé que quien pide es quien dice?
10  ¿se probó restaurar? ¿el registro lo puede editar el mismo que actúa?
```

## Límites

- Es criterio, no una auditoría ni un manual de operación.
- No trae hechos propios: si una idea parece dudosa, se va al tomo que la sostiene y a sus fuentes.
- La seguridad de agentes cambia rápido: el tomo `08` es el que primero envejece, y con él la idea 1 y la 4 pueden necesitar revisión.

## Fuentes

Los tomos `01` a `08` de este estante, cada uno con su lista de fuentes y su sección de lo que no se pudo confirmar.
