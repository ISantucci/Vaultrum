---
tipo: juego
genero: Social / Party
subtipo: Plataforma social de minijuegos mobile — sala en vivo con chat (Plato), reto diario de grupo (playus) y, sin referente estudiado, proximidad en tránsito
estado: En la Biblioteca
mision: EST-025_Mision_Social_de_minijuegos
cruza: 01_Loop_de_experiencia, 02_Game_feel, 03_Definicion_de_terminado, 08_Progresion_y_recompensa, 09_Onboarding_y_tutorial, 10_Input_y_respuesta, 12_Pacing_y_estructura, 14_UI_HUD_y_menus, 17_Scope_prototipado_y_cierre
---

# Libro 13 — Social de minijuegos

> Decimotercer libro del estante de Juegos. Género: Social / Party mobile.
> Lo **transversal** vive en los Fundamentos. Acá va lo **específico**: en este género el juego no es el producto. **El pique entre personas es el producto**; los minijuegos son la excusa para tenerlo.
> **IP:** *Plato* (Plato Team Inc.) y *playus* (Dapps Pte. Ltd.) son marcas. Las mecánicas no. Un juego del género va con nombre, arte y catálogo propios.
> **Medido:** nada de este libro salió de jugarlos. Los datos son de fichas de tienda, prensa y agregadores consultados el 2026-12-07. Las cifras de agregadores (instalaciones, usuarios activos, ingresos) son **estimaciones de terceros**. Lo demás dice "destilación propia, a calibrar".

---

## Índice del libro

- Las dos formas del género
- Loop de experiencia
- Qué les trajo éxito
- Dónde fallan
- Table-stakes
- Variante C — proximidad en tránsito
- Juice / game feel
- El minijuego del género
- Puntos de temporada: la relación, no el número
- Baseline de parámetros
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Las dos formas del género

| | **A — Sala en vivo** (Plato) | **B — Reto de grupo** (playus) |
|---|---|---|
| Unidad social | el chat: 1:1, grupos, salas públicas | el grupo privado de amigos |
| Partida | multijugador en vivo o por turnos | un minijuego de ~1 min que cada uno juega solo |
| Contra quién | contra los que están en la partida | contra el puntaje del grupo en el mismo juego |
| Sincronía | en vivo, con jugadas que también viajan como mensajes | asíncrono puro |
| Catálogo | más de 50 juegos, casi todos clásicos de mesa y cartas | un juego nuevo por día |
| Gente que necesita | masa crítica para emparejar desconocidos | funciona con dos amigos |
| Meta | ranked, torneos semanales, cosméticos | temporada mensual con corona; después, rankings globales y vestuario de avatar |

**La decisión que separa las dos formas es la sincronía**, y es la primera que toma Producción: arrastra la arquitectura entera (servidor autoritativo en vivo contra envío de puntaje) y el riesgo de liquidez.

---

## Loop de experiencia

```txt
A — SALA EN VIVO
LOOP ATÓMICO    (2–20 s)     jugada o turno → respuesta del rival → se ve en el chat
LOOP DE PARTIDA (2–15 min)   partida → resultado → revancha o volver al chat
LOOP DE SESIÓN  (abierto)    chat → partidas → chat: la conversación sostiene la sesión
META                         ranked, torneos semanales, cosméticos

B — RETO DE GRUPO
LOOP ATÓMICO    (≈1 min)     un intento del minijuego del día
LOOP DE PARTIDA (≈3 min)     los intentos del día → el mejor cuenta → posición en el grupo
LOOP DE SESIÓN  (1 por día)  jugar → mirar la tabla → cargar al grupo → volver mañana
META            (1 mes)      puntos acumulados → corona → la tabla vuelve a cero
```

**Qué lo hace juego.** En A, el objetivo lo pone cada juego clásico y la tensión vive en el rival humano, que encima conocés. En B, el objetivo es el mejor puntaje del grupo hoy; el obstáculo aceptado es que los intentos son pocos; la tensión vive en el último intento y en ver, durante el día, quién te pasa.

B es pariente directo de `11_Wordle` —el mismo contenido para todos y escasez diaria— con dos cambios: la habilidad es motriz y no de deducción, y la comparación ocurre dentro de un grupo cerrado y no en público.

---

## Qué les trajo éxito

### Plato

Salió en beta pública en diciembre de 2016 con 11 juegos; lo fundaron ex Yahoo! Games y levantó una semilla de unos US$3M. `PocketGamer.biz, 2016` AppGoblin estima 17M de instalaciones en iOS y 4,74★ sobre 339K calificaciones. `AppGoblin`

