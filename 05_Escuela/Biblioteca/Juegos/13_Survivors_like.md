---
tipo: juego
genero: Acción
subtipo: Survivors-like / bullet heaven — arena contra hordas, ataque automático y build armado por elecciones durante la partida
estado: En la Biblioteca
firma: Escuela Vaultrum · Investigador, Destilador y Validador de Estudio · lectura independiente que firma (2026-11-27) · aprobado por el owner (2026-11-27)
mision: EST-025_Mision_Survivors_like
cruza: 01_Loop_de_experiencia, 02_Game_feel, 05_Fundamentos_de_experiencia_ludica, 06_Dificultad_y_curva, 07_Economia_y_balance, 08_Progresion_y_recompensa, 10_Input_y_respuesta, 11_Camara_y_encuadre, 12_Pacing_y_estructura, 14_UI_HUD_y_menus, 15_Muerte_reintento_y_checkpoints, 17_Scope_prototipado_y_cierre
remite: Construccion/02_Colision_y_consulta_espacial, Construccion/01_Bucle_de_simulacion
---

# Libro 13 — Survivors-like

> Género: acción / arena contra hordas con ataque automático, también llamado *bullet heaven*, *auto-shooter* o *horde survival*.
> Lo **transversal** vive en `05_Fundamentos_de_experiencia_ludica`, `06_Dificultad_y_curva`, `07_Economia_y_balance` y `08_Progresion_y_recompensa`; acá va lo **específico**: qué hace que ver crecer un build contra una marea de enemigos sea un juego y no un protector de pantalla.
> El libro estudia el **género completo**, no un juego: Vampire Survivors lo fijó, y Brotato, 20 Minutes Till Dawn, Halls of Torment, Deep Rock Galactic: Survivor, HoloCure y Megabonk lo reescriben cada uno en un eje distinto.
> **IP:** conceptos destilados + cita. Nunca texto verbatim con copyright.

---

## Índice del libro

- Qué es y de dónde viene
- Loop de experiencia
- Los seis ejes de una variante
- Mapa del género
- Table-stakes
- La curva de poder, en detalle
- Legibilidad bajo densidad
- Juice / game feel
- Baseline de relaciones
- La densidad es un requisito técnico
- Antipatrones
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Qué es y de dónde viene

Un survivors-like es un **bullet hell invertido**. En el bullet hell el jugador es frágil y esquiva patrones; acá el jugador **es** el patrón: una torreta móvil que dispara sola, y la tensión está en si su poder crece más rápido que la marea. El término *bullet heaven* nombra exactamente esa inversión del balance de poder (Boger).

Linaje, en orden:

```txt
Robotron 2084 (1982)     arena cerrada, hordas, dos sticks: el antepasado
Crimsonland (2003)       arena top-down contra hordas con perks entre niveles
Magic Survival (2019)    móvil: ataque automático + elección de mejoras. La inspiración declarada
Vampire Survivors (2021) lo fija como género. Primera versión: HTML5 con Phaser, gratis en itch.io,
                         casi sin repercusión; explota recién en Steam (dic-2021 / ene-2022)
2022 en adelante         cientos de variantes; cada una que funciona cambia UN eje (ver abajo)
```

El dato del origen importa para cualquier proyecto web: **el juego que fundó el género salió en el navegador, en itch, y ahí casi no tuvo repercusión.** Lo que lo hizo despegar fue que alguien lo jugara en video. El canal de descubrimiento pesa tanto como el diseño.

---

## Loop de experiencia

```txt
LOOP DE MOVIMIENTO (≈1–3 s)
  leer la marea → moverse al hueco → las armas disparan solas → juntar lo que sueltan
        ↑                                                                    │
        └────────────────────────────────────────────────────────────────────┘

LOOP DE DECISIÓN (≈20–60 s)   juntar → subir de nivel / terminar oleada → elegir 1 de 3–4 → el build cambia
LOOP DE PARTIDA  (≈10–30 min) débil y rodeado → el build "prende" → poder desbordante → jefe / reloj final
LOOP META        (entre partidas) moneda persistente o desbloqueos → personaje, arma o modo nuevo
```

