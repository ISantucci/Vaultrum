---
tipo: juego
genero: Cartas
subtipo: Truco argentino online — bazas con apuestas cantadas, 1v1 / 2v2 / 3v3, a 15 o a 30, contra personas o contra la máquina
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 01_Loop_de_experiencia, 03_Definicion_de_terminado, 06_Dificultad_y_curva, 09_Onboarding_y_tutorial, 12_Pacing_y_estructura, 14_UI_HUD_y_menus, 16_Audio_como_gameplay
---

# Libro 14 — Truco online

> Decimocuarto libro del estante de Juegos. Género: Cartas / bazas con apuestas.
> Lo específico: **la tensión del truco no está en la carta, está en el canto.** Es un juego de información oculta donde mentir es la jugada correcta, y una versión online vive o muere por cómo resuelve eso sin una mesa física.
> **IP:** el truco es un juego tradicional; sus reglas son libres. Los nombres de las apps (Truco Blyts, Gran Truco Argentino, Trucazo, Flor de Truco, Truco Argento) son marcas. La baraja española se dibuja propia.
> **Medido:** nada salió de jugar. Fuentes: fichas de tienda y sitios de las apps, consultados el 2026-12-07. Lo demás dice "destilación propia, a calibrar".

---

## Índice del libro

- Loop de experiencia
- Qué hace famoso al truco online
- Reglas núcleo (lo que el motor tiene que saber)
- Table-stakes
- La máquina tiene que mentir
- Juice / game feel
- Duración: la relación, no el número
- Variantes, y qué parte del baseline reescribe cada una
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

```txt
LOOP ATÓMICO    (2–15 s)     tirar una carta, o cantar / querer / no querer
LOOP DE MANO    (≈1–2 min)   repartir 3 cartas → envido → 3 bazas con truco → sumar
LOOP DE PARTIDA (variable)   manos hasta que un lado llega a 15, o a 30 (malas y buenas)
META                         ranking del día, la semana, el mes; copas y torneos; giras
```

**Qué lo hace juego.** El objetivo es llegar primero al puntaje; el obstáculo aceptado es que nadie ve las cartas del otro y todos pueden mentir. Cada canto es una apuesta que el rival acepta o rechaza sin saber. **Dónde vive la tensión:** en el "¿quiero o no quiero?", no en la baza. Una app que resuelve bien las bazas y mal los cantos es un juego de cartas cualquiera.

---

## Qué hace famoso al truco online

| Rasgo | Quién lo muestra |
|---|---|
| Humor y personajes con voz: gauchos, tangueros, porteños, señoras chetas | Truco Blyts; la prensa lo cuenta como clave de su éxito (Aire de Santa Fe) |
| Más de 180 rivales virtuales con personalidad y estrategia propia | Truco Blyts |
| Gira por regiones del país como progresión | Truco Blyts |
| Mano a mano, parejas y de a seis | Blyts, Gran Truco Argentino, Truco Argento, Flor de Truco |
| Señas al compañero que el rival puede "pescar" | Flor de Truco; Blyts |
| Entrar sin registrarse, en segundos | Gran Truco Argentino, Truco Argento |
| Copas de 8, 16 y 32 jugadores todo el día | Gran Truco Argentino |
| Tablas del día, la semana, el mes y de siempre; insignias "para quien sabe mentir" | Flor de Truco |
| Reloj por jugada: si se vence vas al mazo; al tercer vencimiento perdés; si volvés, seguís | Trucazo |
| Mesa privada por código o link; rival de la casa si no hay nadie | Trucazo, Gran Truco Argentino |
| Monetización: una compra única ("Truco Full") y publicidad | Truco Blyts, ficha de App Store |

Truco Blyts lo hizo un equipo de tres en Vicente López y llegó a casi nueve millones de descargas según la prensa. `Aire de Santa Fe` **El principio:** el truco ya lo conocen todos; lo que se elige es **la mesa**: con quién, con qué humor y con qué ceremonia.

---

## Reglas núcleo (lo que el motor tiene que saber)

Resumen funcional para diseño y pruebas; el `GDS` las fija con todos los casos.