1. **Chat primero, juego después.** Se presenta como mensajero, no como tienda de juegos. Una reseña cuenta una partida de Werewolf entre 7–9 amigos en un colectivo, por chat porque no podían hablar en voz alta. `App Store, reseñas`
2. **Fricción cero.** No pide registro, email ni teléfono, y los juegos no se descargan aparte. `App Store` · `Hired`
3. **Reglas que ya sabés.** Un catálogo de clásicos (ajedrez, pool, ludo, ocho loco, damas) es onboarding gratis.
4. **Sincronía y asincronía a la vez.** Cada jugada viaja también como mensaje, así que no hace falta coincidir para jugar. `CB Insights`
5. **Monetización que no molesta.** Compras mayormente cosméticas y anuncios escasos; las reseñas lo nombran como razón para quedarse. `App Store, reseñas`
6. **Competencia con estructura.** Partidas rankeadas, torneos semanales y tablas. `App Store`
7. **Lanzó chico.** Once juegos, no cincuenta.

### playus

Salió en Google Play el 9 de diciembre de 2025; tiene más de 1M de instalaciones, 4,8★ con unas 7.300 reseñas, y estuvo #11 en juegos gratis de España. `IndieTower`

1. **Un minuto por día.** El costo de entrada más bajo posible: cabe en un café o en un viaje.
2. **El mismo juego para todos.** Comparable, y por eso es tema de conversación del día.
3. **El grupo privado es el motor de crecimiento.** Para que tenga gracia hay que invitar; se entra por código o por QR. `App Store` · `Mediavida`
4. **Escasez.** Pocos intentos: cada uno importa y no hay grind.
5. **Temporadas con final.** La tabla vuelve a cero, todos tienen chance de nuevo, y alguien se lleva la corona.
6. **Novedad diaria.** La razón para volver es que hoy hay otro juego.
7. **No necesita masa crítica.** Con dos personas ya funciona.
8. **Público amplio.** La prensa lo describe como fenómeno en familias y grupos de trabajo. `tuexperto, 2026`
9. **La meta llegó después del núcleo.** Rankings globales mensuales, perfiles públicos y un avatar con prendas nuevas cada día aparecen en versiones de octubre y noviembre de 2026, casi un año después del lanzamiento. `IndieTower, historial iOS` Primero el pique, después la economía.

### El principio común

Los dos venden **pique con gente que conocés**. Por eso las table-stakes del género son sociales antes que mecánicas: un minijuego mediocre con buen pique sobrevive; uno excelente sin nadie contra quien medirse, no.

---

## Dónde fallan

Lo que repiten las reseñas de Plato. `App Store, reseñas`

| Falla | Lo que enseña |
|---|---|
| Lag, congelamientos, desconexiones | el costo no es la partida perdida: es la vergüenza de haber recomendado la app a los amigos |
| Gente que se va a mitad de partida, sin botón de rendirse | toda partida multijugador necesita qué pasa cuando alguien se va |
| Trolls y spam; piden moderadores | chat abierto con desconocidos es un producto aparte |
| Sesgo percibido en juegos de dados | si hay azar, tiene que ser verificable |
| Cada vez cuesta más emparejar con gente del mismo idioma | la forma A depende de la masa crítica; AppGoblin marca instalaciones en baja |
| Falta revancha con el mismo grupo | volver a jugar no puede costar rearmar la sala |
| Juegos complejos sin tutorial con bots | el clásico no se explica solo cuando no es tan clásico |

---

## Table-stakes

### Comunes a las dos formas

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| 1 | **Del ícono a jugar con alguien en menos de 60 s, sin registro obligatorio** (alias + avatar) | Plato lo hizo bandera; cada pantalla antes del primer pique pierde gente |
| 2 | **Invitar por link que abre directo el grupo o la sala**, más código o QR | la unidad de crecimiento es el grupo |
| 3 | **Identidad persistente del grupo** (nombre, miembros) | sin ella no hay rivalidad que dure |
| 4 | **Resultado comparado apenas termina el intento**, sin navegar | el momento de verdad del género es "¿cómo me fue contra ellos?" |
| 5 | **Un canal para cargar al otro** (chat o reacciones) | el pique se comenta; si no hay canal, se va a otra app y no vuelve |
| 6 | **Reglas entendibles en 5 s, o ya conocidas** | onboarding gratis |
| 7 | **Equidad**: misma semilla para todos, azar verificable, puntaje validado en el servidor | la percepción de sesgo destruye la confianza |
| 8 | **Tolerancia de red**: reconexión, puntaje que se guarda sin señal y sube después, partida que sobrevive al que se va | es la queja número uno de Plato |
| 9 | **Revancha o volver a jugar sin rearmar** | reseñas de Plato |
| 10 | **Reportar, bloquear y salir**; nada de chat libre con desconocidos sin moderación | Plato lo sufre |
| 11 | **Notificaciones con propósito, y pocas**: reto nuevo, te pasaron, cierra la temporada | destilación propia |
| 12 | **Monetización no invasiva, o ninguna en la primera entrega** | Plato: valorado en reseñas |
| 13 | **Datos mínimos y política de privacidad publicada** | las tiendas la exigen; Plato la vende como valor |