El que define al género es la **combinación de los dos primeros**: el cuerpo está ocupado esquivando y juntando; la cabeza decide cada tanto, con el juego en pausa, qué va a ser este personaje. El placer central es **ver cómo una decisión de hace tres minutos ahora limpia la pantalla**. `01_Loop_de_experiencia`

**Qué lo hace juego y no juguete:** la elección **escasa y al azar**. Si se puede tener todo, es un sandbox; si las opciones salen siempre iguales, es una receta. La tensión vive entre lo que se ofrece y lo que el jugador ya tiene. `08_Progresion_y_recompensa`

**Dónde vive la tensión:** en la carrera **poder contra amenaza**. La amenaza crece con el tiempo de forma pareja; el poder crece a saltos, cuando una sinergia se completa. Entre salto y salto, la amenaza alcanza al jugador. Ese ida y vuelta —respiro, presión, salto— es el pacing del género. `12_Pacing_y_estructura`

---

## Los seis ejes de una variante

Cada juego que funcionó **mantiene el loop y cambia un eje**. Cambiar un eje no agrega una fila al baseline: lo reescribe en otras partes (regla de la Escuela). Esta tabla dice qué arrastra cada cambio.

| Eje | Canon (Vampire Survivors) | Variantes | Qué reescribe |
|-----|---------------------------|-----------|---------------|
| **1. Control del ataque** | automático: el jugador solo se mueve | apuntado manual y disparo activo (20 Minutes Till Dawn); disparo automático por defecto con apuntado manual opcional (Brotato, Soulstone Survivors) | carga de input → menos armas simultáneas, menos densidad, el FPS mínimo pesa más; el onboarding cambia |
| **2. Estructura temporal** | un reloj continuo (≈30 min) con oleadas internas | oleadas cortas con corte y tienda (Brotato: 20 oleadas de 20 a 90 s); etapas con jefe (Deep Rock Galactic: Survivor) | la cadencia de decisión pasa de continua a **por lote**; aparece el valle entre oleadas |
| **3. Economía del poder** | XP en gemas → subir de nivel → elegir 1 de 3–4 | materiales que son XP **y** plata, tienda entre oleadas al estilo autochess (Brotato) | dos monedas en una; aparecen precio, re-tirada y bloqueo; el botín no juntado se guarda o se pierde |
| **4. Espacio** | campo abierto e infinito (Mad Forest) | arena cerrada (Brotato); terreno minable (DRG: Survivor); 3D con relieve, salto y deslizamiento (Megabonk); mazmorra (Halls of Torment) | el movimiento pasa de "ir al hueco" a habilidad; en 3D cambian cámara, oclusión y lectura de altura |
| **5. Tempo** | rápido, escalada constante | más lento y deliberado, más de RPG (Halls of Torment) | menos elecciones por minuto; cada una pesa más; peligro de "se siente lento" |
| **6. Meta-progresión** | oro persistente que compra mejoras de stats + desbloqueos | bendiciones caras (Halls of Torment), runas (20MTD), personajes por gacha de moneda del juego (HoloCure) | la dificultad se mide **sin** meta; con meta fuerte la curva se trivializa |

---

## Mapa del género

Lo que cada referencia aporta, para saber a cuál mirar según el eje que se toca. No es un catálogo: son los casos que fijan una decisión.

