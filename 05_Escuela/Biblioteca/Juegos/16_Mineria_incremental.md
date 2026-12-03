---
tipo: juego
genero: Incremental
subtipo: Minería incremental (bloques con vida y valor, profundidad por capas, herramienta y rendimiento: de Clicker Heroes y Motherload a Mining Simulator, Idle Miner Tycoon y Forager)
estado: En la Biblioteca
mision: EST-032_Mision_Mineria_incremental
cruza: 14_Incremental_clicker, 15_Idle_arcade_3D, 07_Economia_y_balance, 08_Progresion_y_recompensa, 02_Game_feel
---

# Libro 16 — Minería incremental

> Género: incremental de minería. El jugador golpea bloques con vida y valor, cobra al romperlos, mejora cuánto daña y cuánto rinde, y baja a capas donde el bloque aguanta más y paga mucho más.
> Lo **general del incremental** (costo r^n contra producción lineal, hitos, prestigio, offline) vive en `14_Incremental_clicker` y acá no se repite; la variante con personaje que camina es `15_Idle_arcade_3D`. Acá va lo **específico de minar**: la vida del bloque, las dos palancas, la profundidad y los topes.
> **IP:** conceptos destilados + cita. Nunca texto verbatim con copyright.

---

## Índice del libro

- Loop de experiencia
- Table-stakes
- Las dos palancas: romper y rendir
- Profundidad, muros y topes
- Juice / game feel
- Baseline de parámetros
- Antipatrones
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

En un clicker puro el toque produce un número. En la minería el toque **le saca vida a algo** y el número aparece al romperlo. Clicker Heroes ya era así: el oro sale de matar un monstruo con vida y está atado a ella (Clicker Heroes Wiki, *Monsters*). El verbo propio del género es **ajustar cuántos golpes pide cada bloque contra cuánto paga**.

```txt
LOOP DE GOLPE   (segundos)   golpear -> baja la vida -> el bloque se rompe -> paga al romperse
                             -> número y sonido -> el nodo vuelve
LOOP DE MEJORA  (minutos)    monedas -> línea de ROMPER (menos golpes por bloque)
                             o línea de RENDIR (más pago por bloque) -> el próximo bloque cambia
LOOP DE CAPA    (decenas de  el bloque cae de un golpe y paga poco -> bajar -> más vida y más
                minutos)     valor por punto de vida -> el daño vuelve a importar
LOOP DE TOPE    (horas)      el productor pasivo llega a su tope -> otro sistema (habilidades,
                             nivel) lo sube -> el pasivo crece sin pasar por encima del minado
```

**Dónde vive la tensión:** en cada compra (¿rompo más rápido o cobro más?) y en cuándo bajar. El género se rompe cuando el bloque cae de un golpe y no hay decisión, o cuando lo pasivo vale más que minar.

---

## Table-stakes

Lo que una minería incremental **no puede no tener**; cada fila se verifica jugando.

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| 1 | **Bloque con vida y pago propios**: la vida se ve (barra o grietas) y el pago llega una sola vez, al romperse | Clicker Heroes da la misma vida a todos los monstruos de una zona y ata el oro a ella (Wiki, *Monsters*) |
| 2 | **Dos líneas de mejora, una de romper y otra de rendir**; cada compra cambia un número visible (golpes o pago por bloque) | Mining Simulator separa poder y velocidad; Forager, rendimiento y daño (Wikis). Que el efecto se lea es inferencia propia |
| 3 | **Capas o tiers**: el siguiente tiene más vida y más valor, y siempre hay uno a la vista | Idle Miner Tycoon: el pozo nuevo rinde recursos más valiosos (BlueStacks); Motherload: la profundidad sube el valor |
| 4 | **Muro de vida con salida**: si el daño no alcanza, se ve qué pide el tier y qué compra lo resuelve | Clicker Heroes: jefe con reloj cada 5 zonas (Wiki, *Zones*); Pecorella, *Math of Idle* III |
| 5 | **Herramienta con tier que abre minerales**: el mineral aún no rompible se ve bloqueado y dice qué pide | Mining Simulator: los minerales piden herramienta además de valor (Wiki, *Lava World*) |
| 6 | **Mineral raro con pago visiblemente mayor** al común | Clicker Heroes: cofre de 1 % que paga ×10; Motherload: los raros pagan al instante |
| 7 | **Los nodos rotos vuelven** con regla escrita (tiempo o ciclo) | Forager: las canteras rellenan la isla (TrueAchievements; parcial) |
| 8 | **Todo productor pasivo tiene un tope** que sube otro sistema | Clicker Heroes (Chronos, Dora, Sen-Akhan); Cookie Clicker (nivel del edificio) |
| 9 | **Puntos de habilidad por nivel**, con habilidades que atacan un cuello de botella concreto | Forager: un punto por nivel, 64 habilidades en cuatro árboles (GamerWalkthroughs, SegmentNext) |
| 10 | **La experiencia sale de jugar**, con barra que muestra lo que falta | Forager: vender da monedas y XP (TrueAchievements); el "casi llego" empuja (Indiecator, impresión) |
| 11 | **Primeros minutos a mano**: la primera producción pasiva llega después de la primera mejora de minado y rinde menos que minar | Idle Miner Tycoon no es idle al principio (BlueStacks); Forager da enseguida trampas de pesca (guías). "Rinde menos": hipótesis |

