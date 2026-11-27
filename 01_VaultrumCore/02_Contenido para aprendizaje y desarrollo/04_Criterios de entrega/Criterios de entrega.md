## Proposito

Esta seccion reune los criterios que responden una sola pregunta:

```txt
Cuando algo esta terminado?
```

No es una seccion de tecnica. Es la seccion que define **que se le puede exigir a una entrega** antes de darla por hecha, y que vocabulario usar cuando la respuesta no es un si o un no limpio.

Existe porque el resto del Core sabe construir bien y no sabia declarar terminado. SOLID, patrones, optimizacion, estructuras, algoritmos y managers responden *como se construye*. Ninguno responde *cuanto alcanza*.

---

## Por que existe esta seccion

Los criterios de abajo no se inventaron: salieron de entregas reales.

El ciclo `TL-002 → TL-003` del primer proyecto que corrió la cadena produjo tres aprendizajes que no entraban en ninguna seccion existente:

```txt
la entrega estaba completa en maquinaria y vacia en experiencia
la verificacion era binaria: o gate cerrado o nada
la cadena fallaba en los bordes, no en el medio
```

Los tres son criterios de entrega. Ninguno es de optimizacion, de arquitectura ni de diseno. Por eso la seccion.

El cuarto —`Alcance del instrumento`— llego despues y por otra via: no de una entrega de proyecto, sino de dos pasadas sobre las herramientas del propio vault. Confirma la regla de esta seccion en vez de romperla: tambien salio de algo que paso, no de algo que sonaba razonable.

Los tres siguientes entraron el 2026-08-28, de una pasada de cierre sobre el sistema. Los tres traen la evidencia que esta seccion exige —tres apariciones en dominios distintos cada uno— y ninguno sale de una intuicion:

```txt
Direccion de falla de un guardrail   tres instrumentos rotos hacia el mismo lado
La superficie del ejecutor           cuatro superficies, la spec correcta en las cuatro
Conocimiento cargado o archivado     un libro y una seccion entera del Core sin consumidor
```

Los siete siguientes entraron el 2026-11-27, aprobados uno por uno por el maintainer. Dos vienen de ordenar el propio vault —`Posicion de un area en la cadena` y `La contencion se enlaza y la cadena se nombra`— y cinco de una serie de tres entregas de un mismo proyecto, corridas en parte sin el owner y con trabajo repartido en paralelo:

```txt
La superficie de autoria            una entrega entera rehecha sin cambiar una regla
La fidelidad del sustituto          tres sustitutos, los tres con su distancia escrita
La fuente unica y el identificador  un archivo, cinco derivados, regenerar sin romper
La decision en ausencia             una entrega decidida de noche y heredada punto por punto
El contrato antes del reparto       cinco frentes en paralelo, uno con el contrato vago
```

Es tambien la unica parte del Core que nacio del uso del propio sistema y no de bibliografia externa. Eso la hace la mas fragil y la que mas evidencia necesita antes de crecer: una nota entra aca cuando una entrega real la produjo, no cuando suena razonable.

---

## Alcance

Estos criterios aplican a **cualquier entregable**, no solo a videojuegos.

Un juego, una herramienta, un script, un documento o un sistema comparten la misma estructura de problema: alguien pidio algo, alguien lo construyo, y hay que decidir si esta hecho. Lo que cambia por dominio es *que* cuenta como baseline de experiencia — no la regla de que tiene que haber uno.

Donde un criterio sea especifico de videojuegos, lo dice.

---

## [[Baseline de entregable]]

> **Completo en experiencia, minimo en maquinaria.**

El criterio central. Define que trae una entrega sin que haya que pedirlo, y que no trae aunque se pueda.

Responde:

- que son las *table-stakes* de un tipo de entregable;
- por que entregar lo minimo funcional no es entregar lo minimo satisfactorio;
- por que una decision tecnica sin requerimiento detras es alcance no pedido;
- como se prueba cada una de las dos mitades.

Usar esta nota cuando haya que decidir **que entra** en una entrega, antes de construir.

---

## [[Verificacion parcial declarada]]

Entre *"no se verifico nada"* y *"se probo en el entorno real"* hay terreno util, y hasta ahora no tenia nombre.

Responde:

- como se declara una verificacion que cubre algo y no todo;
- por que una verificacion sin alcance declarado se lee como cierre;
- por que un juicio global tampoco reemplaza al instrumento.

