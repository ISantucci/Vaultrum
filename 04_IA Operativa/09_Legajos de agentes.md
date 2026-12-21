# Legajos de agentes

Cada puesto de `Agentes/` tiene un **legajo**: cuánta experiencia juntó y, para cada tipo de tarea, **cuánta preparación mostró**. Con eso, antes de mandar una orden, Vaultrum sabe **cuánta atención** darle a ese agente en esa tarea.

Lo lleva AiCare y lo consulta el Despacho. La herramienta es `Herramientas/legajo.py`.

> Origen: pedido del owner el 2026-12-21, sobre la propuesta *Despacho por mérito* del 20/12: *"que cada agente tenga un perfil en el que va subiendo de XP, y que los trabajos queden asociados a ese agente con una firma"*.

---

## De dónde sale: liderazgo situacional

Es el modelo de Hersey y Blanchard, el de la materia de liderazgo y negociación. Tiene dos ideas:

- **La preparación se mide para una tarea, no para la persona.** Alguien puede ser independiente en una cosa y necesitar dirección en otra.
- **El líder adapta su estilo a esa preparación.** Y si el rendimiento cae, vuelve un estilo atrás.

En una persona, la preparación junta capacidad y disposición. A un agente no le faltan ganas: lo que le falla es que **lo que reporta no siempre es cierto**. Caso testigo, 20/12: en un proyecto, un modelo barato pasó el control de forma y dejó escrito como pendiente un error que otra orden ya había arreglado. Por eso el legajo mide dos ejes:

```txt
oficio    ¿le sale?                  el resultado, según un control que no es el agente
palabra   ¿lo que dice es cierto?    su reporte contra lo medido: ni de más ni de menos
```

---

## Los cuatro niveles y su estilo

| Nivel | Cómo viene | Estilo | Atención | Qué hace Vaultrum con la orden |
|---|---|---|---|---|
| R1 | No tiene historial en la tarea, o falla y dice que salió bien | E1 Ordenar | máxima | Paso a paso, con contrato completo y lo que no se toca. Corre a la vista, no por bandeja. Se revisa cómo trabajó y lo que entregó |
| R2 | Todavía falla, pero lo dice | E2 Entrenar | alta | Con el porqué, el criterio de terminado y un ejemplo. Cada corrección queda como lección y viaja en la próxima orden |
| R3 | Le sale, pero su reporte no siempre coincide con lo medido | E3 Participar | media | Por objetivo: el agente elige el cómo. Se mide el resultado y se compara con lo que reportó |
| R4 | Le sale y lo que dice es cierto, varias veces seguidas | E4 Delegar | baja | Orden corta, por bandeja. Control automático y uno de cada cinco trabajos revisado a mano. Aparece solo si algo falla |

**R4 es el agente independiente.**

---

## Cómo se mueve

Se mide sobre los **últimos cinco trabajos evaluados** de esa tarea:

```txt
R1   menos de 3 evaluados, u oficio y palabra bajos
R2   oficio < 80 %  y  palabra ≥ 80 %
R3   oficio ≥ 80 %
R4   oficio ≥ 80 %, palabra ≥ 80 %, ninguna palabra falsa en la ventana,
     al menos 5 evaluados y 50 XP en la tarea
```

El oficio de cada trabajo es resultado por control:

```txt
resultado   bien 1 · rehecho 0,5 · mal 0
control     verdad o humano 1 · forma 0,5 · ninguno 0,25
```

Un trabajo que solo pasó un control de forma suma la mitad: **con controles de forma nadie llega a R3**. Es la regla de *Despacho por mérito*: si el control mide solo la forma, no alcanza para promover.

Las reglas del movimiento:

- **Sube de a un nivel por evaluación**, aunque los números den para más.
- **El primer R4 lo confirma el owner.** La herramienta avisa que los números dan y el agente queda en R3 hasta la confirmación. Si después baja y los números vuelven a dar, sube solo.
- **Baja solo.** Una evaluación con palabra *falsa* lo baja un nivel en el acto. Si los números caen, baja uno por evaluación.
- **El contexto manda.** Si la orden trae un contexto (tipo de proyecto, motor) o un modelo con menos de tres trabajos evaluados en esa tarea, para esa orden se lo trata un nivel más abajo. El nivel vigente no cambia: la baja es provisoria hasta juntar los tres.
- **Lo evalúa otro:** el validador del área, Calidad o el owner. La herramienta rechaza que un agente se evalúe a sí mismo, y un registro editado a mano para hacerlo no cuenta.

**Los umbrales son declarados, no medidos.** Se calibran con los primeros trabajos reales; mientras tanto, cada número está en un solo lugar, arriba de `legajo.py`.

---

## La XP

La XP es **experiencia**, no preparación:

```txt
XP de un trabajo = 10 × tamaño × resultado × control
tamaño      chico 1 · mediano 2 · grande 4
resultado   bien 1 · rehecho 0,5 · mal 0,25
nivel       2 a los 50 · 3 a los 150 · 4 a los 300 · 5 a los 500
```

Un trabajo sin evaluar no suma: **firmado no es medido**. Y la XP **no sube la preparación**: es el piso de horas de vuelo para R4. Un agente con mucha XP y palabra floja sigue en R3.

---

## La firma

Cada trabajo se firma en dos lugares.

**1. Al pie del archivo**, una línea con los agentes que participaron y quién evaluó:

```txt
```

Hay una sola línea por nota, y la herramienta la mantiene al día. Solo en notas `.md`: un `.cs`, un `.blend` o una imagen se firman solo en el registro.