---

## Las dos palancas: romper y rendir

Un bloque tiene **vida** y **pago**, y el jugador mejora cada uno por separado. Cómo lo resuelven los juegos:

- **Clicker Heroes** (Wiki, *Monsters*, *Formulas*, *Zones*). El daño del héroe es lineal en su nivel hasta el 200 y después salta ×4 cada 25 niveles; el oro por monstruo se multiplica ×1,6 por zona hasta la 140 y ×1,15 después; la vida crece ×1,145 por zona entre la 141 y la 500. Inferencia propia: pasada la 140 oro y vida suben casi parejo, y lo que se atrasa es el costo de los héroes.
- **Mining Simulator** (Wiki, *Lava World*). La herramienta tiene poder y velocidad por separado, y cada mineral pide un tier: mejorarla abre minerales.
- **Forager** (Wiki, *Skills*). Rendimiento (Mining: +40 % de minerales; Prospecting: +15 % de gemas y +30 % de hallazgos raros) separado del daño (Lasers: ×2 en varas y drones).
- **Motherload** (Wiki de Kongregate; Gamingtrend). Bodega limitada: importa el valor por casilla, no la velocidad.

**La relación que se destila** (aritmética propia; ningún juego estudiado publica este cálculo):

```txt
golpes por bloque    = techo( vida del bloque / daño por golpe )
bloques por segundo  = golpes por segundo / golpes por bloque
ingreso por segundo  = bloques por segundo × pago por bloque
```

1. **Mientras el bloque pida varios golpes**, subir daño y subir valor mueven el ingreso casi por igual: el daño por el denominador, el valor por el factor.
2. **Cuando un golpe ya rompe, el daño sobrante no se cobra.** Solo mueven el ingreso el pago, la cadencia o bajar de capa.
3. **Un tier con más vida devuelve el valor al daño**, porque vuelve a haber varios golpes. Pero premia solo si el pago por punto de vida del tier nuevo es **mayor**; si queda plano, bajar es un muro sin recompensa.
4. Lo que se diseña por tier es **el pago por punto de vida** y **la vida frente al daño que el jugador tiene al llegar**.

**Cómo se mantienen vivas las dos:**

| Mecanismo | Palanca que sostiene | Caso |
|---|---|---|
| Líneas separadas, cada una con su costo | cada una arregla un cuello | Forager; Mining Simulator |
| Tier de herramienta que abre minerales | valor: la mejora deja cobrar algo nuevo | Mining Simulator |
| Carga limitada | valor por lugar, no velocidad | Motherload |
| Muro con reloj | daño: el jefe tiene vida y tiempo | Clicker Heroes: 30 s, ~10× el DPS del jefe anterior hasta la zona 140 |

**Chequeo por tier** (para la simulación): (a) golpes por bloque al llegar, que no debería ser 1; (b) pago por punto de vida contra el tier anterior, que debería subir; (c) en qué tramo conviene cada línea: si una gana en todo el tier, la otra está muerta. La regla de spread entre alternativas de la misma era (`07_Economia_y_balance`, ver `14_Incremental_clicker`) rige para las dos.

---

## Profundidad, muros y topes

**La profundidad es la meta de mediano plazo.** Lo nuevo (pozo, mundo, isla) es el gran sumidero y su precio sube con la distancia. En Idle Miner Tycoon el pozo nuevo cuesta exponencialmente más y rinde recursos más valiosos (BlueStacks). En Mining Simulator los mundos se abren por prestigio: el de lava pide 60 *rebirths*. En Forager la tierra cuesta por distancia, de 30 a 350 las vecinas y hasta 57.960 las lejanas (Wiki, *Lands*).

