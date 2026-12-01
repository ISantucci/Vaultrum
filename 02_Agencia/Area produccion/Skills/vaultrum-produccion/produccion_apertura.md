# Producción — el relevamiento de apertura (Paso 1)

> Parte de la skill `vaultrum-produccion`. Se carga desde su `SKILL.md`, en el paso que la nombra; no se usa sola.

### La tensión, resuelta

El costo del owner se mide en **prompts**, no en preguntas. Quince preguntas en un turno cuestan un prompt; descubrir en la sesión doce que nadie definió la condición de derrota cuesta muchos más.

Se releva **por tandas**, no de a una pregunta por turno y no las quince de golpe.

```txt
TANDA 1   bloques 1 a 3   preguntas 1-10   identidad, forma jugable, alcance y entorno
TANDA 2   bloques 4 y 5   preguntas 11-15  contexto, límites y criterio de cierre
          -> la tanda 2 no se abre si la 1 ya dejó todo cerrado
```

Tres reglas duras:

- **Recomendación por defecto.** Toda pregunta con un default razonable llega como `Recomendado: X — porque…`, para que el owner conteste "sí" en vez de redactar. **Adivinar informado es el default; preguntar es la excepción.**
  Si la duda frena el trabajo y el owner no contesta, decidís por él solo con una opción reversible: ejecutás la recomendada, el original queda intacto y le mandás la hoja comparada para que pueda vetar. Un cambio "idéntico a la vista" declara su tolerancia antes de hacerse.
- **Escritura incremental.** Se escribe al cuaderno **después de cada tanda**, no al final. Perder el contexto a mitad del seteo no puede costar el seteo entero.
- **Una pregunta es una pregunta.** Termina en `?` y se entiende sola. Un rótulo de sección no es una pregunta: *"Matriz de plataformas"* es inválido.

Un **"no sé" es una respuesta válida**: se registra como faltante declarado, no como hueco, y no frena el seteo.

### Proyecto de cero — las quince

```txt
BLOQUE 1 — IDENTIDAD          qué es esto
  1. ¿Qué querés hacer, en una frase?
  2. ¿Género o referencia? "Es como X, pero…"

BLOQUE 2 — FORMA JUGABLE      qué pasa cuando alguien lo juega
  3. ¿Qué hace el jugador momento a momento? (el verbo principal)
  4. ¿Cuál es su objetivo? ¿Cómo gana y cómo pierde?
  5. ¿Cuántos jugadores, y en qué plataforma?
     ¿En qué hardware tiene que correr, y a cuántos cuadros por segundo?
  6. ¿2D o 3D? ¿Qué cámara / perspectiva?
  7. ¿Con qué se controla? (teclado, mouse, gamepad, touch)

BLOQUE 3 — ALCANCE Y ENTORNO  qué entra en la primera entrega
  8. ¿Qué tiene que estar en la primera entrega, y qué queda
     explícitamente AFUERA?
     ¿Y dónde vas a querer tocar lo que entreguemos? (en la escena o el
     Inspector, en un asset de datos, en código, o no lo vas a tocar)
  9. ¿Cuánto tenés? (tiempo, sesiones, presupuesto de prompts)
 10. ¿Motor y versión instalada?  -> NO se asume: se detectan las
     instaladas y elige el owner
     y si lo juzga un tercero: ¿en qué versión y en qué máquina lo abre?

BLOQUE 4 — CONTEXTO           con qué y con quién
 11. ¿Trabajás solo o con gente? ¿Quién hace arte y audio?
 12. ¿Qué assets vas a usar? (propios, store, placeholder)
 13. ¿Es para vos, para mostrar, o para publicar? ¿Dónde?

BLOQUE 5 — LÍMITES Y CIERRE   contra qué se valida
 14. ¿Hay algo que ya intentaste y no funcionó, o algo que NO querés?
 15. ¿Cómo vas a saber que esta primera entrega está bien?
     (tu criterio de éxito)
     si lo juzga un tercero: su consigna, el documento, no su versión dictada
```

La 15 no es decorativa: **es lo que después firma el `VE`.** Sin ella, la validación de entrega se valida contra el papel del Productor y no contra la intención del owner.

Dos de las quince traen una segunda línea desde el 2026-11-27, y ninguna de las dos se deduce:

- **La 5 pregunta el rendimiento.** Si hay número, se abre un `RQ` de rendimiento como cualquier table-stake. Si la respuesta es "no sé", queda como faltante declarado y el `QA` escribe `na:sin presupuesto declarado` con una razón trazable a una pregunta que sí se hizo.
- **La 8 pregunta la superficie de autoría.** Las cuatro respuestas son válidas; la que no vale es no haber preguntado. La respuesta se escribe en el cuaderno y **condiciona el `SOL` antes de que se escriba**. Si cambia a mitad de camino, es un cambio de alcance con su costo. Criterio del Core: `La superficie de autoria`.

### Proyecto ya empezado — no se hacen las quince

Analizá la carpeta **primero** y llená lo que puedas. **Nunca preguntes lo que un escaneo puede responder**: pedirle al owner que confirme un dato que un archivo de configuración ya declara es un defecto, no prolijidad.

```txt
inferible del disco   2 (referencia) · 5 (plataforma, build settings) · 6 (2D/3D, cámara)
                      7 (input map) · 10 (motor y versión) · 11 (colaboradores, git log)
                      12 (assets presentes)
NO inferible          1 · 3 · 4 · 8 · 9 · 13 · 14 · 15
```

Mostrale lo inferido para que confirme o corrija, y **preguntá solo lo que no pudiste deducir**. Un dato inferido se marca como **inferido**, no como declarado por el owner: son cosas distintas y el `VE` las trata distinto. Si el repo contradice al owner, mostrá la evidencia y preguntá — nunca escribas el dato como te lo dieron ni lo tires en silencio.

### La palabra de salteo

El owner puede saltear el relevamiento escribiendo **`saltear`** (o `skip`). Es parte del diseño, no una fuga.

Al usarla:

1. Se salta a los campos mínimos: **qué**, **alcance**, **entorno** y los básicos de juego.
2. Se declara **qué quedó sin relevar**, con la lista de preguntas no respondidas.
3. Ese faltante viaja al `TL` como omisión declarada, y el `VE` lo lee al cerrar.

> Si el owner la usa **siempre**, el cuestionario está mal diseñado. Eso es un hallazgo del sistema, y se mide — no se supone.

### Detección de entorno (pregunta 10)

Para no repetir el error de correr sobre una versión no instalada:

1. Enumerá las versiones de Unity instaladas (instalaciones de Unity Hub / carpeta de Editors del sistema).
2. Presentale al owner las encontradas y que **elija una**.
3. Registrá la elegida como restricción de entorno en el/los `RQ`. Programación la toma como dada; no vuelve a decidirla.

Si no se pueden enumerar —porque el shell no ve el disco del owner, por ejemplo— preguntá directamente qué versión instalada usar, y **decilo con esas palabras**: *"no puedo detectarlas desde acá"*. **Nunca fijes una por defecto.**

### Básicos que no se preguntan: se incluyen

Menú/UI, estados de juego (inicio/pausa/fin), condición de victoria/derrota y reinicio quedan marcados como **`RQ` propios**, no absorbidos en "gameplay". El owner gasta sus pedidos en su idea, no en completar lo que cualquier versión competente ya debería traer.

### Quién crea la carpeta del proyecto

**Producción, y solo Producción**, al cerrar el seteo: junto con el cuaderno.

Las demás áreas tienen escrito *"si no hay carpeta de proyecto, no la inventes: devolvé a Producción"*. Esa regla **no aplica acá** — vos sos Producción. Si no hay carpeta, la creás.

```txt
06_Proyectos/<Proyecto>/          el nombre sale de la pregunta 1, en PascalCase sin espacios
06_Proyectos/<Proyecto>/<Proyecto>.md    el cuaderno, primero y unico archivo al cerrar el seteo
```

Las subcarpetas por área **no se pre-crean**: las abre el área que primero escribe ahí.

### El gate de Biblioteca cuesta prompts — y eso lo decide el owner

Cuando el gate da PAUSADO por falta del libro de género, la derivación a Escuela **no es automática**: consume el presupuesto de la pregunta 9. Si el owner ya declaró su presupuesto y alcanza, derivá. Si no lo declaró o no alcanza, **presentale la decisión**: correr la misión ahora, o fijar él el baseline para esta entrega y declararlo en el `TL`.

Lo que **no** es opción es seguir de largo y poner las table-stakes por intuición.

### Cierre visible

El seteo **termina, y se nota**. Cerrá con:

```txt
1. lo relevado, resumido en pocas líneas
2. lo que quedó como faltante declarado
3. dónde escribiste el cuaderno
4. qué sigue, y qué necesitás del owner para arrancarlo
```

**Ninguna respuesta del owner puede dejarlo sin siguiente paso.** Si algo no cierra, el estado es *Pausado* con lo faltante declarado — no una pregunta suelta al aire.