- **Vampire Survivors** (poncle, 2021–22) — el canon. Elegir 1 de 3 (4 con suerte) entre armas y pasivos; **evolución**: arma al máximo + pasivo correcto = arma nueva que libera un lugar; tope de 6 armas y 6 pasivos; cofres con varianza alta y animación de tragamonedas; oro persistente. Herramientas contra el azar agregadas cuando creció el pool: re-tirar, desterrar, saltear.
- **Brotato** (Blobfish, 2022–23) — el survivors-like con **tienda**. Su autor lo define como cruce entre el género y los autochess. 20 oleadas cortas con reloj, materiales que dan experiencia y plata, tienda entre oleadas, hasta 6 armas, jefe en la 20, niveles de peligro y modo infinito. Opciones de accesibilidad para ajustar vida, daño y velocidad de los enemigos.
- **20 Minutes Till Dawn** (flanne, 2022) — el de **apuntado manual**: dirección y disparo activos, partidas cortas, runas como meta. Prueba que el género sobrevive sin ataque automático, a costa de densidad.
- **Halls of Torment** (Chasing Carrots, 2023–24) — el **lento**: estética Diablo, ritmo deliberado, objetos recuperables, bendiciones caras como meta. Su crítica más repetida: se siente lento y con poca carga frente al canon.
- **Deep Rock Galactic: Survivor** (Funday, 2024–25) — el de **segundo verbo**: minar terreno en medio del combate, etapas que terminan en jefe, cámara 2.5D. Muestra cómo un verbo extra da profundidad sin romper el auto-ataque.
- **HoloCure** (Kay Yu, 2022–23) — el **gratis**: fan game, primero en itch y después en Steam, decenas de personajes con armas propias. Prueba que un survivors-like gratuito con identidad fuerte puede competir con los pagos.
- **Megabonk** (vedinad, 2025) — el **3D**: tercera persona, mapas procedurales con relieve, salto y deslizamiento; ataque automático y elección de 3 con rarezas. Justifica el 3D haciendo del movimiento una habilidad, con arte low-poly minimalista (una reseña lo atribuye a eficiencia, no a claridad).

---

## Table-stakes

Lo que un survivors-like **no puede no tener** para estar terminado. Si falta uno, el jugador deja de leer la carrera poder-contra-amenaza.

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| 1 | **El verbo es moverse.** El ataque no pide input; si la variante apunta a mano, hay asistencia opcional | Es la promesa del género: piso de habilidad bajo, poder sin maestría mecánica (Boger). `10_Input_y_respuesta` |
| 2 | **El reloj de la amenaza está siempre a la vista**: tiempo de la partida, u oleada N de M con su cuenta regresiva | La amenaza sube con el tiempo; sin reloj, el jugador no sabe cuánto falta ni cuánto escala |
| 3 | **Botín físico que hay que ir a buscar** (gemas, materiales), con radio de recolección que crece | Tira al jugador hacia el peligro: convierte el movimiento en un problema de riesgo y recompensa |
| 4 | **Elección frecuente de 1 entre 3–4**, con nivel actual, qué cambia y si completa una combinación | Es la cabeza del loop. Una elección sin información es una lotería, no una decisión |
| 5 | **El juego se pausa mientras se elige** | La atención está saturada por la marea; decidir en movimiento es castigo, no tensión |
| 6 | **Herramientas contra el azar**: re-tirar, desterrar, saltear (o bloquear en tienda), con costo | Cuando el pool crece, sin esto las elecciones se vuelven ruido |
| 7 | **Lugares limitados** de armas y pasivos | Obligan a comprometerse: sin tope no hay build, hay acumulación |
| 8 | **Sinergias visibles**: la opción que completa una evolución o combo se marca en la elección | El descubrimiento es parte del placer, pero la combinación tiene que poder perseguirse a propósito |
| 9 | **La amenaza cambia de forma, no solo de cantidad**: enemigos por rol, élites, hordas y al menos un jefe como hito | Solo cantidad termina en una pared de vida; los roles obligan a moverse distinto |
| 10 | **Recompensa grande atada a un hito** (cofre del jefe o la élite, ítem garantizado) | Marca los saltos de poder de la curva y da algo que esperar |
| 11 | **Legibilidad bajo densidad**: personaje, daño entrante y botín distinguibles con cientos de entidades; los efectos propios se pueden atenuar | Es una de las quejas más citadas del género (ver *Legibilidad*). Morir sin ver qué mató rompe la carrera |
| 12 | **Rendimiento estable en el clímax** | El momento de más enemigos es el de más placer; si ahí cae el frame rate, el juego se rompe donde más importa |
| 13 | **Partida con final** (tiempo, oleada final o jefe) y **resumen**: build, daño por arma, tiempo, causa de la muerte | Cierra el loop de partida y alimenta la próxima decisión |
| 14 | **Reintento inmediato** y algo que sobrevive a la derrota (desbloqueo o moneda persistente) | "Una más" necesita que perder no se sienta como tiempo tirado. `15_Muerte_reintento_y_checkpoints` |
| 15 | **Feedback de daño y de nivel**: números de daño, destello, muerte con sonido, fanfarria al subir | Sin eso, ver crecer el build no se siente. `02_Game_feel` |
| 16 | **Ajustes de dificultad y de efectos** (vida, daño o velocidad enemiga; destellos, temblor) | El género castiga a la vista y al pulso; el canon y Brotato los traen |

