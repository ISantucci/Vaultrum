---
tipo: juego
genero: Incremental
subtipo: Incremental clicker con automatización y prestigio (de Cookie Clicker y AdVenture Capitalist a Antimatter Dimensions)
estado: En la Biblioteca
mision: EST-031_Mision_Incremental_e_idle_arcade
cruza: 05_Fundamentos_de_experiencia_ludica, 07_Economia_y_balance, 08_Progresion_y_recompensa, 10_Input_y_respuesta, 12_Pacing_y_estructura, 14_UI_HUD_y_menus, 09_Onboarding_y_tutorial, 02_Game_feel
---

# Libro 14 — Incremental clicker

> Género: incremental (idle) con fase activa de click, automatización y prestigio.
> Lo **transversal** vive en `05_Fundamentos_de_experiencia_ludica`, `07_Economia_y_balance` y `08_Progresion_y_recompensa`; acá va lo **específico** y, sobre todo, **dónde este género contradice a esos dos libros a propósito** (sección *Variante contra los Fundamentos*).
> **IP:** conceptos destilados + cita. Nunca texto verbatim con copyright.

---

## Índice del libro

- Loop de experiencia
- Table-stakes
- El click que no muere
- Variante contra los Fundamentos
- Juice / game feel
- Baseline de parámetros
- Antipatrones
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

Un incremental es una **máquina de crecimiento que el jugador arma y después deja correr**. El verbo arranca como *producir* (click) y termina como *planificar* (qué comprar, cuándo resetear). El paper de CHI 2018 lo nombra así: el experto interactúa menos pero piensa más (Alharthi et al.).

```txt
LOOP ACTIVO (segundos)     click -> moneda -> compra -> el click o el generador rinden mas
LOOP IDLE   (minutos)      generadores producen solos -> el costo del siguiente crece mas rapido
                           que el ingreso -> la espera se alarga -> compra que la vuelve a acortar
LOOP META   (decenas de    el progreso se frena (muro) -> reset voluntario (prestigio) ->
            minutos a dias) multiplicador permanente -> la corrida siguiente pasa el muro rapido
```

**El que define al género es el meta.** Pecorella lo describe como un *New Game+* que sube toda la curva: cada prestigio devuelve la sensación de avanzar rápido hasta un muro nuevo (Kongregate, "A Brief Look at the Idle Games Genre"). Criterio de este libro: sin prestigio hay un clicker; con prestigio hay un incremental.

**Qué lo hace juego y no juguete:** la carrera entre dos curvas. El costo crece exponencialmente y la producción de cada unidad es lineal; los hitos y el prestigio son los que dejan al jugador ganar esa carrera por tramos (Pecorella, *The Math of Idle Games* I). La decisión real es **qué compra acorta más la espera siguiente**, y más tarde **cuándo conviene resetear**.

**Dónde vive la tensión:** en la espera. El jugador sabe cuánto falta y tiene que elegir entre esperar, optimizar o resetear. El idle trata la espera como una función del juego y no como un error (Alharthi et al.); la sesión termina sola cuando lo óptimo es esperar al generador caro, sin timers (Telfer, 2015).

---

## Table-stakes