### Forma B — reto de grupo

| # | Table-stake | Por qué |
|---|-------------|---------|
| B1 | Un juego por ventana, el mismo para todos, con reseteo a hora clara | comparabilidad |
| B2 | Intentos limitados; cuenta el mejor | escasez |
| B3 | Unos 60 s por intento | costo de entrada |
| B4 | Tabla de la ventana y tabla de temporada; la temporada suma por posición | ver *Puntos de temporada* |
| B5 | Temporada con final, ganador visible y vuelta a cero | meta con cierre |
| B6 | Calendario de contenido: N minijuegos rotando, nunca el mismo dos ventanas seguidas | novedad |
| B7 | Resultado compartible fuera de la app, sin spoilers | heredado de `11_Wordle`; **no observado** en playus |

### Forma A — sala en vivo

| # | Table-stake | Por qué |
|---|-------------|---------|
| A1 | Sala con mínimo de jugadores; si no se llena, arranca con bots | nadie espera una sala vacía |
| A2 | Turnos con reloj y jugada automática; rendirse | el que se va no secuestra la partida |
| A3 | Mirar una partida desde el chat | el espectador es el próximo jugador |
| A4 | Emparejar con desconocidos solo con masa crítica | sin ella, la espera mata la sesión |

---

## Variante C — proximidad en tránsito

Jugadores que comparten un espacio físico en movimiento: el mismo vehículo, la misma línea. **Ningún juego estudiado lo hace.** Esta sección es destilación propia y se calibra jugando arriba del vehículo.

| # | Table-stake | Por qué |
|---|-------------|---------|
| C1 | **Funciona con un solo jugador**: si no hay nadie cerca, se compite contra la huella de otros (puntajes del mismo lugar o línea en la ventana) | la proximidad es un premio, no un requisito; si fuera requisito, al principio no habría juego (la lección de liquidez de Plato) |
| C2 | **La sesión se ajusta a lo que falta del trayecto**: no se ofrece una partida que no termina | el trayecto es el reloj del juego |
| C3 | **Interrumpible**: pausa sola y conserva el puntaje si la partida se corta (bajada, frenada, sin señal) | el viaje manda |
| C4 | **Una mano, de pie**: vertical, toques grandes, nada de inclinación, audio opcional | la otra mano va en el pasamanos y el vehículo mueve el teléfono |
| C5 | **Ubicación con el mínimo privilegio**: solo con la app abierta, explicada antes de pedirla; nunca se muestra a otro dónde está alguien | dato personal sensible |
| C6 | **Anonimato entre desconocidos cercanos**: alias por viaje, sin chat libre (solo reacciones predefinidas), sin fotos | saber que *alguien de este vehículo* juega no puede convertirse en saber *quién es*. Crítico si hay menores |
| C7 | **"Mismo vehículo" por convergencia, no por un punto**: misma línea + poca distancia + velocidad y rumbo parecidos, sostenidos en el tiempo | un punto GPS solo confunde al de la vereda o al de otro vehículo en el semáforo |
| C8 | **Avisar el final del trayecto antes de que llegue** | la app compite por la atención de alguien que tiene que bajarse |

---

## Juice / game feel

- **La revelación del resultado** es el momento más importante: animar la posición (subís, bajás, empatás).
- **"Te pasaron"**: aviso y flecha en la tabla.
- **Corona** de temporada visible en el avatar.
- **Háptica** en cada toque del minijuego.
- **Cuenta regresiva compartida** (3-2-1) cuando se juega en vivo: todos arrancan juntos.
- Cada minijuego pasa `02_Game_feel` en miniatura: toque → respuesta perceptible al instante.

---

## El minijuego del género

```txt
duración      30–75 s
regla         una, y una sola acción (tocar, mantener, deslizar)
enseña        en los primeros 3 s, sin texto o con una línea
puntaje       techo alto y piso visible: nadie saca cero, el mejor se despega
semilla       determinista: misma semilla, mismo contenido para todos
variación     la semilla cambia el contenido: el mismo juego otro día no es idéntico
```

---

## Puntos de temporada: la relación, no el número