---

## La curva de poder, en detalle

La relación que gobierna el género no es un número: es **la distancia entre dos curvas**.

```txt
AMENAZA(t)  crece pareja con el tiempo: más enemigos, más vida, roles nuevos, élites
PODER(t)    crece a saltos: cada elección suma poco; una sinergia completa suma mucho

  el jugador vive en la brecha  PODER − AMENAZA
    brecha muy negativa  → muere sin entender por qué      (frustración)
    brecha muy positiva  → la pantalla se limpia sola      (aburrimiento)
    brecha que oscila    → salto de poder, la amenaza lo alcanza, nuevo salto   ← el diseño
```

Lo que dice cada fuente sobre esa oscilación:

- **Cadencia de mejoras.** En el canon llega una mejora cada ~20–30 s (Boger mide ~23 s), con picos ocasionales seguidos de la dificultad que alcanza. Comparado con un diseño por escalones (pocos ítems por partida), la curva se siente continua.
- **Elecciones de bajo riesgo individual.** Una opción rechazada vuelve a aparecer pronto: importa el build, no cada elección. Eso permite muchas elecciones sin parálisis.
- **Varianza de cofres.** Las recompensas grandes tienen varianza alta a propósito; el canon fija los primeros resultados para crear expectativa. Es un patrón de casino: **se identifica, no se optimiza** (ver Límites).
- **El arranque.** Los primeros dos o tres minutos son los más peligrosos para la retención: muy ralo y aburre, muy denso y castiga antes de que exista un build. Es el problema de ajuste más citado por quienes hacen survivors-likes.

**Relación de diseño** (no número suelto): la cantidad de elecciones de una partida es `duración / cadencia`; los lugares disponibles son `armas + pasivos`. Si `elecciones ≫ lugares × niveles por objeto`, el build se completa temprano y la segunda mitad es espera — la queja de "los últimos diez minutos solo esperás que termine". Si `elecciones ≪ lugares × niveles`, el build nunca prende. **El largo de la partida se deriva de estas dos cantidades, no al revés.**

En el canon las cuentas cierran casi exactas, y no parece casual: 30 min a una mejora cada ~23 s dan ≈78 elecciones, y 6 armas × 8 niveles + 6 pasivos × 5 niveles dan 78 niveles de objeto. El build se termina justo cuando termina la partida. (Hay otra estimación, de más de cien elecciones por partida contando suerte y extras, que no está atribuida a una fuente de la lista y no se verificó; el orden de magnitud se sostiene.)

---

## Legibilidad bajo densidad

El género tiene una paradoja propia: **el placer es la saturación y el riesgo es la saturación**. Los efectos visuales abrumadores y los problemas de lectura aparecen entre las fricciones más citadas incluso del juego canónico, y en variantes con efectos llamativos es la crítica principal.

Lo que resuelven los que funcionan:

```txt
JERARQUÍA DE LECTURA (de más a menos importante)
  1. el personaje propio            siempre visible, silueta y color únicos
  2. el daño entrante               proyectiles enemigos y ataques con aviso, en otra paleta
  3. el botín                       recogible, distinguible del daño
  4. los enemigos comunes           masa; se leen por grupo, no de a uno
  5. los efectos propios            los primeros en atenuarse cuando hay conflicto
```

- El **arte de baja definición** (pixel art en 2D, low-poly en 3D) no es solo presupuesto: puede priorizar claridad sobre realismo (destilación propia; Megabonk usa low-poly minimalista, que una reseña atribuye a eficiencia).
- **En 3D** se suman tres problemas que el 2D no tiene: oclusión (la cámara y el relieve tapan), altura (un proyectil alto y uno bajo se ven iguales desde arriba) y escala (lo lejano se achica). Cámara alta y fija, sombra de contacto bajo cada amenaza y paleta por rol son las respuestas. `11_Camara_y_encuadre`
- La opción de **atenuar los efectos propios** es table-stake (16), no un extra.