Usar esta nota cuando **no se pueda verificar en el entorno de destino** y haya que declarar lo que si se sabe.

---

## [[Gates verificables]]

> **Un gate que no se puede verificar mecanicamente no es un gate: es una intencion.**

Responde:

- por que las cadenas de trabajo fallan en los bordes y no en el medio;
- que diferencia un criterio escrito de un paso ejecutable;
- como convertir el segundo en el primero;
- y la otra mitad, agregada el 2026-09-07 desde el Area de Arte: **el gate que existe, corre, y una inspeccion humana confiada lo saltea igual porque la pieza se ve bien.** Cuatro defectos reales pasaron una inspeccion visual perfecta.

Usar esta nota al **disenar o revisar un flujo de trabajo**, propio o de la Agencia.

---

## [[Alcance del instrumento]]

> **Una ley que el instrumento no mide no esta vigente: esta escrita.**

El criterio hermano de `Gates verificables`, por el lado de la herramienta. Aquel dice que un gate sin comprobacion mecanica es una intencion; este dice que un gate mecanico que corre y devuelve cero tampoco alcanza si mide de menos, reconoce las excepciones por su rotulo, o mide un artefacto que no es el que se entrega.

Responde:

- por que un gate en verde puede estar declarando cumplida una regla que nadie prueba;
- por que una excepcion implementada por su nombre es la puerta de lo que la ley prohibe;
- por que un veredicto cierto sobre el artefacto equivocado no sirve;
- que diferencia hay entre declarar una decision y declarar un defecto.

Usar esta nota cuando haya que **escribir o revisar un gate**, no cuando haya que decidir el alcance de una entrega.

---

## [[Direccion de falla de un guardrail]]

> **Todo guardrail tiene una direccion de falla, y hay que elegirla al escribirlo.**

`Alcance del instrumento` pregunta si la medicion cubre la regla. Esta pregunta de que lado cae el instrumento **cuando se equivoca**, que es una asimetria y no una cobertura.

Responde:

- por que un instrumento que falla hacia *segui* es peor que no tenerlo;
- como se calcula cual de los dos errores es el caro;
- por que *"no encontre nada"* y *"no se"* no son la misma respuesta.

Usar esta nota al **escribir un chequeo que le da permiso a alguien** para hacer o no hacer trabajo.

---

## [[La superficie del ejecutor]]

> **Una spec cerrada dice que hacer. Falta la linea que dice donde tiene que poder correr.**

Responde:

- por que una spec completa igual falla cuando la ejecuta otro;
- que se comprueba antes de delegar, y con que prueba barata;
- por que un fallo mencionado al final se lee como color y no frena nada.

Usar esta nota antes de **delegar algo que produce un artefacto** a un ejecutor que no es uno mismo.

---

## [[Conocimiento cargado o archivado]]

> **Un cuerpo de conocimiento que ningun consumidor nombra no esta cargado: esta archivado.**

Responde:

- por que el inventario no mide cobertura y la lista de consulta si;
- como se detecta un area trabajando sin su propio material;
- por que buscar antes de encargar estudio es el ahorro mas grande y el mas olvidado.

Usar esta nota al **escribir conocimiento nuevo, armar la lista de consulta de un rol, o encargar una mision de estudio**.

---

## [[El instrumento en el extremo de su rango]]

> **Un instrumento probado en el medio de su rango no está probado.**

El cuarto criterio sobre instrumentos, y el que pregunta por **dónde deja de valer**. Los otros tres miran la medición; éste mira contra qué se probó la herramienta que la produce.

Responde:

- por qué el modo de falla no es que el instrumento se rompa, sino que siga contestando;
- por qué probar con los casos que hay es probar con los casos que se parecen;
- cómo se fabrica el caso extremo en vez de esperarlo;
- por qué un instrumento que sólo corre dentro de su entorno no se puede probar en ninguna punta — y por qué eso vuelve a la inversión de dependencias una condición de verificación y no una preferencia de diseño.

Usar esta nota al **escribir o revisar cualquier instrumento**, y al leer un veredicto que sorprende.

---

## [[La declaracion y su sujeto]]

> **Una declaracion sobre algo nombra ese algo, no donde esta guardado.**

El tercer criterio sobre instrumentos, y el unico que no mira la medicion sino **de que habla**. `Alcance del instrumento` pregunta si la medicion cubre la regla; `Direccion de falla` pregunta de que lado cae cuando se equivoca; este pregunta si el sujeto del que habla sigue siendo el que era.

