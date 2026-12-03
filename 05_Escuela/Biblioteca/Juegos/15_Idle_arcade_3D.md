---
tipo: juego
genero: Incremental
subtipo: Idle arcade 3D (hybrid-casual tycoon con personaje que camina, carga pilas y contrata trabajadores)
estado: En la Biblioteca
mision: EST-031_Mision_Incremental_e_idle_arcade
cruza: 14_Incremental_clicker, 05_Fundamentos_de_experiencia_ludica, 07_Economia_y_balance, 09_Onboarding_y_tutorial, 11_Camara_y_encuadre, 12_Pacing_y_estructura, 14_UI_HUD_y_menus, 16_Audio_como_gameplay
---

# Libro 15 — Idle arcade 3D

> Género: incremental espacial. El jugador mueve un personaje en 3D, junta recursos que carga a la vista, los entrega en estaciones, cobra y desbloquea zonas; después contrata trabajadores que hacen lo que él hacía.
> Parte de la matemática se hereda de `14_Incremental_clicker` y parte no: lo declara la sección *Qué se hereda del clicker*. Lo transversal vive en `05_Fundamentos_de_experiencia_ludica`. Acá va lo **específico**: la economía hecha **espacio**, y qué le queda al avatar cuando todo se automatiza.
> **IP:** conceptos destilados + cita. Nunca texto verbatim con copyright.

---

## Índice del libro

- Loop de experiencia
- Qué se hereda del clicker
- Table-stakes
- Qué le queda al avatar
- Juice / game feel
- Baseline de parámetros
- Antipatrones
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

Homa acuñó el nombre en 2021 sobre una estructura simple: juntar, vender y usar la plata para desbloquear zonas que cuestan más y rinden más, en un juego donde **no se puede perder**. El género sumó 47,3 M de descargas en todo 2021 y pasó a más de 60 M por mes en 2024, con My Perfect Hotel (50 M de descargas al año de su lanzamiento, SayGames), Pizza Ready! y Burger Please! entre los más descargados del mundo (Homa; Mobidictum; Udonis; PocketGamer.biz).

```txt
LOOP DE TAREA   (2-10 s)    caminar a la fuente -> la pila crece en la espalda -> caminar a la
                            estacion -> la pila baja -> sale el producto o la plata -> recogerla
LOOP DE ZONA    (1-5 min)   juntar para la pay zone -> pararse encima -> se llena -> zona nueva
                            -> el cuello de botella se mueve -> contratar o mejorar
LOOP DE LOCAL   (30-40 min) todo automatizado y maximo -> local nuevo (el prestigio del genero)
```

El loop es una **cadena de timers que dispara el jugador**: llega el suministro, se convierte, se sirve, se cobra, y el avatar es lo que une los pasos (Rakib Jahan, 2022). Lo que en un clicker es un número, acá es una caminata y una pila.

**Qué lo hace juego y no juguete:** el **cuello de botella visible**. En My Perfect Hotel, a los pocos minutos el mantenimiento desborda al jugador y eso pide la primera contratación (Jurasek, 2023). La decisión es dónde poner el próximo peso —en el avatar, en el staff o en una estación— y el espacio la muestra: la cola que crece señala el eslabón débil.

**Dónde vive la tensión:** en el **dilema de inversión con objetivo a la vista**. My Mini Mart pone una gallina por 50 al lado de un puesto nuevo por 95 (Martinkevich, PocketGamer.biz 2023). El precio pintado en el piso es la pregunta.

---

## Qué se hereda del clicker

El clicker compra cientos de unidades del mismo generador; el idle arcade compra una zona una vez y una mejora en pocos niveles. La matemática no se traslada entera.