---

## Juice / game feel

| Evento | Qué tiene que pasar | Por qué |
|--------|---------------------|---------|
| Golpe a un enemigo | destello, número de daño, empuje leve | el daño es la medida del build; sin número no se compara |
| Muerte de un enemigo | estallido corto, sonido seco, el botín sale con impulso | el clic de la masa cayendo es la recompensa continua |
| Recoger botín | sonido agudo y breve, el contador se mueve; con el imán, el botín vuela hacia el jugador | "juntar" tiene que sentirse como cosecha |
| Subir de nivel | pausa, fanfarria, las opciones entran con peso | marca el loop de decisión; es el momento de mayor atención |
| Evolución o sinergia | efecto distinto, nombre nuevo, el arma cambia de forma | es el salto de la curva de poder: tiene que verse como salto |
| Cofre | apertura con suspenso corto | el pico de varianza; sin abusar (ver Límites) |
| Recibir daño | destello en el personaje, sonido grave, inmunidad breve visible | separa "me pegaron" del ruido de la pantalla |
| Jefe | aviso antes de que aparezca, barra de vida propia | es un hito de la curva y un cambio de forma de la amenaza |

**Jerarquía:** recibir daño y subir de nivel están arriba de todo; los golpes propios, abajo. Cuando hay cientos por segundo, el feedback de los golpes propios se agrupa o se limita para no tapar lo de arriba. `02_Game_feel`

---

## Baseline de relaciones

Valores de partida para arrancar un diseño, con la relación que los sostiene. Se ajustan con playtest; lo que no se ajusta es la relación.

| Parámetro | Baseline | Relación que lo sostiene |
|-----------|----------|--------------------------|
| Largo de partida | 10 a 30 min (canon ≈30; Brotato <30; 20MTD ≈20) | `elecciones = duración / cadencia`; ver *La curva de poder* |
| Cadencia de elección | una cada 20–60 s | continua (reloj) o por lote (oleadas) según el eje 2 |
| Opciones por elección | 3 (4 con suerte o en tienda) | más opciones = menos azar y más tiempo de lectura |
| Lugares | ~6 armas + ~6 pasivos (canon); hasta 6 armas (Brotato) | con más lugares, el build tarda más en prender |
| Oleadas (si hay) | ~20 de 20 a 90 s (Brotato) | la duración crece con la oleada; el valle de tienda separa |
| Hitos | élite u horda a mitad de partida; jefe al final | el hito precede a un salto de poder (recompensa) |
| Herramientas de azar | re-tirar con costo creciente; desterrar y saltear limitados | el costo es lo que las hace decisión |
| Meta-progresión | acumulada, chica por partida (canon: el total ronda 2,5× daño y 2× vida) | la dificultad base se balancea **sin** meta |

---

## La densidad es un requisito técnico

En este género la cantidad de entidades en pantalla **es** el diseño: si el motor no la sostiene, el diseño no existe. Por eso entra al libro de experiencia y no solo al `SOL`.

- La escalada del final de partida es el pico de entidades **y** el pico de placer: el frame rate se mide ahí, no en el minuto 1.
- Lo que el género exige del mecanismo — pool de entidades, consulta espacial para colisiones y separación, simulación en un bucle central — vive en `Construccion/02_Colision_y_consulta_espacial` y `Construccion/01_Bucle_de_simulacion`. El libro solo fija la exigencia: **la densidad máxima del diseño se declara antes de diseñar enemigos**, y se mide en la plataforma más débil a la que se apunta (en web, un navegador con un solo hilo).
- Un recurso de diseño que baja el costo técnico: spawnear del lado opuesto a la dirección de marcha y reubicar a los que quedan lejos mantiene la presión con menos entidades vivas.

---

## Antipatrones