Responde:

- por que una excepcion o un manifiesto atados a una ruta se rompen en silencio cuando el archivo se mueve;
- por que el sintoma de esa rotura es indistinguible de deuda nueva, y por eso es caro;
- por que la identidad reduce la rotura pero solo el aviso la convierte en decision;
- que hacer cuando una identidad corresponde a mas de un sujeto.

Usar esta nota al **escribir cualquier mecanismo que lea declaraciones sobre artefactos**, y al mover, archivar o renombrar algo de lo que otras cosas hablan.

---

## [[Posicion de un area en la cadena]]

> **Un área que solo puede entrar después de que otra cerró está condenada a acomodar, no a decidir.**

El criterio que le exige algo a un **área** y no a una entrega. Extiende `Gates verificables` del cierre a la posición.

Responde:

- cómo se nota que un área está mal ubicada en el tiempo;
- por qué adelantarla sin instrumento solo adelanta la discusión;
- qué tres cosas declara el charter de un área completa.

Usar esta nota al **definir un área nueva o revisar una existente**.

---

## [[La contencion se enlaza y la cadena se nombra]]

> **Un link es la respuesta a "¿de quién cuelga esto?", nunca a "¿de dónde salió?".**

Responde:

- por qué la cadena de insumos no entra en un árbol en ninguna dirección;
- quién de los dos enlaza: el que sabe primero;
- cuándo un índice es un escalón y cuándo un descanso.

Usar esta nota al **emplazar cualquier estructura donde conviven una jerarquía y un flujo**.

---

## [[La superficie de autoria]]

> **Una entrega se define también por dónde el que la recibe va a poder meter la mano.**

Hermana de `La superficie del ejecutor`: aquella mira al que construye, ésta al que recibe.

Responde:

- por qué dos entregas con el mismo contenido y otra forma no son la misma entrega;
- qué pregunta fija se hace antes del primer requerimiento;
- cómo la verifica la validación de entrega: tocando una cosa.

Usar esta nota en el **relevamiento, antes de escribir el primer requerimiento**.

---

## [[La fidelidad del sustituto]]

> **Un sustituto que miente es peor que no tenerlo.**

La pregunta anterior a los criterios sobre instrumentos: contra qué se mide cuando el original no está.

Responde:

- por qué el sustituto se construye antes del volumen y no para certificarlo;
- por qué un stub que "ayuda" mintiendo una firma no sirve, y por qué un simulador necesita dos varas;
- qué dos líneas acompañan siempre a un resultado medido contra un sustituto.

Usar esta nota cuando **algo ocupe el lugar del original en una medición**: stub, mock, simulador, dato de memoria.

---

## [[La fuente unica y el identificador derivado]]

> **Un dato que necesita existir en dos formatos se escribe una vez y se genera N veces.**

Responde:

- cómo se distingue la fuente de sus derivados;
- por qué un generador con identificadores al azar sirve una sola vez;
- cuál es la prueba de una línea: regenerar y ver el diff vacío.

Usar esta nota cuando **el mismo dato tenga que vivir en dos o más formatos**, en código o en documentación.

---

## [[La decision en ausencia]]

> **En ausencia de quien decide no se frena ni se pregunta al vacío: se decide lo recomendado, se declara, y el que vuelve aprueba o revierte punto por punto.**

Responde:

- las cuatro partes que lo vuelven un procedimiento y no una actitud;
- qué no se decide nunca en ausencia: lo irreversible;
- por qué la lista de decisiones es insumo de la validación y no su reemplazo.

Usar esta nota cuando **el trabajo avance sin el que decide, con instrucción explícita de avanzar**.

---

## [[El contrato antes del reparto]]

> **Antes de repartir trabajo entre ejecutores se firma el contrato: nombres, firmas, esquema y restricciones.**

La tercera pregunta de la delegación, junto a `La superficie del ejecutor` (¿puede?) y `La decision en ausencia` (¿quién decide?).

Responde:

- qué se firma: la superficie por donde las piezas se van a tocar;
- por qué lo secuencial de una cadena es el gate y no la producción;
- qué cuatro campos alcanzan.

Usar esta nota antes de **repartir trabajo entre más de un ejecutor**.

---

## Como se relacionan

