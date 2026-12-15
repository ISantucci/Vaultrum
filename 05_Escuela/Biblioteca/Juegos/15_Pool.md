---
tipo: juego
genero: Deportes / mesa
subtipo: Pool de 8 bolas mobile, por turnos 1v1, con física de bolas, línea guía, potencia y efecto
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 02_Game_feel, 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 14_UI_HUD_y_menus
---

# Libro 15 — Pool

> Decimoquinto libro del estante de Juegos. Género: deportes de mesa por turnos.
> Lo específico: **el tiro no se juega con la bola que embocás, se juega con dónde queda la blanca.** El input es lento y deliberado; la física tiene que ser la misma para los dos jugadores.
> **IP:** el pool de 8 bolas es un juego tradicional. *8 Ball Pool* (Miniclip) es marca y es la referencia mobile.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07; lo demás dice "destilación propia, a calibrar".

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Table-stakes
- Lo que enseña el pay-to-win de 8 Ball Pool
- Juice / game feel
- Duración: la relación
- Variantes
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

```txt
LOOP ATÓMICO    (5–20 s)    apuntar → elegir potencia → (efecto) → tirar → ver rodar
LOOP DE TURNO   (variable)  mientras embocás una tuya sin falta, seguís tirando
LOOP DE PARTIDA (minutos)   romper → asignar lisas o rayadas → limpiar tu grupo → la 8
META                        ranking, revancha, desafíos
```

**Qué lo hace juego.** El objetivo es embocar tu grupo y después la 8; el obstáculo aceptado es la geometría y el rival que te deja mal parado. La tensión vive en el control de la blanca y en no regalar "bola en mano".

---

## Reglas núcleo

- Quince bolas + la blanca. Romper abre la mesa; la primera bola embocada de forma legal asigna lisas o rayadas.
- Embocar una propia sin falta da otro tiro.
- **Faltas:** embocar la blanca, tocar primero una bola ajena o la 8, no hacer que ninguna bola toque banda si no se emboca nada, o que se venza el reloj. La falta pasa el turno con **bola en mano** para el rival. `levelwinner` · `CrazyGames`
- **La 8:** embocarla antes de limpiar tu grupo, o en el mismo tiro que tu última bola, es derrota. `PocketGamer` En niveles altos se canta la tronera de la 8.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| P1 | **Línea guía** que muestra a dónde va la bola objetivo y a dónde la blanca | sin ella el tiro mobile es adivinar; todas las referencias la tienen `PocketGamer` · `App Store` |
| P2 | **Potencia separada del apuntado** (barra o tirar hacia atrás) | apuntar y pegar son dos decisiones `Miniclip` |
| P3 | **Ajuste fino** de la puntería (rueda o arrastre lento) | el dedo es grueso para un grado `Playlah` |
| P4 | **Efecto opcional** según dónde se golpea la blanca | es la herramienta de control de la blanca; por defecto, al centro `Miniclip` |
| P5 | **Reloj por tiro**; si vence, pierde el turno con bola en mano para el rival | sin reloj, el que duda secuestra la mesa `PocketGamer` |
| P6 | **Aviso de falta antes de tirar** (apuntás a una ajena, aviso en rojo) | evita la falta por distracción `CrazyGames` |
| P7 | **Bola en mano** visible y arrastrable | es el premio de la falta |
| P8 | **Física determinista**: mismas entradas, mismo resultado | equidad entre teléfonos y validación de tiros en el servidor (destilación propia) |
| P9 | **Revancha** sin rearmar | ritual del bar |
| P10 | **Desafío individual** (embocar todo lo posible contra reloj, rachas) | se juega sin rival `CrazyGames` |

---

## Lo que enseña el pay-to-win de 8 Ball Pool

En 8 Ball Pool los tacos comprados alargan la línea guía, suman potencia, control del efecto o tiempo de tiro. `iMore` · `Miniclip` Es la queja clásica del género. **En un juego competitivo, el taco es cosmético**: misma física, misma guía y mismo reloj para todos.

---

## Juice / game feel

- El rodar de las bolas con sonido de paño y choque seco entre bolas.
- La bola que duda en la boca de la tronera.
- Cámara que acompaña sin marear.
- La 8 embocada con pausa y festejo.
- Háptica al tirar, proporcional a la potencia.

---

## Duración: la relación

```txt
duración ≈ tiros totales × (tiempo de apuntar + tiempo de rodar)
tiros totales ≈ 15 bolas ÷ embocadas por tiro promedio + faltas y fallos
```

El reloj que se acelera a medida que embocás (lo hace 8 Ball Pool `PocketGamer`) es la palanca para acotar la partida. Se calibra con dos bots.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| Desafío de N tiros (individual) | sin rival ni faltas de turno: puntaje por embocadas y rachas |
| 9 bolas | orden obligatorio de bolas; partida más corta |
| Mesa vertical | el rectángulo de la mesa ocupa la pantalla en vertical: la guía y la potencia van en la franja inferior |

---

## Definición de Terminado

```txt
[ ] partida completa 1v1 con romper, asignación de grupo, faltas, bola en mano y la 8
[ ] la misma secuencia de tiros da el mismo resultado en dos teléfonos distintos
[ ] reloj vencido → turno al rival con bola en mano
[ ] aviso de falta antes de tirar
[ ] desafío individual con puntaje
[ ] revancha
```

---

## Aplicación

- **Game Design:** reglas, faltas, reloj y su aceleración, parámetros físicos.
- **Programación:** física determinista propia (no la física general del motor, que no garantiza el mismo resultado en todos los dispositivos); el servidor valida tiros.
- **UI/UX:** guía, potencia y efecto en la franja del pulgar; confirmar el tiro en dos pasos si el entorno mueve el teléfono.

---

## Límites

- No cubre billar a tres bandas ni snooker.
- La física es destilación: rozamiento, rebote y efecto se calibran jugando.

---

## Fuentes

Consultadas el 2026-12-07.

- PocketGamer — *8 Ball Pool: your quick-start guide*. https://www.pocketgamer.com/8-ball-pool/8-ball-pool-your-quick-start-guide-to-potting-like-a-pro
- Miniclip — controles y efectos. https://support.miniclip.com/hc/en-us/articles/35451942766865-Basic-Controls-Improving-your-skills-8-Ball-Pool · https://support.miniclip.com/hc/en-us/articles/35451960569361-Advanced-Plays-Spins-8-Ball-Pool
- App Store — historia editorial sobre 8 Ball Pool. https://apps.apple.com/us/story/id1562114122
- CrazyGames — *8 Ball Pool*. https://www.crazygames.com/game/8-ball-pool-wyr
- Playlah — reglas. https://playlah.helpshift.com/hc/en/3-playlah/faq/33-8-ball-pool
- iMore — consejos de 8 Ball Pool. https://www.imore.com/8-ball-pool-6-tips-and-hints-beginners
- LevelWinner — guía. https://www.levelwinner.com/?p=55525