Lo que un incremental **no puede no tener**. Si falta uno, el juego se lee roto, o como una planilla con sonido.

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| 1 | **Acción manual con respuesta inmediata desde el segundo 0**: el click produce, se ve (número que sale del objeto) y se oye | Antes de la primera compra el click es todo el juego. `10_Input_y_respuesta` |
| 2 | **Primera compra en ≤ 60 s sin texto de ayuda** (hipótesis, ver *Baseline*), y en los primeros 5 min las compras y desbloqueos llegan más seguido que después | Cookie Clicker carga sus primeros 5 minutos de momentos positivos y después los espacia (van der Kraan, 2013) |
| 3 | **Costo, ingreso y cantidad siempre legibles**, y lo que se puede pagar ya, distinguible de lo que no | La decisión es aritmética: si no se ve, se compra a ciegas. `07_Economia_y_balance` |
| 4 | **Tiempo estimado hasta poder comprar**, al menos en el objeto caro siguiente | El paper de CHI lo propone como descarga cognitiva, con el tooltip de Kittens Game como caso (Alharthi et al.) |
| 5 | **Números grandes legibles y que no se rompen**: notación consistente (sufijos, con opción científica) y un tipo numérico de mantisa + exponente; o, si la curva del juego nunca pasa de 1e308, ese máximo declarado y probado | Un `double` llega a ~1,8e308 con 15 dígitos (InnoGames); break_infinity.js y su port BreakInfinity.cs resuelven el resto (MIT); Antimatter Dimensions ofrece más de 20 notaciones |
| 6 | **Compra en bloque** (×1, ×10, máximo) | Los jugadores compran en lotes redondos; la fórmula del máximo comprable es cerrada (Pecorella I) |
| 7 | **Automatización que libera**: un gerente, un héroe o un autobuyer hace lo que el jugador hacía a mano, y el jugador pasa a decidir | AdVenture Capitalist: el manager hace funcionar el negocio solo, también offline |
| 8 | **El click conserva un uso en etapas tardías**, o el juego declara que pasa a ser idle puro | Ver *El click que no muere* |
| 9 | **Progreso offline con resumen al volver**: lo ganado se celebra, el tope es generoso y la ausencia nunca se castiga | Lo popularizó AdCap y es estándar (Parkin, 2015). Un tope corto obliga a compensar por otro lado: Egg, Inc. limita el offline a 2 h y acelera con el prestigio (Pecorella III) |
| 10 | **Guardado automático frecuente** (≤ 60 s) y al salir | Cookie Clicker guarda cada 60 s; perder progreso en un juego de acumulación es perderlo todo |
| 11 | **Prestigio que se explica antes de confirmar**: qué se gana, qué se pierde, qué se conserva; y la corrida siguiente se siente más rápida en minutos | Si el reset se siente castigo, nadie resetea, y el meta-loop no existe |
| 12 | **Revelación gradual**: las funciones aparecen con el progreso, y siempre hay 2–4 objetivos siguientes a la vista | "Cambios de paradigma" escalonados (Alharthi et al.); densidad de `08_Progresion_y_recompensa` |
| 13 | **Muro con señal**: cuando el progreso se frena, el juego lo hace visible y muestra la salida (otra estrategia o el prestigio); nunca hay un estado sin salida | Una reseña de Push Square (versión de consola) señaló los muros de Clicker Heroes como su principal defecto (citada en Wikipedia, *Clicker Heroes*) |
| 14 | **Estados y opciones mínimos**: pausa, opciones (notación, audio, guardado), y un reinicio total con doble confirmación | Piso de `14_UI_HUD_y_menus`; en un idle el reinicio total borra horas y nunca se hace con un clic |

---

## El click que no muere

Cuando la producción automática crece, el click fijo se vuelve ruido. Los juegos que funcionaron lo resuelven con cuatro mecanismos, y se pueden combinar:

| Mecanismo | Cómo funciona | Caso |
|---|---|---|
| **Click atado a la producción** | cada mejora suma un % de la producción por segundo a cada click | Cookie Clicker: 16 mejoras de mouse, +1 % del CpS cada una. Clicker Heroes: +0,5 % del DPS al click en varios héroes |
| **Ventanas de click** | un evento corto multiplica el click | Las golden cookies aparecen cada 5–15 min; una de sus salidas es Click Frenzy (×777 al click, 13 s). Clicker Heroes: habilidades de 30 s con cooldowns de 10–60 min |
| **Muro que pide pico** | un objetivo con tiempo que la producción sola no alcanza | Clicker Heroes: jefe con timer cada 5 zonas |
| **Click como gestión** | el click deja de producir y pasa a acelerar una pieza de la máquina | Idle Miner Tycoon: el manager tiene un botón de habilidad (×2 a ×8 de velocidad, 1–10 min, cooldown 5–50 min) |

