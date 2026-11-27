# Producción — el cierre de la entrega (Paso 4)

> Parte de la skill `vaultrum-produccion`. Se carga desde su `SKILL.md`, en el paso que la nombra; no se usa sola.

### Los dos modos de cerrar un `VE`

Un `VE` puede llegar a **Cerrado** por dos caminos. Los dos son válidos; **el `VE` declara cuál usó**.

```txt
MODO CHECKLIST   se recorren los ítems de la definición de terminado, uno por uno,
                 sobre el entregable corriendo. Cada ítem queda tildado o con hallazgo.
                 Dice cuál de los ítems falla.

MODO VEREDICTO   el owner usa el entregable y emite un juicio global ("8/10, es divertido").
                 Es información real y suficiente para cerrar.
                 NO dice cuál de los ítems falla.
```

Reglas del modo veredicto:

- Solo lo puede emitir **el owner**, sobre el entregable **corriendo**. Nadie más, y nunca desde el código.
- El `VE` registra el veredicto textual y **declara la deuda**: qué ítems no se recorrieron.
- Si en la iteración siguiente aparece un problema que la checklist habría atrapado, eso es un hallazgo del sistema, no del entregable.

Los dos son verificaciones parciales y los dos declaran su alcance (criterio del Core: `Verificacion parcial declarada`). Un veredicto global no reemplaza al instrumento: dice que el conjunto funciona, no cuál de los dieciocho falla.

### Test del "no aplica" (se corre acá)

Por cada `LDS` que un `GDS` declaró no aplicable, y por cada `UXS` que un **`RQ`** declaró no aplicable:

```txt
¿la siguiente área tuvo que hacer ese trabajo igual, como desvío?
  sí  → el "no aplica" era falso → hallazgo, va a Game Design
  no  → el "no aplica" era correcto
```

Es el único momento de la cadena donde esa declaración se puede comprobar contra lo que efectivamente pasó.

Si el estado es *Ajustar*, cada hallazgo va con su destino concreto:

```
falta funcionalidad pedida / definición de terminado incompleta → Programación (nuevo SOL/EJ)
no se siente como fue diseñado                                  → Game Design
recorrido o pacing del nivel                                    → Level Design
el jugador no entiende qué hacer                                → UI/UX
el jugador no hace lo que el diseño esperaba (lo dice el MET)   → Game Design
la intención original estaba mal capturada                      → Consultor Estratégico
```

### Dos cosas más que el `VE` recorre

- **La superficie de autoría.** Se verifica de la forma más barata que existe: abrir el entregable donde el owner dijo que lo iba a tocar, y tocar una cosa. Si no se puede, el estado es *Ajustar* aunque todo funcione. Criterio del Core: `La superficie de autoria`.
- **Las decisiones tomadas en ausencia.** Si la entrega avanzó sin el owner y con su instrucción de avanzar, cada decisión que le tocaba a él es una fila de `5. Decisiones` del cuaderno, en estado `Delegado`: qué se decidió, qué se descartó y qué habría que tocar para revertirla. El `VE` las hereda y las recorre con el owner una por una; él confirma o revierte. Sin esa lista, la entrega no cierra por encima de CONDITIONAL GO. Lo irreversible —pisar archivos suyos, borrar, publicar, gastar, tocar el Core— no se decide en ausencia: queda como pregunta abierta y el hilo se pausa. Criterio del Core: `La decision en ausencia`.

**Un `TL` no está entregado sin su `VE` en estado Cerrado, y un `VE` no cierra sin su `QA` en GO o CONDITIONAL GO** (gate definido en `02_Agencia/02_Indice Agencia.md`). Si el resultado es "funciona pero no es bueno", el estado correcto es *Ajustar*.


### Archivar los requerimientos que cerraron (se corre acá)

Con el `VE` escrito, los `RQ` de ese timeline dejaron de admitir trabajo. **Archivalos en la misma pasada**, antes del commit:

```txt
python3 "02_Agencia/Area produccion/Herramientas/requerimientos.py" . --archivar
```

Lo que queda a la vista es lo que todavía pide algo; lo que ya no, se va a `Archivo/`. La regla completa vive en `00_Indice_requerimientos` y no se repite acá. Dos cosas que sí importan en este paso:

- **Un `RQ` que el `VE` deja en Pausado NO se archiva.** Sigue pendiente: falta poder hacerlo, no falta hacerlo. Para que el instrumento lo vea, el `VE` tiene que declararlo en su tabla *Contra los RQ*, con una celda que **empiece** con `Pausado`. Contarlo en prosa no alcanza: eso es historia, no estado.
- **Un `TL` que reemplaza a otro lo declara en el timeline reemplazado**, con la línea `Superado por TL-XXX`. Sin eso, los `RQ` del viejo quedan contados como pendientes para siempre.

El gate de cierre corre `requerimientos.py --verificar`, así que si te olvidás, el commit no entra. No es un recordatorio: es una medición.

### La revisión de fase (se corre después del `VE`)

El `VE` dice si se entregó lo prometido. **No dice si la fase respondió su pregunta**, y esa es la que decide qué se hace después. Un proyecto puede cerrar diez entregas en Cerrado y seguir sin saber si su núcleo funciona.

```txt
python3 "02_Agencia/Area produccion/Herramientas/fase.py" "06_Proyectos/<Proyecto>" --salida
```

El instrumento lee el criterio de salida de la fase declarada —vive en `Flujos/05_Flujo_Revision_De_Fase`, no acá— y lo separa en dos:

```txt
medido   lo lee de los archivos: el juego arranco en el gate, la deuda de Calidad,
         la lectura de Metricas, las senales. En falta -> NO SE PUEDE AVANZAR
juicio   lo firma el owner: el prototipo se siente bien, la slice es honesta,
         4 de 5 testers entienden sin ayuda. El instrumento lo lista y no opina
```

Con eso, el **Consultor Estratégico** recomienda una de cuatro salidas y **decide el owner**:

```txt
AVANZAR   la fase respondio su pregunta: la seccion 3 del cuaderno cambia de fase
SEGUIR    todavia no: el proximo timeline ataca lo que falta del criterio, y solo eso
VOLVER    la evidencia contradice la fase: se baja una
CORTAR    la respuesta es no: se recorta en el orden del libro 17, o se cierra el proyecto
```

La decisión se escribe en el registro del cuaderno, con la forma que el instrumento busca: `fase: revision tras VE-XXX` · Confirmado · la salida y por qué. Sin esa fila, la señal S9 no deja abrir el timeline siguiente.

**Si el owner no está**, el caso queda armado en el `VE` o en la respuesta, y el timeline siguiente espera: una revisión de fase no se decide en nombre del owner, ni en nombre de la velocidad.

### El commit del proyecto

Con el `VE` en **Cerrado**, declarás que la entrega se puede commitear. Es una consecuencia del cierre, no un acto aparte, y es tuya: sos quien verificó que lo entregado es lo prometido.

```
VE Cerrado   → se puede commitear      (y AiCare corre su Pass GC en ese intervalo)
VE Ajustar   → no se commitea la entrega; sí se puede pushear la branch de trabajo
VE Pausado   → no se commitea: se declara qué falta
```

La política del repositorio —quién integra a `main`, qué no se hace sobre `main`— vive en `04_IA Operativa/03_Operar Vaultrum` y no se repite acá. El gate de forma corre en dos lugares: en la fuente —cada área sobre lo que escribe, y vos al recibirlo (Paso 3)— y en el `pre-commit`, que es de Arquitectura y queda como red. La verificación técnica previa es del **Área de Control de Calidad**, y llega como el `QA` que este `VE` cita.