**Y necesita una razón para volver.** SteamWorld Dig, no incremental, gatea la profundidad con recorrido y riesgo de quedar atascado; los primeros testers cavaban derecho y no volvían (artículo del desarrollador). En un incremental volver es cobrar: el pago llega al romper o la bodega obliga a subir.

**El muro de vida.** Clicker Heroes pide 10 muertes por zona normal y un jefe cada 5 zonas con 30 s, que hasta la 140 exige unas 10 veces el DPS del anterior (Wiki, *Zones*). En minería el tier hondo hace ese papel: más vida, y la salida es más daño, más valor o reiniciar.

**Topes que sube otro sistema.** Patrón repetido que evita que lo pasivo pase por encima del minado:

| Juego | Eje o tope | Lo sube |
|---|---|---|
| Clicker Heroes | reloj de jefe; multiplicador de cofres hasta ×100 | Chronos (+30 s); Dora, y Sen-Akhan sube el tope de Dora |
| Cookie Clicker | nivel del edificio | *sugar lumps*; el nivel 1 abre minijuegos (Wiki, *Building*) |
| Forager | potenciador de estructuras (la fuente no habla de un tope explícito) | habilidades: Smelting +25 %, Engineering +25 %, Logistics ×2 de área |
| Idle Miner Tycoon | prestigio por mina hasta 5 veces; hitos en niveles 10, 25, 50, 100, 200 | umbral de producción (fuentes débiles: AppGamer, TouchTapPlay; solo hipótesis) |

Inferencia propia: el tope separa **comprar unidades** (monedas) de **subir el techo** (otro sistema con su ritmo). **Hueco:** ninguna fuente dice cómo se muestra un tope en la interfaz.

**Respawn.** Forager rellena la isla con canteras y sus faros multiplican los drops (TrueAchievements; parcial). Su curva de reaparición no está documentada: se mide en playtest.

---

## Juice / game feel

El momento de pago es **la rotura**, no el golpe. Jerarquía propuesta (hipótesis): `raro > bloque antes inalcanzable > bloque común > golpe`.

| Efecto | Qué comunica | Caso y cuidado |
|---|---|---|
| **Raro o cofre con pago ×N** | el golpe afortunado | Clicker Heroes: cofre 1 % ×10; Golden Clicks y Fortuna pagan hasta ×10 una de cada N muertes. Motherload: los raros pagan al instante y no ocupan bodega |
| **Ráfaga temporal** | una ventana para aprovechar | Cookie Clicker: galleta dorada cada 300 a 900 s, 13 s a la vista; *Frenzy* ×7 por 77 s; *Click Frenzy* ×777 por click durante 13 s (Wiki, *Golden Cookie*) |
| **Premio instantáneo acotado** | regalo que escala sin romper la curva | *Lucky*: el menor entre el 15 % del banco y 900 s de producción, más 13. Lectura propia: no eclipsa al progreso |
| **Ráfaga de compras en un hito** | el umbral invita a seguir | Cookie Clicker: 15 mejoras por edificio que duplican, a 1, 5, 25, 50, 100, 150… unidades; Pecorella describe esas ráfagas |
| **Barra de XP casi llena** | "a un pelo del nivel" | Forager (Indiecator, impresión) |

Regla de `02_Game_feel`: el juice no tapa el estado. Números grandes y sonido por compra: `14_Incremental_clicker`.

---

## Baseline de parámetros

**Consenso** = lo hacen los juegos estudiados. **Consenso (un caso)** = lo hace uno y ninguno lo contradice. **Hipótesis** = destilación propia o fuente débil.