**Y una elección, no una trampa:** Clicker Heroes premia tanto el estilo idle como el activo con ramas distintas (los Ancients idle solo rinden si no hacés click). Cuando el click sigue valiendo, el jugador que no hace click no puede quedar castigado: la investigación sobre diseño de idles pide eventos de click que premien sin obligar (Alharthi et al.).

---

## Variante contra los Fundamentos

Este género introduce un eje que `07` y `08` no tienen: **el costo crece exponencialmente contra una producción lineal por unidad**, y los hitos y el prestigio le dan a la producción saltos multiplicativos; el jugador gana por tramos. Por eso varias filas de esos libros **no se aplican tal cual**. Se escribe la relación, no el número.

| Libro y fila | Lo que dice | En un incremental | Por qué |
|---|---|---|---|
| `07` · crecimiento del costo de mejora | ×1,15–×1,35 sobre la anterior | **×1,07–×1,15** por unidad del mismo generador | La producción por unidad es lineal; el freno lo pone la exponencial del costo contra la lineal del ingreso. Con ×1,35 el generador muere a las pocas compras |
| `07` · rendimiento decreciente por punto (100/80/65/55 %) | decreciente | **más suave y con saltos**: el rendimiento por moneda cae 1/r por unidad (7–13 %) y salta en cada hito | El costo lo hace decrecer; los hitos lo rompen a propósito para dar una cantidad objetivo |
| `07` · ratio sumidero/fuente estable 0,95–1,05 | el stock no crece | **el saldo sube y se gasta en ciclos cada vez más grandes**; lo que crece siempre es el ingreso y el precio; se controla el **tiempo hasta la compra siguiente** | El género es acumulación. La señal de salud no es el stock sino la espera |
| `07` · tope de stock 1,5–3× | fuerza el gasto | **sin tope de stock**; el único tope del género es el de tiempo offline, que limita la acumulación en ausencia, no el saldo | El gasto lo fuerza la compra siguiente, que siempre acorta la espera |
| `07` · loop positivo ≤ 10 % por ciclo | evita que la partida se decida | **el loop positivo es el juego**: ×2 en un hito es normal | No hay partida contra nadie que decidir; el freno es el muro |
| `07` · spread ≤ 15 % entre opciones viables | ninguna domina | **no aplica entre generadores de eras distintas** (el más nuevo domina, Pecorella I); **sí aplica entre alternativas de la misma era** | La dominancia del nuevo es el progreso; la del mismo tramo es la trampa |
| `07` · compra más cara del early: 20–40 min de ingreso | genera deseo sin grind | **se mantiene para el objetivo largo del tramo early** (por ejemplo, el umbral del primer prestigio, 15–40 min), no para cada desbloqueo significativo, que llega cada 3–8 min (`08`), ni para la unidad suelta | Las unidades son el ritmo; el desbloqueo, el escalón; el objetivo largo, la meta |
| `07` · sim automatizada "cuando hay > 3 monedas o RNG fuerte" | se reserva para economías complejas | **siempre**: la curva entera es aritmética y se mide sin jugadores | Lo que no se puede simular es la sensación, y eso lo da el playtest |
| `08` · meta-progresión ≤ 30 % sobre el run base | encima se gana farmeando | **la meta-progresión es la progresión**: el prestigio multiplica por órdenes de magnitud | En un roguelite el 30 % protege la habilidad; en un incremental acumular y reinvertir es el verbo |
| `08` · meta-progresión ≥ 60 % abre opciones | evita el peaje | **no aplica: el prestigio es sobre todo multiplicador**; las opciones, si las hay, son ramas de gasto de la moneda de prestigio (los Ancients idle y activos de Clicker Heroes) | El multiplicador es lo que permite pasar el muro en la corrida siguiente |
| `08` · ratio vertical/horizontal 30/70 después de la hora 5 | el experto quiere expresarse | **no aplica tal cual**: el género es vertical en su mayor parte; lo horizontal, si existe, vive en las ramas de prestigio y no tiene proporción fija | Los generadores son verticales por definición |
| `08` · tiempo entre recompensas significativas | 3–8 min early, 15–30 min late | **se mantiene**, y la recompensa significativa incluye el desbloqueo y el prestigio, no solo la compra | Las compras chicas son de segundos y no cuentan como significativas |