Cada minijuego tiene su escala (metros, aciertos, segundos), así que **el puntaje crudo no se suma entre juegos**. La temporada suma **puntos por posición** en cada ventana:

```txt
puntos(ventana) = jugadores_en_la_ventana − posición + 1        si jugó
puntos(ventana) = 0                                              si no jugó
```

El último que jugó saca 1 y el que no jugó saca 0: **jugar siempre suma más que no jugar**. Eso premia la constancia, que es lo que una forma diaria necesita. Destilación propia, a calibrar: con grupos de tamaños muy distintos, la fórmula se normaliza (posición relativa) antes de comparar entre grupos.

---

## Baseline de parámetros

| Parámetro | Valor inicial | De dónde |
|---|---|---|
| Duración de intento | 45–75 s | playus: "1 minuto" |
| Intentos por ventana | 1–3 | las fichas de playus hablan de "un tiro por día" y de "intentos limitados" |
| Ventana (forma B) | 1 día | playus |
| Temporada | 1 mes | playus |
| Catálogo al lanzar | unos 10 juegos | Plato lanzó con 11 |
| Del ícono al primer pique | menos de 60 s | destilación propia |
| Filas legibles de tabla sin desplazar | unas 10 | destilación propia |

---

## Definición de Terminado

Extiende `03_Definicion_de_terminado`; no la reemplaza.

```txt
[ ] instalar → jugar con otra persona en menos de 60 s, sin registrarse
[ ] el link de invitación abre el grupo correcto, también en un teléfono sin la app
[ ] al terminar un intento, el jugador ve su posición contra el grupo sin navegar
[ ] cortar la red durante un intento no pierde el puntaje
[ ] ventana y temporada cierran solas a su hora, con ganador visible, y arranca la siguiente
[ ] dos jugadores en la misma ventana juegan el mismo contenido
[ ] reportar, bloquear y salir funcionan
[ ] (C) con un solo jugador en el trayecto, hay contra quién competir
[ ] (C) nadie puede ver la ubicación ni identificar a otro jugador cercano
```

---

## Aplicación

- **Producción.** La primera pregunta es qué forma (A, B, C o mezcla): decide arquitectura y riesgo de liquidez. Con equipo chico y sin masa crítica, B —o C apoyada en B— antes que A.
- **Game Design.** Cada minijuego cumple *El minijuego del género*; la temporada usa la relación de puntos.
- **UI/UX.** El resultado comparado es la pantalla que más importa: el presupuesto de comunicación arranca ahí.
- **Métricas.** Retención D1/D7 por grupo, tamaño de grupo, invitaciones por jugador, porcentaje de ventanas jugadas.
- **Programación.** La forma A pide servidor autoritativo en vivo; la B, envío de puntaje validado y reloj de servidor; la C suma ubicación y agrupamiento.

---

## Límites

- No cubre chat de voz ni economía de tienda y monedas.
- No cubre juegos de cartas en vivo como sistema: si un producto los suma, cada uno pide su libro.
- La variante C no tiene referente: es hipótesis hasta el primer playtest arriba del vehículo.
- Las cifras de agregadores son estimaciones, no datos de las empresas.

---

## Fuentes

Consultadas el 2026-12-07.

- App Store — *Plato: Fun Multiplayer Games*, ficha y reseñas. https://apps.apple.com/us/app/id1054747306
- PocketGamer.biz — *Plato launches public beta* (2016). https://www.pocketgamer.biz/plato-launches-public-beta/
- Alven — portfolio, historia de Plato. https://alven.co/portfolio/plato
- CB Insights — Plato Team. https://www.cbinsights.com/company/plato-team
- Hired — Plato. https://hired.com/company/plato
- AppGoblin — Plato, estimaciones. https://appgoblin.info/apps/1054747306
- App Store — *playus*. https://apps.apple.com/us/app/playus-daily-group-challenge/id6754755269 · España: https://apps.apple.com/es/app/playus-minijuegos-arena/id6754755269
- IndieTower — playus en Google Play. https://indietower.com/apps/android/club.playus · historial iOS: https://indietower.com/apps/ios/6754755269
- Malavida — playus para Android. https://www.malavida.com/es/soft/playus/android/
- Mediavida — grupo de PlayUs. https://www.mediavida.com/foro/juegos-movil/playus-minijuegos-diarios-grupo-mediavida-739602
- tuexperto — *En qué consiste la app playus…* (2026-05-05); se leyó solo el resumen del buscador. https://www.tuexperto.com/2026/05/05/en-que-consiste-la-app-playus-el-minijuego-competitivo-que-triunfa-en-familias-y-grupos-de-trabajo/