| Del `14_Incremental_clicker` | ¿Aplica acá? | Cómo |
|---|---|---|
| Costo creciente contra ingreso | sí | el principio es el mismo |
| r entre 1,07 y 1,15 | **no** | es por unidad de un generador comprado cientos de veces; en una mejora de 5 niveles deja el último en 1,3–1,75× el primero, casi plano. El costo de mejoras y zonas es hipótesis y se fija con el simulador |
| Hitos ×2–×4 en 25/50/100 | **no** | no hay cantidades que contar: el salto lo da la zona nueva |
| Variante contra `07`: sin tope de stock, loop positivo fuerte | sí | sin tope; el loop positivo acá lo da la zona nueva, que rinde más de lo que costó |
| `07`: compra más cara del early en 20–40 min de ingreso | **no para la zona** | las zonas cuestan 1–5 min de ingreso; la compra cara es el local nuevo |
| `08`: menos de 3 min entre recompensas las devalúa | **no aplica en el early** | la zona nueva es recompensa significativa y llega cada 1–5 min; la sostiene que cada una cambia el mapa y el cuello de botella (table-stake 12). Hipótesis: se valida en playtest |
| Moneda de prestigio por ganancias de por vida | **se declara por juego** | el local nuevo de los juegos de referencia rinde más pero no siempre deja un multiplicador permanente: el diseño dice si lo deja |
| Progreso offline y guardado (table-stakes 9 y 10) | sí | igual que en el clicker |

---

## Table-stakes

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| 1 | **Movimiento directo del personaje** sin controles complicados (joystick en móvil; WASD en PC) | El género se entiende en segundos; un control que se aprende ya lo rompió (Udonis; Homa). En PC, My Little Universe usa WASD (Steam) |
| 2 | **Cámara alta e inclinada** que muestra la zona actual e insinúa la próxima sin mostrarlo todo | Amplitud de mapa y curiosidad: el terreno vacío que se ve es el deseo siguiente (MAF; Supersonic) |
| 3 | **Lo que cargás se ve**: pila en la espalda o en las manos, con capacidad legible | El apilado es la satisfacción central del género y también su lenguaje (Udonis; Supersonic) |
| 4 | **Interactuar es estar**: pararse o pasar cerca toma y entrega; no hay botón de acción | Es lo que permite que la tarea dure segundos. Antecedente directo: los pads de los tycoons de Roblox |
| 5 | **El objetivo siguiente siempre señalado** con cuánto falta: precio en el piso, flecha, etiqueta | El jugador nunca pregunta "¿y ahora qué?" (Martinkevich, WN Hub 2023; MAF) |
| 6 | **Primer ciclo guiado en 20–30 s, sin texto**, con no más de ~2 s de caminata en todo el primer ciclo. Primer ciclo = desde que aparece el personaje hasta la primera compra | El tutorial es el loop; correr más de 5 s en el primer ciclo es un error (Martinkevich, WN Hub) |
| 7 | **Cadenas cortas y legibles**: hasta ~3 productos por cadena (fuente → conversor → venta); las cadenas nuevas llegan con los locales nuevos | Más es ruido; lo viejo sigue sirviendo ("no resource left behind", Supersonic 2022) |
| 8 | **Trabajadores contratables** que automatizan lo aburrido, a la vista | Es la transición del género: de hacerlo vos a dirigir (My Mini Mart, MPH) |
| 9 | **Mejoras de velocidad, capacidad y staff con efecto visible** | Una mejora sin cambio visible es el antipatrón documentado de Burger Please (Udonis, 2025) |
| 10 | **Feedback en cada acción**: animación + sonido al juntar, entregar y cobrar; lo cobrable vuela al personaje | El género tiene poca acción: cada acción tiene que sonar (Homa) |
| 11 | **Al avatar le queda un rol** después de automatizar | Ver *Qué le queda al avatar* |
| 12 | **Desbloqueo de zonas por precio** que expande el mapa y mueve el cuello de botella | Es la progresión del género: inflación hecha espacio (Homa) |
| 13 | **Sin derrota dura y sin estado sin salida** | El jugador optimiza, no sobrevive; el fracaso es ir más lento (Homa) |
| 14 | **Estados base**: pausa, opciones, guardado y progreso offline | Hereda del `14_Incremental_clicker`, table-stakes 9, 10 y 14 |