Lo que **sí** se mantiene sin cambios: la regla del sistema mínimo de monedas y cero valores hardcodeados.

---

## Juice / game feel

En un incremental el feedback pelea contra la **frecuencia**: diez compras por segundo en la fase rápida y una cada media hora en la lenta. Rige una jerarquía:

```txt
prestigio  >  desbloqueo nuevo  >  muro superado  >  compra  >  click
```

| Efecto | Qué comunica | Cuidado |
|---|---|---|
| **Número flotante desde el objeto clickeado** | cuánto rindió ese click | Agrupar cuando el ritmo pasa de ~10 por segundo; nunca tapar el contador |
| **Contador que late al subir** | el ingreso entra | Latido por evento, no por frame |
| **Sonido por compra con altura variable** | compraste, y en racha | Variar la altura evita la fatiga del mismo sample |
| **El mundo cambia con las mejoras** | el progreso se ve, no solo se lee | Idle Miner invirtió en minas nuevas visibles para resolver el problema de progresión visual de los idles (Telfer, GDC 2019) |
| **Celebración del regreso offline** | lo que ganaste mientras no estabas | Cuanto más tiempo afuera, más grande el regreso (Pecorella, vía Parkin) |
| **Ceremonia de prestigio** | lo que dejás y lo que te llevás | Es el pico de la jerarquía: el único lugar del efecto grande |

Regla heredada de `02_Game_feel` y `60_Juice_It_or_Lose_It`: el juice no tapa el estado. La evidencia académica pide prudencia: el efecto del juice depende de dónde se aplica (Hicks et al., CHI PLAY 2019) y la ornamentación no mejora la competencia percibida (Meiners et al., FDG 2025).

---

## Baseline de parámetros

Relaciones entre magnitudes del propio juego. **Consenso** = lo hacen los juegos estudiados o lo impone la aritmética. **Consenso (un caso)** = lo hace un juego estudiado y ningún otro lo contradice. **Hipótesis** = destilación propia o fuente débil; se valida jugando.