| Relación | Baseline | Estatus | Fuente |
|---|---|---|---|
| Vida y pago en un tier | bloques comunes con la misma vida; pago atado a ella | Consenso (un caso) | Clicker Heroes, *Monsters* |
| Valor del mineral con la profundidad | sube con la capa | Consenso | Idle Miner Tycoon (BlueStacks), Motherload |
| Pago por punto de vida al bajar | sube, no queda plano, salvo que el muro se pase con prestigio | Hipótesis | inferencia propia; Clicker Heroes tras la zona 140 lo deja casi plano a propósito |
| Golpes por bloque | más de uno donde el daño es la palanca; al llegar a uno, la palanca pasa a valor o a bajar | Hipótesis | aritmética propia |
| Muro de vida | jefe con reloj finito cada pocas capas, que pide un múltiplo del DPS anterior | Consenso (un caso) | Clicker Heroes: 30 s cada 5 zonas, ~10× |
| Herramienta por tier | el tier abre minerales además de romper más | Consenso (un caso) | Mining Simulator |
| Evento raro | un pago de un orden de magnitud sobre el común: escaso por bloque (1 %, ×10) o en ráfaga cada 5 a 15 min | Consenso de la forma; cada magnitud, un caso | Clicker Heroes (cofre); Cookie Clicker (galleta dorada) |
| Premio instantáneo | acotado por el menor de una fracción del saldo y un tramo de producción | Consenso (un caso) | Cookie Clicker, *Lucky* |
| Tope de un productor pasivo | existe y lo sube un sistema distinto de comprar unidades | Consenso | Clicker Heroes; Cookie Clicker; Forager |
| Puntos de habilidad | uno por nivel; la mayoría suma +15 % a +40 %, con algún ×2 puntual | Consenso (un caso) | Forager, *Skills* |
| Primer productor pasivo | llega después de la primera mejora de minado y rinde menos que minar; prestigio por mina e hitos de Idle Miner, referencia débil | Hipótesis | BlueStacks; guías de Forager; AppGamer, TouchTapPlay |

---

## Antipatrones

- **Daño que supera la vida del tier con el valor plano**: bloques de un golpe que pagan poco.
- **Una sola línea de mejora** (solo pico): la otra palanca nunca decide.
- **Dos líneas gemelas en efecto** (las dos multiplican el ingreso igual en todo momento): no hay decisión. Mismo precio no es gemelas: si una se satura (el daño, cuando el bloque cae de un golpe) y la otra no, la decisión existe. Hipótesis; ningún caso estudiado lo resuelve.
- **Tier hondo con más vida y el mismo pago por punto de vida, sin otra salida**: muro sin premio. Clicker Heroes lo hace a propósito tras la zona 140 (oro y vida suben casi parejo) porque el muro se pasa con prestigio (`14_Incremental_clicker`); sin prestigio, es un antipatrón.
- **Productor pasivo sin tope** que rinde más que minar desde el primer nivel.
- **Tope que no se explica**: dice MAX y no se sabe qué lo sube ni si hay salida.
- **Raro que no se nota**: paga parecido al común o aparece tan poco que no se registra.
- **Nodos que no vuelven, o vuelven sin aviso**: el mundo queda vacío.
- **Habilidades sin cuello de botella**: porcentajes chicos que no destraban nada. En Forager arreglan una falta concreta (sin carbón, Geology; impresión de reseña).
- **Profundidad de ida sola**: bajar sin razón para volver a cobrar.

---

## Definición de Terminado

```txt
[ ] Cada bloque muestra su vida y paga una sola vez, al romperse
[ ] Hay dos líneas (romper y rendir); cada compra cambia un número visible
[ ] En la simulación ninguna línea domina un tier entero
[ ] Con el daño que se tiene al llegar a un tier, el bloque común pide más de un golpe
[ ] El tier siguiente tiene más vida y más pago por punto de vida que el actual (planilla)
[ ] Al frenarse el avance se muestra qué falta (golpes, tiempo o nivel) y qué compra lo resuelve
[ ] El mineral que pide herramienta superior se ve bloqueado y dice cuál
[ ] El raro se distingue a simple vista y por sonido, y paga un múltiplo visible del común
[ ] Los nodos rotos vuelven con regla escrita y el mundo nunca queda vacío
[ ] Cada productor pasivo tiene tope, el tope se ve y hay un sistema alcanzable que lo sube
[ ] Con todo lo pasivo al tope, el minado sigue aportando una parte declarada del ingreso
[ ] El primer pasivo llega después de la primera mejora de minado y rinde menos que minar (hipótesis)
[ ] Cada habilidad nombra el cuello de botella que arregla; los puntos llegan por nivel
[ ] Vida, pago, topes y costos viven en datos; ningún valor hardcodeado
```

---

## Aplicación