---

## Qué le queda al avatar

El riesgo propio del género es el avatar sin trabajo: en Burger Please el staff hace casi todo y el personaje queda de adorno (Udonis, 2025). Los que funcionaron resuelven con una regla: **lo aburrido se automatiza y lo gratificante queda manual** (Jurasek, 2023).

```txt
cobrar            los empleados no levantan la plata: la junta el avatar (Pizza Ready!, MPH)
cuello de botella el avatar cubre el eslabon que todavia no tiene staff
intervencion      eventos que piden ir: un mayorista, un robo, un VIP con rastro de billetes
                  (My Mini Mart, MPH); la camara viaja al evento
decision          que comprar primero cuando hay dos precios a la vista
```

Cuando el juego tiene un verbo manual fuerte (golpear, cortar, pelear), ese verbo tiene que seguir teniendo destino después de automatizar. Supercent separa el idle arcade *cozy* (optimizar tranquilo) del *hostile* (construir bajo amenaza): en el segundo, el combate es el rol del avatar (Gamigion, 2025). My Little Universe muestra el riesgo inverso: un combate pegado al final se siente agregado (Udonis, 2023).

---

## Juice / game feel

```txt
local nuevo  >  zona nueva  >  contratacion  >  cobro grande  >  entrega  >  recoleccion
```

| Efecto | Qué comunica | Cuidado |
|---|---|---|
| **La pila crece y se balancea al caminar** | cuánto llevás | Altura con tope legible: más alta que el personaje tapa la cámara |
| **La pay zone se llena mientras estás encima** | estás pagando y cuánto falta | El llenado es visible aunque el saldo no alcance: se paga en cuotas |
| **Billetes que vuelan al personaje** | cobraste | Magnetismo con radio: nunca hay que caminar encima de cada billete |
| **Animar cada paso de la cadena** | qué se transforma en qué | Sin animación la recolección confunde o aburre (Martinkevich, WN Hub) |
| **Sonido por acción, más ambiente** | todo está vivo | El género tiene poca acción: cada acción suena y hay audio ambiente (Homa) |
| **La cámara viaja a la zona nueva** | se abrió algo | Breve, y nunca mientras el jugador camina cargado |

**Ruido visual:** My Mini Mart sacó un piso a cuadros porque distraía, y el tacho de basura aparece recién cuando hay sobrante (Supersonic; Martinkevich). El juice no tapa la cola que señala el cuello de botella.

---

## Baseline de parámetros

Estatus como en `14_Incremental_clicker`: **Consenso**, **Consenso (un caso)** o **Hipótesis**.

| Relación | Baseline | Estatus | Fuente |
|---|---|---|---|
| Primer ciclo (aparición → primera compra) | 20–30 s guiado; caminata total ≤ ~2 s | Consenso (un caso) | My Mini Mart (Martinkevich) |
| Repeticiones del loop de tarea para la segunda compra | 2–3 | Consenso (un caso) | My Mini Mart |
| Primera contratación | cuando el jugador ya no da abasto; en MPH, "un par de minutos" | Consenso del disparador; minutos hipótesis | MPH (Jurasek) |
| Capacidad inicial de carga | 1 ítem (avatar y staff), mejorable | Consenso (un caso) | Pizza Ready! (LevelWinner) |
| Mejoras | avatar: velocidad · capacidad · ingreso / staff: velocidad · capacidad · contratar; pocos niveles por mejora | Consenso | Burger Please, Pizza Ready! (5 niveles), Outlets Rush |
| Largo de cadena | ≤ 3 productos; cada local suma 2–3 cadenas | Hipótesis | Martinkevich (WN Hub) |
| Costo de zona nueva | creciente, y la zona rinde más que lo que costó en pocos minutos | Consenso | Homa |
| Local nuevo / prestigio | a los 30–40 min de juego | Consenso (un caso) | My Mini Mart (PocketGamer.biz) |
| Playtime del día 0 | ~20–30 min | Consenso | Homa, Supersonic (1200–2000 s), Pro Builder |
| Cámara | alta e inclinada, mapa amplio; 45–60° desde el piso | Consenso cualitativo; grados hipótesis | Homa, MAF |
| Radio de magnetismo | 1,5–3 anchos de personaje | Hipótesis | sin fuente escrita: observable en los juegos |
| Llenado de pay zone | 1–3 s por tramo de precio, con el saldo bajando a la vista | Hipótesis | sin fuente escrita: observable en los juegos |