| Relación | Baseline | Estatus | Fuente |
|---|---|---|---|
| Costo de la unidad n de un generador | base × r^n, con r entre 1,07 y 1,15 | Consenso | AdCap 1,07–1,15 · Cookie Clicker 1,15 · Clicker Heroes 1,07 |
| Producción de un generador | base × cantidad × multiplicadores, lineal en la cantidad | Consenso | Pecorella I |
| Hitos | ×2 a ×4 en cantidades redondas (25, 50, 100…) | Consenso | AdCap ×2 en 25 y 50; Clicker Heroes ×4 cada 25 desde 200 |
| Generadores en cadena | el nuevo produce ~un orden de magnitud más y cuesta ~uno más; bonos cruzados para que el viejo no muera. Si un generador produce otro, la curva se acerca a una exponencial | Consenso del problema; magnitudes hipótesis | Pecorella I ("el más nuevo domina") y II; Quest for Progress |
| Espera hasta la compra significativa siguiente | crece dentro de la corrida y se reacorta con cada hito o prestigio; dentro de 3–8 min early y 15–30 min late (`08`) | Consenso del principio; tramos hipótesis | Pecorella I; `08` |
| Moneda de prestigio | k × (ganancias de por vida / escala)^e, con e entre 1/3 y 1/2 | Consenso | Cookie Clicker ∛ · AdCap √ (Pecorella III) |
| Efecto del prestigio | aditivo, +1 % a +10 % por unidad sobre toda la producción | Consenso | Cookie Clicker +1 % · AdCap +2 % · Clicker Heroes +10 % |
| Cuándo conviene resetear | al duplicar la moneda de prestigio que ya se tiene | Consenso (un caso) | Realm Grinder (Morton, PC Gamer 2017) |
| Cuándo conviene resetear, extremos | entre +50 % y +200 % de la que ya se tiene | Hipótesis | Pecorella, Quest for Progress (regla práctica de una charla) |
| Prestigio por ganancias de por vida vs por corrida | de por vida obliga a llegar más lejos cada vez; por corrida exige curvas muy planas | Consenso | Pecorella III |
| Click atado a la producción | +0,5 % a +1 % de la producción por segundo por mejora | Consenso | Cookie Clicker, Clicker Heroes |
| Habilidad activa | 13 s a 10 min de efecto; cooldown de 5 a 60 min | Consenso | Click Frenzy 13 s · Clicker Heroes 30 s / 10–60 min · Idle Miner 1–10 min / 5–50 min |
| Primera compra | ≤ 60 s | Hipótesis | fuente aficionada (dev.to, 7 idles en 30 días) |
| Primera automatización | 3–8 min | Hipótesis | ídem; ajustada a la ventana early de `08` |
| Primer prestigio en un juego de pocas horas | 15–40 min | Hipótesis | micro-idles 10–15 min (fuente aficionada); escalado a la duración del juego |
| Progreso offline | 50–100 % de la producción automática, tope ≥ 6 h (≥ 8 h, "una noche", como hipótesis de diseño) | Consenso del principio; números hipótesis | Egg, Inc. 2 h compensado con prestigio · Antimatter 6 h · Cookie Clicker hasta 91 % / 7 días |
| Guardado automático | ≤ 60 s y al salir | Consenso (un caso) | Cookie Clicker |
| Primera sesión | 15–60 min | Hipótesis | Guan (2025) |

**El dato de mercado no es baseline de un juego chico.** Los KPIs del género (D1 ≈ 35–45 %, D7 ≈ 14 %, sesiones de 7–8 min, 5 por día; GameAnalytics vía GameRefinery) son de móvil con adquisición paga. En web, los clickers top de CrazyGames hacen ~15 min de juego y D1 de 6,6 %. Se miden recién en Pre-Launch (`Fases del producto y que medir`).

---

## Antipatrones

| Antipatrón | Síntoma observable |
|---|---|
| **Muro mudo** | el jugador deja de comprar y no sabe si le falta algo o si tiene que esperar |
| **Click inútil sin aviso** | el jugador sigue haciendo click en la hora 2 y no mueve nada |
| **Generador viejo muerto** | nadie vuelve a comprar el primero después del tercero |
| **Números ilegibles** | `1.2345e17` en una interfaz que antes decía `12K`, o dos notaciones mezcladas |
| **Prestigio castigo** | el jugador resetea y la corrida siguiente tarda lo mismo que la anterior en llegar al mismo lugar |
| **Prestigio por corrida empinado** | conviene resetear siempre en el mismo punto: la corrida se vuelve un trámite (Pecorella III) |
| **Tope offline corto** | el jugador vuelve al día siguiente y ganó lo mismo que en dos horas |
| **Castigar la ausencia** | cultivos que se marchitan, recursos robados (Telfer, 2015) |
| **Monetizar la impaciencia** | el muro existe para vender el salto (Buergi, 2024) |
| **Síndrome de planilla** | la única forma de jugar bien es abrir una hoja de cálculo |
| **Mostrar todo de entrada** | en el minuto 1 hay doce botones y ninguno se entiende |
| **Estado irrecuperable o escalado sin corte** | una mala compra deja al jugador sin salida, o la curva no tiene final ni punto de cierre (Spiel et al., CHI PLAY 2019) |