- **Baraja española de 40 cartas** (sin 8 ni 9). Tres cartas por jugador.
- **Jerarquía de truco**, de mayor a menor: 1 de espada · 1 de basto · 7 de espada · 7 de oro · los 3 · los 2 · 1 de copa y 1 de oro · los 12 · los 11 · los 10 · 7 de copa y 7 de basto · los 6 · los 5 · los 4.
- **Tres bazas;** gana la mano quien gana dos. Las bazas empatadas (pardas) tienen reglas propias que el motor resuelve: el `GDS` las enumera caso por caso.
- **Envido** (se canta en la primera baza): dos cartas del mismo palo valen 20 + la suma de sus valores (las figuras valen 0); sin dos del mismo palo, vale la carta más alta. Cantos: envido, real envido, falta envido. **La falta envido** vale lo que le falta al que va ganando para terminar la partida (con su variante en malas y buenas). En empate de tantos, gana la mano.
- **Truco → retruco → vale cuatro:** cada nivel sube lo que vale la mano; no querer entrega lo que valía el nivel anterior.
- **Flor** (tres del mismo palo): opcional; la mayoría de las apps arranca **sin flor**.
- **Irse al mazo:** abandonar la mano entregando lo que vale.
- **Mano y pie:** quién empieza y quién cierra, que rota cada mano y decide empates.

---

## Table-stakes

| # | Table-stake | Por qué es obligatorio |
|---|-------------|------------------------|
| T1 | **Reglas argentinas exactas**, con opciones de mesa: a 15 o a 30, con o sin flor (por defecto sin flor) | el jugador de truco detecta una regla mal al primer canto, y no vuelve |
| T2 | **Motor de reglas probado con manos guionadas**: pardas, envido empatado, falta envido, flor, mazo | es la parte que nadie ve y la que más quejas genera si falla |
| T3 | **Cantos como botones claros**, solo los legales en cada momento, con respuesta obligada (quiero / no quiero / subir) | la tensión del juego vive acá |
| T4 | **Contra la máquina**, con dificultades | práctica, y partida cuando no hay nadie |
| T5 | **Mano a mano y en parejas** | las dos formas que todos conocen |
| T6 | **Reloj por jugada y regla de abandono** (vencido → al mazo; reiterado → pierde) y **reconexión** que retoma | sin eso, un rival que se va secuestra la mesa |
| T7 | **Señas en parejas**, que el rival puede pescar | es parte del juego en pareja, no un adorno |
| T8 | **Tanteador legible** con fósforos o porotos, malas y buenas | es como se anota en la mesa real |
| T9 | **Mostrar los tantos** al final de la mano cuando se cantó envido | sin eso, el que perdió el envido no confía |
| T10 | **Mesa privada** por código o link | jugar con los tuyos |
| T11 | **Voz y personalidad** en los cantos | "¡Truco!" escrito no es "¡Truco!" gritado |
| T12 | **Revancha** sin rearmar la mesa | el truco se juega "a la revancha" |

---

## La máquina tiene que mentir

Un rival que solo canta cuando tiene no es un rival de truco: se lo lee en dos manos. Las apps lo resuelven con niveles —uno que juzga a ojo y se equivoca seguido, otros que leen mejor la mano— y Blyts con personalidades, cada una con su estrategia. `Vexply` · `Truco Blyts`

Destilación propia, a calibrar:

```txt
la máquina decide con tres números por nivel:
  cuánto miente         probabilidad de cantar sin tener
  cuánto se asusta      umbral para no querer
  cuánto lee            si usa lo que ya se jugó (cartas vistas, tantos mostrados)
fácil   miente poco y se asusta mucho
difícil miente lo justo y casi no se asusta
```

Cada personaje es una combinación de esos tres, con su voz.

---

## Juice / game feel

- **Orejeo:** levantar la carta de a poco, como en la mesa (Blyts lo tiene).
- **El canto** con voz, burbuja y una pausa breve antes de poder responder: el silencio es parte del canto.
- **La carta golpea la mesa**; la baza ganada se lleva con un gesto.
- **Fósforos** que se suman en el tanteador.
- **El vale cuatro** se siente distinto: sonido, cámara, pausa.
- **"Son buenas"** o el número cantado al mostrar los tantos.