**KPIs de mercado** (móvil con adquisición paga; no son baseline de un juego de itch): D1 ≈ 35 % de promedio y 48–52 % en el top 20 de arcade idle en 2022 (Mobidictum, datos de Sensor Tower y Homa); D7 de ese mismo top 20 en 2022 ≈ 7–13 % (GameDev Reports); Pizza Ready! D7 23,7 % (AppMagic vía MAF, otra fecha y otra fuente); umbrales de Homa D1 ≥ 40 % y playtime ≥ 20 min (PocketGamer.biz). Son poblaciones distintas entre sí y distintas del idle general de `14_Incremental_clicker`: no se comparan.

---

## Antipatrones

| Antipatrón | Síntoma observable |
|---|---|
| **Simulador de correr** | el primer ciclo pide caminatas largas y el jugador pasa más tiempo yendo que haciendo |
| **Avatar decorativo** | con todo automatizado el jugador deja el personaje quieto y mira |
| **Mejora invisible** | el jugador compra y no nota diferencia (Burger Please, la hornalla) |
| **Todo de golpe** | cadenas largas y todas las zonas visibles desde el minuto 1 |
| **Una sola estrategia óptima** | siempre conviene lo mismo y la decisión desaparece (Rakib Jahan) |
| **Ruido de piso** | texturas o patrones que compiten con las pilas y los precios |
| **Tratarlo como hypercasual** | sesiones de 3 minutos sin meta: el género vive de playtime largo (Vielliard, Homa) |

---

## Definición de Terminado

```txt
[ ] El personaje se mueve sin aprendizaje: el primer intento lo lleva adonde el jugador quiere, sin instrucciones
[ ] La cámara muestra la zona actual y deja ver al menos una zona por abrir
[ ] Lo que se carga se ve, con su capacidad
[ ] Tomar, entregar y pagar se hacen estando; no hay botón de acción
[ ] El objetivo siguiente está señalado con su precio y cuánto falta, en todo momento
[ ] El primer ciclo se completa en <= 30 s sin texto, con no más de ~2 s de caminata en total
[ ] Cada cadena tiene <= 3 productos y cada eslabón se distingue a simple vista
[ ] El primer trabajador llega cuando el jugador ya no da abasto, y se lo ve hacer la tarea
[ ] Cada mejora cambia algo visible
[ ] Cada acción tiene animación y sonido, y lo cobrable vuela al personaje dentro de un radio
[ ] Pagar una zona la abre en el mapa, y después de abrirla el cuello de botella (la cola más larga) está en otro eslabón
[ ] Con todo automatizado, el avatar sigue teniendo algo que decidir o hacer
[ ] Ningún estado de derrota dura; ningún estado sin salida
[ ] Pausa, opciones, guardado y offline (los de `14_Incremental_clicker`)
```

---

## Aplicación

- **Producción** mapea las 14 table-stakes a `RQ`; la 11 (rol del avatar) es la que no se ve en un prototipo de 5 minutos y la que más se pierde.
- **Level Design** es protagonista: en este género la economía **es** el mapa. Distancias entre fuente, estación y venta, ubicación de las pay zones y orden de apertura salen del `LDS`, con los tiempos de caminata como número.
- **Game Design** cuenta la caminata como costo: el tiempo de una vuelta del loop de tarea es parte de la tasa de una estación.
- **UI/UX** pone casi todo en el mundo (precio en el piso, pila, cola) y deja el HUD para la plata y la meta.
- **Arte** fija la escala contra el personaje y la pila: la altura máxima de la pila define cuánto tapa la cámara.