- **Producción** mapea las table-stakes a `RQ`; se olvidan más la 4 (muro) y la 8 (tope).
- **Game Design** llena una planilla por tier (vida, pago por punto de vida, golpes esperados, tope) y la corre con un bot (`07_Economia_y_balance`). No pone una línea de daño sin la de valor al lado.
- **UI/UX** presupuesta cómo se ven la vida, el pago, el MAX y lo que lo sube (sin referencia, ver *Límites*).
- **Métricas** mide tiempo a la primera mejora, al primer tope y al primer tier contra la simulación.

**Caso de un proyecto propio (P5).** Evidencia del proyecto, no ley del género. En la v3 el pico era daño y el valor de la veta quedaba plano: el owner lo describió como vetas de un golpe que pagan muy poco. En la v4 había moneda por golpe y una zona pasiva de piedra que pagaba 80 monedas por segundo desde el nivel 1, sin techo: "me hago multimillonario al toque". La v5 le da vida a las vetas, que pagan al romperse; las líneas de daño y de valor suben +25 % por nivel al mismo precio; las zonas se topan en el nivel 10 y las habilidades lo suben; la mina honda tiene más vida y mucho más valor por punto de vida. Un bot de simulación compró 20 niveles de cada línea en 30 minutos. Eso mide la curva, no la sensación; si dos líneas simétricas alcanzan, queda para el playtest.

---

## Límites

- No cubre monetización, ni prestigio, offline y costos (`14_Incremental_clicker`), ni el idle arcade 3D (`15_Idle_arcade_3D`). Motherload y SteamWorld Dig entran solo como referencia de profundidad y bodega.
- Huecos de la investigación: la vida de Clicker Heroes en las zonas 1 a 140; las tablas de Mining Simulator (vida, valor, pico, *rebirths*); los topes de Idle Miner Tycoon y cómo se muestran; cómo Cookie Clicker muestra un hito que viene; la curva de XP y el respawn de Forager; los números de Deep Town, Motherload y SteamWorld Dig; el tiempo a la primera compra en minería.
- La relación de las dos palancas es aritmética propia, no una medición; las filas *hipótesis* se reemplazan por lo medido en playtest.

---

## Fuentes

- Clicker Heroes Wiki — Monsters, Zones, Formulas y página principal. https://clickerheroes.fandom.com/wiki/Monsters · https://clickerheroes.fandom.com/wiki/Zones · https://clickerheroes.fandom.com/wiki/Formulas · https://clickerheroes.fandom.com/wiki/Clicker_Heroes
- Mining Simulator Wiki — Lava World. https://mining-simulator.fandom.com/wiki/Lava_World
- Forager Wiki — Skills y Lands. https://forager.fandom.com/wiki/Skills · https://forager.fandom.com/wiki/Lands
- Kongregate Wiki — Motherload; Gamingtrend — reseña de *Dig Deeper: Super Motherload*. https://kongregate.fandom.com/wiki/Motherload · https://gamingtrend.com/reviews/dig-deeper-super-motherload-review/
- Cookie Clicker Wiki — Building, Golden Cookie, Upgrades. https://cookieclicker.fandom.com/wiki/Building · https://cookieclicker.fandom.com/wiki/Golden_Cookie · https://cookieclicker.fandom.com/wiki/Upgrades
- Pecorella, A. — *The Math of Idle Games*, partes I y III, Game Developer. https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i · https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii
- BlueStacks — guía para principiantes de Idle Miner Tycoon. https://www.bluestacks.com/blog/game-guides/idle-miner-tycoon/idt-beginner-guide-en.html
- Game Developer — *Game Design Deep Dive: The digging mechanic in SteamWorld Dig*. https://www.gamedeveloper.com/design/game-design-deep-dive-the-digging-mechanic-in-i-steamworld-dig-i-
- GamerWalkthroughs — Forager, getting started; SegmentNext — Forager beginner's guide; TrueAchievements — Forager walkthrough. https://gamerwalkthroughs.com/forager/getting-started/ · https://segmentnext.com/2019/04/24/forager-beginners-guide · https://www.trueachievements.com/game/Forager/walkthrough/5
- Indiecator — reseña de Forager (2019). https://indiecator.org/2019/09/03/forager/
- Débiles, solo en hipótesis: AppGamer — prestigio en Idle Miner Tycoon (https://www.appgamer.com/idle-miner-tycoon/strategy-guide/what-is-prestige-in-super-miner-tycoon); TouchTapPlay — guía de Idle Miner Tycoon (https://www.touchtapplay.com/idle-miner-tycoon-cheats-tips-strategy-guide-to-keep-on-mining/).