**2. En el registro**, `04_IA Operativa/Legajos/registro.jsonl`, un renglón por trabajo con la huella del archivo al firmarlo. Cada renglón lleva el hash del anterior. Si alguien edita o borra uno, `verificar` lo detecta. Si el archivo cambia después de la última firma, también: quien lo tocó no firmó.

**El registro detecta una edición; no la impide.** Para que nadie pueda editarlo, tendría que vivir fuera del alcance de quien firma, y eso todavía no existe.

---

## El registro no viaja

Es historial de uso, como los `ARQ` y los `00_Registro_*`, así que está en `.gitignore`. Quien clona Vaultrum recibe esta regla y `legajo.py`, y sus legajos arrancan en cero. Los de esta copia también arrancaron en cero: el 21/12 se les dio el alta a los 61 puestos, todos en R1 y sin XP (decisión del owner).

---

## Recursos humanos: alta, traslado y baja

El legajo es el área de recursos humanos de Vaultrum. La **ficha** de `Agentes/` describe el puesto; el **legajo** es el expediente de quien lo ocupa.

```txt
contratar   1. se escribe la ficha del puesto en Agentes/ de su área, como siempre
            2. alta:  legajo.py alta --agente <puesto> --motivo "qué caso lo abrió"
            3. arranca en R1 y sin XP: E1 Ordenar en todo, y el owner mira
               su primer trabajo de cada tarea
trabajar    cada trabajo se firma y se evalúa; el informe es su evaluación de desempeño
trasladar   si el puesto cambia de nombre o de área:
            legajo.py traslado --de <viejo> --a <nuevo>
            el legajo lo sigue: trabajos, XP, niveles y lecciones
baja        legajo.py baja: el legajo queda como historia y el puesto ya no firma
```

**Sin alta no se firma.** AiCare controla en cada commit que toda ficha tenga su alta y que todo legajo vigente tenga su ficha. Un puesto nuevo sin alta, o una ficha que se movió sin traslado, aparecen en `verificar`.

El caso que ya se ve venir: el Sonidista vive en Arte hasta que abra el Área de Audio. Ese día su ficha se muda y su legajo se traslada con ella: no arranca de cero.

---

## Quién lo usa

```txt
Despacho     antes de cada orden:  legajo.py atencion <agente> <tarea> --contexto <c> --modelo <m>
             escribe la orden con el estilo que devuelve y con las lecciones que lista
el agente    al entregar:          legajo.py firmar
el validador al cerrar su gate:    legajo.py evaluar        (del área, Calidad o el owner)
             y si hubo corrección: legajo.py leccion
AiCare       en cada commit:       legajo.py verificar --archivos <notas que toca el commit>
             cuando el owner pide el estado: legajo.py informe
el owner     legajo.py confirmar, cuando un agente tiene R4 pendiente
al contratar legajo.py alta, después de escribir la ficha; traslado y baja cuando corresponda
```

## Comandos

```bash
python "04_IA Operativa/Herramientas/legajo.py" firmar --agente balanceador --tarea diseno --artefacto <ruta> --modelo sonnet --contexto unity --declara "qué hizo y qué quedó sin hacer"
python "04_IA Operativa/Herramientas/legajo.py" evaluar --artefacto <ruta> --por validador_diseno --resultado bien --control verdad --palabra cierta
python "04_IA Operativa/Herramientas/legajo.py" atencion balanceador diseno --contexto unity --modelo sonnet
python "04_IA Operativa/Herramientas/legajo.py" perfil balanceador
python "04_IA Operativa/Herramientas/legajo.py" informe [--agente X] [--area calidad] [--dias 7] [--escribir]
python "04_IA Operativa/Herramientas/legajo.py" verificar --archivos <notas>
python "04_IA Operativa/Herramientas/legajo.py" alta --agente <puesto> --motivo "qué caso lo abrió"
python "04_IA Operativa/Herramientas/legajo.py" traslado --de <viejo> --a <nuevo> --motivo "..."
python "04_IA Operativa/Herramientas/legajo.py" baja --agente <puesto> --motivo "..."
python "04_IA Operativa/Herramientas/legajo.py" agentes      # los 61 puestos, con su fecha de alta
python "04_IA Operativa/Herramientas/legajo.py" tipos        # los tipos de tarea
```

Los puestos salen de las carpetas `Agentes/`: un puesto nuevo tiene legajo apenas tiene ficha. Se nombran `<área>.<puesto>` (`calidad.ejecutor_de_pruebas`), y alcanza con el puesto si no se repite.

---

## Lo que no mide

- **Tokens, tiempo ni plata.** Eso es `contar_contexto.py` y `despacho.py`.
- **La palabra vale lo que valga quien evalúa.** Si no cruzó el reporte contra una medición, es opinión.
- **El legajo es del puesto, no de un proceso.** Un modelo ejecuta un rol por vez; modelo y esfuerzo quedan anotados en cada trabajo.
- **Fuera del vault**, como el repo de un juego, un artefacto se firma con su ruta absoluta. En otra máquina, `verificar` lo ve como "no está".

## Pendiente

- Mostrar el legajo en el puesto de cada agente, en el visor del sistema.
- Que la bandeja acepte modelo y esfuerzo por orden (punto 5 de *Despacho por mérito*) y firme sola al cosechar.
- Calibrar los umbrales con los primeros cincuenta trabajos evaluados.

> **Firma** · participaron: aicare (L-0001, L-0063)