Los tres cubren momentos distintos de la misma entrega:

```txt
antes de construir    → Baseline de entregable            (que tiene que traer)
durante               → Verificacion parcial              (que sabemos hasta ahora)
al disenar el flujo   → Gates verificables                (como se comprueba sin criterio subjetivo)
al escribir el gate   → Alcance del instrumento           (si la comprobacion prueba lo que dice)
                      → Direccion de falla de un guardrail (de que lado cae cuando se equivoca)
                      → El instrumento en el extremo       (donde deja de valer la medicion)
                      → La declaracion y su sujeto         (sobre que cosa habla, y si sigue ahi)
antes de delegar      → La superficie del ejecutor        (si el otro puede, no si sabe)
antes de escribir     → Conocimiento cargado o archivado  (si lo escrito le va a llegar a alguien)
en el relevamiento    → La superficie de autoria           (donde va a tocar el que recibe)
al medir sin original → La fidelidad del sustituto         (contra que se mide, y que tan lejos esta)
al generar            → La fuente unica y el identificador (un dato, una fuente, regenerable)
antes de repartir     → El contrato antes del reparto      (por donde se tocan las piezas)
sin el que decide     → La decision en ausencia            (que se decide, que se declara, que espera)
al disenar un area    → Posicion de un area en la cadena   (cuando entra y con que prueba)
al ubicar una nota    → La contencion se enlaza y la cadena se nombra
```

El primero define la vara. El segundo define como se habla de una medicion incompleta. El tercero define como se comprueba sin depender del juicio de quien mira. El cuarto cierra el circulo: comprueba la comprobacion.

`Gates verificables` y `Alcance del instrumento` son el mismo criterio en dos tiempos: aquel se pregunta si la regla **puede** medirse; este, si la medicion que existe **la mide de verdad**, y sobre que cosa. `Direccion de falla de un guardrail` agrega el tercer tiempo, que es el unico que sigue valiendo cuando la medicion es correcta: **de que lado se rompe.**

Los dos ultimos cubren los bordes de la entrega en vez de su medio. `La superficie del ejecutor` mira hacia adelante —quien va a hacer esto, ¿puede?— y `Conocimiento cargado o archivado` hacia atras —lo que hace falta para hacerlo bien, ¿le llega a alguien?

---

## Relacion con la Agencia

La Agencia **aplica** estos criterios; no los define.

```txt
Baseline de entregable    → Produccion (RQ) y Game Design (GDS)
Verificacion parcial      → Programacion (EJ), Control de Calidad (QA) y Produccion (VE)
Gates verificables        → toda skill que declare un paso obligatorio
Alcance del instrumento   → Arquitectura, Conocimiento, UI/UX y Control de Calidad
                            (las cuatro areas que miden con herramienta propia)
La declaracion y su sujeto → las mismas, mas Produccion: los cuatro instrumentos
                            que leen excepciones o manifiestos
El instrumento en el extremo → toda area con herramienta propia, y el Area de
                            Arte, de donde salio (RA-008)
Direccion de falla        → las mismas cuatro, mas la Escuela (su dedup autoriza misiones)
La superficie del ejecutor → Programacion (el SOL y su Contrato de ejecucion) y la capa
                            de Despacho, que es la que reparte entre ejecutores
Conocimiento cargado      → Escuela y Conocimiento, y toda skill que declare de que lee
La superficie de autoria  → Produccion (relevamiento y VE) y Programacion (el SOL)
La fidelidad del sustituto → Control de Calidad y Programacion
La fuente unica           → Level Design y Programacion (los generadores), Arquitectura
                            y Conocimiento (que el vault no se repita)
El contrato antes del reparto → Programacion y la capa de Despacho; el indice de la Agencia
La decision en ausencia   → Produccion (el cuaderno y el VE) y la IA Operativa
Posicion de un area       → Arquitectura, al definir o revisar un area
La contencion y la cadena → Arquitectura (emplazamiento) y toda area que escribe salidas
```

Si una skill y esta seccion divergen, la seccion es la fuente de criterio y la skill es el procedimiento. Se corrige la skill.

---

## Regla de esta seccion

Un criterio entra aca cuando cumple las tres:

```txt
salio de una entrega real, no de una intuicion
se puede aplicar fuera del proyecto que lo produjo
se puede comprobar sin depender de quien lo mira
```

Si falla la tercera, todavia no es un criterio. Es una buena idea.