## Límites

- No cubre la monetización por anuncios que domina el género en móvil (rewarded, interstitials, pack sin anuncios): es modelo de negocio, no diseño.
- No cubre el control táctil en detalle: el joystick flotante se observa en los juegos, pero no hay fuente escrita para los juegos de referencia.
- No cubre los trabajadores que se traban (pathfinding): no hay fuente; queda para el `SOL`.
- La mezcla con un verbo manual fuerte (golpear, pelear) está poco documentada; el caso propio del vault, cuando se consagre, lo extiende.

## Fuentes

- Homa — *Arcade Idle: A new Hybridcasual genre enters the game*, 2021; *Arcade Idle: Creating the new Hybridcasual genre* (Medium, 2022); *5 tips for testing creatives*, 2021. https://www.homagames.com/blog/arcade-idle-a-new-hybridcasual-genre-enters-the-game · https://medium.com/ironsource-levelup/arcade-idle-creating-the-new-hybridcasual-genre-10d7f9dac21f · https://www.homagames.com/blog/arcade-idle-5-tips-for-testing-creatives
- Vielliard, V. (Homa) — *Is idle arcade really dying?*, PocketGamer.biz. https://www.pocketgamer.biz/is-idle-arcade-really-dying-homa-games-victor-vielliard-shares-his-answer-and-advice/
- Supersonic — *How to Ideate and Build a Profitable Idle Arcade Game*, 2022; caso Pro Builder, 2022. https://supersonic.com/?p=82671 · https://supersonic.com/learn/case-studies/pro-builder
- Martinkevich, S. (Azur) — *Under the hood: deconstructing the top idle arcade games*, PocketGamer.biz 2023; *Strengths of the game design of My Mini Mart*, WN Hub 2023. https://www.pocketgamer.biz/under-the-hood-deconstructing-the-top-hypercasual-games · https://wnhub.io/news/game-design/item-40717
- Jurasek, M. — *900 seconds with My Perfect Hotel*, 2023. https://martinjurasek.substack.com/p/900-seconds-with-my-perfect-hotel
- Rakib Jahan — *How Arcade Idle games…*, 2022. https://rakibjahan.substack.com/p/arcade-idle-1
- Udonis (Knezovic, A.) — *Idle Arcade* (2025), *Burger Please* (2025), *My Perfect Hotel* (2025), *My Little Universe* (2023). https://www.blog.udonis.co/mobile-marketing/mobile-games/arcade-idle · https://blog.udonis.co/mobile-marketing/mobile-games/burger-please
- MAF — *Arcade Idle genre*; análisis de Burger Please y Outlets Rush; *Hybrid casual UA strategies*. https://maf.ad/en/blog/arcade-idle-genre/ · https://maf.ad/?p=7652 · https://maf.ad/en/blog/outlets-rush-arcade-idle/
- SayGames — *My Perfect Hotel hits 50M downloads*, 2023. https://say.games/news/my-perfect-hotel-hits-fifty-million-downloads/
- PocketGamer.biz — *The most downloaded mobile games of 2024*. https://www.pocketgamer.biz/the-most-downloaded-mobile-games-of-2024
- Mobidictum — *Arcade idle genre grew by 2050%*, 2022; *Pizza Ready 100M*, 2024. https://mobidictum.com/arcade-idle-genre-grew-by-2050/
- GameDev Reports — *Sensor Tower and Homa Games: arcade idle*, 2022. https://gamedevreports.substack.com/p/sensor-tower-and-homa-games-arcade
- Gamigion — *Inside Supercent*, 2025. https://www.gamigion.com/?p=24750
- LevelWinner — guía de Pizza Ready!, 2023. https://www.levelwinner.com/?p=95172
- Roblox Wiki — *Tycoon* (wiki de usuarios). https://roblox.fandom.com/wiki/Tycoon
- Steam — My Little Universe (controles de PC, 2023). https://store.steampowered.com/app/2328750