- **Clon sin eje.** El loop solo ya no alcanza: el mercado está lleno de copias, y lo que sostiene a cada éxito posterior al canon es **un** eje cambiado con convicción (tienda, apuntado, minado, 3D, tempo).
- **Pared de vida.** La amenaza crece solo en vida y cantidad; no hay roles. El jugador deja de moverse distinto y el juego se vuelve espera.
- **El build se completa a la mitad.** Los lugares se llenan y las elecciones restantes son relleno. Ver la relación de *La curva de poder*.
- **Arranque castigador o vacío.** Muere antes de tener build, o los primeros minutos son un paseo.
- **Pantalla ilegible.** Los efectos propios tapan el daño entrante; muertes sin causa visible.
- **Grind como meta.** La meta-progresión es la única forma de avanzar y la dificultad base es injusta sin ella: la queja de "progresión lenta y repetitiva" aparece en muchas variantes.
- **Caída de rendimiento en el clímax.** El pico de entidades es también el pico de placer; si ahí cae el frame rate, el diseño se rompe donde más importa.
- **Muerte instantánea sin aviso** de un jefe: castiga la clarividencia, no la habilidad.

---

## Definición de Terminado

Checklist específica del género. Se corre **sobre el juego corriendo**, no sobre el código.

```txt
CONTROL Y AMENAZA
[ ] Juego solo moviéndome; si hay apuntado manual, existe la asistencia
[ ] Siempre sé cuánto falta (tiempo o oleada) y veo que la amenaza escala
[ ] Distingo enemigos por rol; hay al menos una élite o horda y un jefe con aviso previo

BOTÍN Y DECISIÓN
[ ] El botín se ve, se distingue del daño y lo tengo que ir a buscar; el radio de recolección se puede mejorar
[ ] Cada elección se hace con el juego en pausa, entre 3–4 opciones, con nivel y efecto visibles
[ ] Si una opción completa una sinergia, la elección lo marca
[ ] Puedo re-tirar, desterrar o saltear (o bloquear), y cuesta algo
[ ] Los lugares son limitados y lo sé antes de elegir

CURVA
[ ] En la primera partida tengo un build reconocible antes de la mitad
[ ] Hay al menos un salto de poder que se ve y se siente, y la amenaza lo alcanza después
[ ] La segunda mitad de la partida todavía tiene elecciones que importan

LEGIBILIDAD Y RENDIMIENTO
[ ] Con la densidad máxima veo mi personaje, el daño que viene y el botín
[ ] Puedo atenuar mis efectos, los destellos y el temblor
[ ] El frame rate en el pico de enemigos se sostiene en el objetivo declarado (fps y entidades máximas, fijados antes de diseñar enemigos) en la plataforma más débil

CIERRE
[ ] La partida termina (tiempo, oleada final o jefe) y muestra el resumen del build y la causa de la muerte
[ ] Reintento en un clic; algo de esta partida queda para la próxima
```

---

## Aplicación

- **Cuándo se abre:** ante cualquier pedido de arena contra hordas con build por elecciones, con ataque automático o no. Producción mapea las table-stakes a `RQ` y **declara el eje que cambia** (si no cambia ninguno, es un clon: decirlo); Game Design arma las dos curvas y la relación duración–cadencia–lugares en `07_Economia_y_balance`; UI/UX toma 2, 4, 5, 8, 11, 13 y 16 como presupuesto mínimo de comunicación; Programación recibe la densidad máxima declarada como restricción de entrada.
- **Qué trae la IA por default:** las 16 table-stakes, los seis ejes con lo que reescribe cada uno, la jerarquía de lectura, la relación de la curva de poder, el baseline de relaciones y la Definición de Terminado.
- **Qué NO decide:** el tema, el roster de armas y enemigos, el eje que cambia, la meta-progresión, ni si hay tienda. El libro dice qué arrastra cada opción; el `RQ` elige.

## Límites

- Es de **experiencia**, no de implementación: pooling, consulta espacial y presupuesto de entidades son del `SOL` y de los libros de Construcción.
- **Cooperativo y multijugador**: no cubiertos (el balance de densidad y legibilidad cambia por completo).
- **Híbridos lejanos** (survivors + rompeladrillos, + cartas, + defensa de base): comparten el loop de decisión pero no el de movimiento; libro aparte si aparecen.
- **Monetización F2P** (variantes móviles con publicidad entre partidas cortas): fuera del libro. Los patrones de casino del género (cofres con varianza, animación de tragamonedas) **se identifican y se miden; no se optimizan** contra el bienestar del jugador (ética de Métricas).
- **Primera persona** (variantes FPS del género): valen el loop y la curva, no la legibilidad cenital.
- Las fuentes de este libro son mayormente reseñas, análisis de terceros y datos de prensa; ninguna es un postmortem técnico del diseñador. Los números sirven como orden de magnitud, no como regla.