---

## Definición de Terminado

```txt
[ ] El click produce y responde (número + sonido) desde el primer segundo
[ ] La primera compra llega en <= 60 s (hipótesis) sin texto de ayuda
[ ] En los primeros 5 min hay más compras o desbloqueos por minuto que en los 5 siguientes
[ ] Costo, ingreso, cantidad y asequibilidad se leen en todo momento
[ ] El objeto caro siguiente muestra cuánto falta en tiempo
[ ] Notación consistente y configurable; los sufijos no se agotan (probado por encima del último sufijo)
[ ] Con el saldo forzado al máximo declarado (1e310 si se usa mantisa + exponente), ningún contador,
    costo ni tiempo estimado muestra Infinity, NaN ni negativo
[ ] Compra x1 / x10 / máximo
[ ] Existe al menos una automatización que libera al jugador de lo que hacía a mano
[ ] El click tiene un uso declarado en cada etapa, o el juego declara que pasa a idle puro
[ ] Al volver se muestra lo ganado; el tope offline es >= 6 h; la ausencia no se castiga
[ ] Guardado automático <= 60 s y al salir; el guardado sobrevive a cerrar y abrir
[ ] El prestigio dice qué se gana, qué se pierde y qué se conserva antes de confirmar
[ ] La corrida posterior a un prestigio recupera el punto anterior en una fracción del tiempo
[ ] Siempre hay 2-4 objetivos siguientes a la vista; nunca todo de golpe
[ ] Cuando el progreso se frena, el juego lo muestra y señala la salida
[ ] Pausa, opciones mínimas (notación, audio, guardado) y reinicio total con doble confirmación
[ ] Sin estados muertos: no existe un estado del que no se pueda salir comprando, esperando o reseteando
```

---

## Aplicación

- **Producción** mapea las 14 table-stakes a `RQ` explícitos. La 5 (números grandes) y la 9–10 (offline y guardado) son las que más se olvidan, porque no se ven en el primer minuto.
- **Game Design** arma la planilla con la sección *Variante contra los Fundamentos* en la mano: no corrige un r de 1,10 "porque `07` pide 1,15". Y corre un simulador con bot (`07`, *Sim automatizada*) antes del primer playtest: en este género la curva entera se puede medir sin jugadores, y el "se siente bien" no.
- **UI/UX** presupuesta tres franjas que compiten siempre: el contador, la compra siguiente y el objetivo largo; y declara la notación como opción.
- **Métricas** mide en Pre-Production tiempos a la primera compra, a la primera automatización y al primer prestigio, contra el simulador. Retención recién en Pre-Launch.

## Límites

- No cubre la monetización F2P (anuncios con recompensa, packs, el "×3 permanente"): el libro describe el género, no un modelo de negocio. Donde la fuente mezcla las dos cosas, se tomó solo el diseño.
- No cubre el idle de pantalla única tipo planilla (Kittens Game, A Dark Room) en su variante narrativa: las table-stakes aplican, el pacing narrativo no.
- Los parámetros marcados *hipótesis* vienen en parte de fuentes aficionadas o de extrapolar: se reemplazan por los medidos en el primer playtest.
- No cubre el idle arcade 3D con personaje que camina: es `15_Idle_arcade_3D`.

## Fuentes