---

## Duración: la relación, no el número

Las fuentes dicen que a 15 es "una partida corta, para unos minutos" (`Vexply`), pero ninguna da minutos. La duración se calcula, no se adivina:

```txt
duración ≈ (puntos objetivo ÷ puntos promedio por mano) × duración promedio de mano
duración de mano ≈ jugadas por mano × tiempo por jugada (con reloj: techo de 15–30 s)
```

Se mide con la máquina contra la máquina antes del `GDS`: miles de partidas simuladas dan la distribución real de duración a 15 y a 30.

---

## Variantes, y qué parte del baseline reescribe cada una

| Variante | Qué reescribe |
|---|---|
| A 30 (malas y buenas) | duplica la duración; la falta envido cambia según estés en malas o en buenas |
| Con flor | suma cantos (flor, contraflor, contraflor al resto) y botones; T3 se rehace |
| En parejas | suma señas (T7) y turno de compañero; el reloj se multiplica por jugadores |
| De a seis / pica-pica | manos alternadas de seis y mano a mano (Flor de Truco); otro libro si se hace |
| Sesión acotada | si el producto sabe cuánto dura la sesión, solo ofrece la partida que entra (ver *Duración*) |

---

## Definición de Terminado

Extiende `03_Definicion_de_terminado`.

```txt
[ ] el motor pasa la batería de manos guionadas (pardas, envidos empatados, falta envido, mazo, flor si aplica)
[ ] solo aparecen los cantos legales en cada momento, y todo canto tiene respuesta
[ ] una partida completa contra la máquina en cada nivel, a 15 y a 30
[ ] una partida completa mano a mano entre dos personas
[ ] reloj vencido → al mazo; abandono reiterado → pierde; reconexión → sigue
[ ] el tanteador coincide con la suma de cada mano, mostrado al final
[ ] revancha sin rearmar la mesa
[ ] (parejas) las señas llegan al compañero y pueden ser vistas por el rival según la regla
```

---

## Aplicación

- **Producción:** decidir antes del `RQ` la mesa por defecto (a 15, sin flor), qué modos entran (1v1, 2v2, contra la máquina) y si la partida cabe en la sesión del producto.
- **Game Design:** el `GDS` fija las reglas con todos los casos de pardas y envido, los niveles de la máquina (tres números) y el reloj.
- **Programación:** motor de reglas puro, sin interfaz, con pruebas automáticas; la máquina juega contra sí misma para medir duración y balance.
- **UI/UX:** botones de canto legales, tanteador de fósforos, señas.
- **Arte y audio:** baraja propia, personajes y voces.

---

## Límites

- No cubre las variantes de otros países (uruguayo con muestra, paulista, venezolano).
- La flor está resumida: si el producto la usa, el `GDS` la completa.
- No se jugó ninguna de las apps: las duraciones y la dificultad se miden con simulación.

---

## Fuentes

Consultadas el 2026-12-07.

- App Store — *Truco Blyts* (Blyts). https://apps.apple.com/app/id732850167
- Blyts — *Truco Blyts*. https://en.blyts.com/truco
- Aire de Santa Fe — *La app de truco que ya es viral*. https://www.airedesantafe.com.ar/ocio/la-app-truco-que-ya-es-viral-n27031
- Gran Truco Argentino — sitio y guía. https://trucogame.com/ · https://trucogame.com/pages/como-jugar-al-truco-argentino
- App Store — *Gran Truco Argentino*. https://apps.apple.com/ar/app/gran-truco-argentino/id6753727331
- App Store — *Flor de Truco*. https://apps.apple.com/us/app/flor-de-truco-truco-argentino/id6837327326
- Trucazo — sitio y preguntas frecuentes. https://www.trucazo.com.ar/
- Truco Argento. https://www.trucoargento.com.ar/
- Vexply — Truco contra la computadora. https://vexply.com/es/games/truco/
- Trucoon — Truco Argentino online. https://trucoon.app/juegos/truco-argentino
- Anotador de Truco. https://anotador-truco.com.ar/