---

## Fuentes

- Julien Boger, *The Secret Sauce of Vampire Survivors* — balance de poder (bullet heaven), cadencia de mejoras (~23 s), elecciones de bajo riesgo, topes de 6+6, varianza de cofres, meta-progresión acumulada. https://jboger.substack.com/p/the-secret-sauce-of-vampire-survivors
- *Vampire Survivors banish mechanic* (GMDQ) — re-tirar/desterrar como respuesta al pool que crece. https://gmdq.substack.com/p/vampire-survivors-banish-mechanic
- poncle, página de itch.io de Vampire Survivors (HTML5, Phaser, 31-mar-2021). https://poncle.itch.io/vampire-survivors
- Wikipedia, *Vampire Survivors* — Phaser, inspiración en Magic Survival, versión inicial en itch con poca repercusión. https://en.wikipedia.org/wiki/Vampire_Survivors
- The Outer Haven, reseña de Vampire Survivors — elección de 3 (4 con suerte), evolución arma + pasivo. https://www.theouterhaven.net/2022/10/game-review-vampire-survivors/
- Thomas Gervraud (Blobfish), nota de prensa de Brotato 1.0 — survivor-like + autochess con tienda. https://www.gamespress.com/fr/Brotato-10-Release · ficha de prensa: https://thomasgervraud.com/press/brotato/
- Bloxodes Wiki, *Brotato* — 20 oleadas de 20 a 90 s, materiales como XP y plata, jefe en la 20, peligro y modo infinito. https://bloxodes.com/wiki/brotato
- Brotato Wiki, *Waves* — materiales embolsados al final, tienda, élites y hordas por peligro. https://brotato.wiki.spellsandguns.com/Waves
- Gaming.net, *Best bullet heaven games with manual aiming* — 20 Minutes Till Dawn, Brotato y Soulstone como variantes de apuntado. https://www.gaming.net/best-bullet-heaven-games-with-manual-aiming/
- Vaporlens, resúmenes de reseñas de Steam: Vampire Survivors (fricciones de legibilidad), Halls of Torment (ritmo lento), 20 Minutes Till Dawn (partidas cortas), HoloCure (gratis, plantel). https://vaporlens.app/app/1794680/vampire_survivors.md · https://vaporlens.app/app/2218750/halls_of_torment · https://vaporlens.app/app/1966900/20_minutes_till_dawn.md · https://vaporlens.app/app/2420510/holo_cure_save_the_fans.md
- PC Gamer, *Deep Rock Galactic: Survivor review* y GeekChamp — minar en combate, 2.5D, etapas con jefe. https://www.pcgamer.com/games/roguelike/deep-rock-galactic-survivor-review · https://geekchamp.com/?p=218255
- Lords of Gaming, *Megabonk review* y PC Gamer, *Megabonk review* — 3D con relieve, salto y deslizamiento, elección de 3 con rarezas, low-poly por claridad. https://lordsofgaming.net/2025/10/megabonk-review-a-bonk-tastic-3d-bullet-heaven · https://www.pcgamer.com/uk/games/roguelike/megabonk-review/
- PC Gamer y GamesRadar sobre HoloCure — fan game gratis en itch, plantel de personajes. https://pcgamer.com/this-free-vampire-survivors-clone-has-one-thing-nobody-knew-it-needed-vtubers
- LUMINARK dev journal — densidad de spawn, brecha de velocidad, spawnear opuesto a la marcha y reubicar. https://rfa-devjournal.pages.dev/en/post/devlog-combat-fun
- Edge / GamesRadar, *Vampire Survivors kicked off a game development gold rush* — clones inmediatos y mapas estáticos del canon. https://www.gamesradar.com/games/action/vampire-survivors-kicked-off-a-game-development-gold-rush-but-has-a-legitimately-new-genre-emerged-between-the-cash-ins