- Pecorella, A. — *The Math of Idle Games*, partes I (2016), II (2016) y III (2017), Game Developer. https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i · https://www.gamedeveloper.com/disciplines/the-math-of-idle-games-part-ii · https://www.gamedeveloper.com/design/the-math-of-idle-games-part-iii
- Pecorella, A. — *Quest for Progress: The Math and Design of Idle Games*, GDC Europe 2016. https://www.slideshare.net/slideshow/quest-for-progress-gdc-europe-2016/65405507
- Kongregate — *A Brief Look at the Idle Games Genre*. https://www.kongregate.com/en/pages/idle-games
- Alharthi, S. et al. — *Playing to Wait: A Taxonomy of Idle Games*, CHI 2018. https://par.nsf.gov/servlets/purl/10061230
- Spiel, K. et al. — *"It Started as a Joke": On the Design of Idle Games*, CHI PLAY 2019. https://par.nsf.gov/servlets/purl/10174274
- Buergi, J. — *Idle Games: A Cozy Genre Turned Exploitative*, Replay, 2024. https://www.czasopisma.uni.lodz.pl/Replay/article/view/23588
- Parkin, S. — *The rise of games you (mostly) don't play*, Game Developer, 2015. https://www.gamedeveloper.com/design/the-rise-of-games-you-mostly-don-t-play
- van der Kraan, T. — *The recipe behind Cookie Clicker*, Game Developer, 2013. https://www.gamedeveloper.com/design/the-recipe-behind-cookie-clicker
- Telfer, A. — *Why you should care about Idle Games* (2015) y *GDC 2019: Deconstructing Idle Miner Tycoon*. https://mobilefreetoplay.com/why-you-should-care-about-idle-games/ · https://mobilefreetoplay.com/gdc-2019-deconstructing-idle-miner-tycoon/
- Guan, E. — *Idle Game Design Principles*, 2025. https://ericguan.substack.com/p/idle-game-design-principles
- Cookie Clicker Wiki — Building, Cookies per Click, Golden Cookie, Ascension, Prestige, Options. https://cookieclicker.wiki.gg/wiki/Building
- Clicker Heroes Wiki — Heroes, Clickables, Builds, Auto Clicker. https://clickerheroes.fandom.com/wiki/Heroes
- AdVenture Capitalist Wiki — Businesses, Angel Investors. https://adventure-capitalist.fandom.com/wiki/Businesses
- Antimatter Dimensions Wiki — Autobuyers, Notations, Guide. https://antimatterdimensions.wiki.gg/wiki/Autobuyers
- Idle Miner Tycoon Wiki — Managers. https://idleminertycoon.fandom.com/wiki/Managers
- Egg, Inc. Wiki — Grain Silo. https://egg-inc.fandom.com/wiki/Grain_Silo
- Realm Grinder Wiki — Spells, Soft Resets; Morton, L., *Realm Grinder guide*, PC Gamer, 2017. https://realm-grinder.fandom.com/wiki/Spells · https://www.pcgamer.com/realm-grinder-guide/
- InnoGames — *Dealing with huge numbers in idle games*. https://blog.innogames.com/dealing-with-huge-numbers-in-idle-games/
- Patashu — break_infinity.js (MIT); Razenpok — BreakInfinity.cs (MIT). https://github.com/Patashu/break_infinity.js · https://github.com/Razenpok/BreakInfinity.cs
- GameRefinery / GameAnalytics — *Hyper-casual vs Idle*, 2019; CrazyGames — *Monetizing clicker games*. https://www.gamerefinery.com/hyper-casual-vs-idle-the-latest-trends-in-mobile-games/ · https://docs.crazygames.com/resources/monetizing-clicker/
- Wikipedia — *Clicker Heroes* (cita la reseña de Push Square). https://en.wikipedia.org/wiki/Clicker_Heroes
- Hicks, K. et al. — *Juicy Game Design*, CHI PLAY 2019; Meiners et al. — *Lushness in Game Design*, FDG 2025. https://doi.org/10.1145/3311350.3347171 · https://publikationen.bibliothek.kit.edu/1000180225
- Fuente aficionada, usada solo en filas *hipótesis*: aguier — *I Built 7 Idle Games in 30 Days*. https://dev.to/aguier/i-built-7-idle-games-in-30-days-what-i-learned-about-incremental-design-5d3f
