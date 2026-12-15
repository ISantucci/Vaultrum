---
tipo: juego
genero: Puzzle
subtipo: Sudoku de solución única, mini 6×6 y clásico 9×9, mismo tablero para todos y ranking por tiempo
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 12_Pacing_y_estructura, 14_UI_HUD_y_menus
---

# Libro 17 — Sudoku

> Decimoséptimo libro del estante de Juegos. Género: Puzzle lógico.
> Lo específico: **un sudoku justo tiene una sola solución y se resuelve sin adivinar.** Todo lo demás —dificultad, ranking, duración— sale de cómo se elige el tablero.
> **IP:** las reglas son libres; "Sudoku" es de uso general. Los tableros publicados por terceros no se copian: se generan.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Qué enseñó el Mini Sudoku de LinkedIn
- Table-stakes
- Dificultad: la relación
- Juice / game feel
- Variantes
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

```txt
LOOP ATÓMICO    (2–15 s)    mirar fila, columna y caja → deducir → poner un número
LOOP DE PARTIDA (2–3 min en 6×6; bastante más en 9×9)
META                        mismo tablero para todos → tiempo → posición → racha
```

**Qué lo hace juego.** El objetivo es completar la grilla; el obstáculo aceptado es la lógica. La tensión está en el atasco y en el momento en que una deducción destraba todo.

---

## Reglas núcleo

- 6×6: números del 1 al 6, cajas de 2×3. 9×9: del 1 al 9, cajas de 3×3.
- Cada fila, columna y caja contiene cada número una sola vez. `The Word Finder`

---

## Qué enseñó el Mini Sudoku de LinkedIn

- Lo hizo con Nikoli y con un tricampeón mundial: grilla de 6×6, solución única, resoluble por lógica. `The Word Finder`
- Está pensado para resolverse en 2–3 minutos de promedio, con dificultad que sube de lunes a domingo. `Design Compass`
- Trae racha, ranking y ranking de grupo. `Trend Hunter`
- Se reporta que millones lo juegan cada día y que 82% vuelve a la semana. `Design Compass`

**El principio:** el sudoku chico, diario y comparado entra en una pausa y genera hábito.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| S1 | **Solución única, resoluble sin adivinar** | si hay que adivinar, el ranking premia la suerte |
| S2 | **Dificultad medida** por las técnicas que hacen falta, no por la cantidad de pistas | ver *Dificultad* |
| S3 | **Input de dos toques**: celda + teclado numérico grande | una mano, de pie |
| S4 | **Resaltar** fila, columna, caja y los números iguales | reduce la carga de memoria |
| S5 | **Notas (lápiz)** opcionales | técnica básica del jugador habitual |
| S6 | **Deshacer** | error de dedo |
| S7 | **Mismo tablero para todos** en la ventana + ranking por tiempo | comparación justa |
| S8 | **Errores con costo claro** en modo competitivo (penalidad de tiempo, o se marcan al terminar) | si el juego avisa cada error, deja de ser deducción |
| S9 | **Pausa que oculta el tablero** | si no, la pausa es tiempo gratis para pensar (destilación propia) |
| S10 | **Generador o banco verificado** por un solucionador antes de publicar | garantiza S1 y S2 |

---

## Dificultad: la relación

```txt
dificultad = la técnica más difícil que el solucionador necesita para terminar
             (únicos desnudos < únicos ocultos < pares < …), no el número de pistas
```

Un tablero con pocas pistas puede ser fácil y uno con muchas, difícil. El solucionador propio califica cada tablero antes de que llegue a un jugador.

---

## Juice / game feel

- Completar una fila, columna o caja da un destello corto.
- El último número dispara la resolución con animación y el tiempo.
- Sonido suave al poner un número; nada estridente.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| 6×6 | duración de 2–3 min; técnicas básicas alcanzan |
| 9×9 | duración larga: en una sesión acotada se ofrece solo si alcanza |
| Contra reloj por niveles | la dificultad sube en la semana como en LinkedIn |

---

## Definición de Terminado

```txt
[ ] todo tablero publicado pasó por el solucionador: solución única, dificultad calificada
[ ] dos jugadores en la misma ventana tienen el mismo tablero
[ ] la pausa oculta el tablero
[ ] notas, deshacer y resaltado funcionan
[ ] el tiempo final coincide con el del servidor
```

---

## Aplicación

- **Game Design:** tamaño por sesión, regla de errores, puntaje.
- **Programación:** generador + solucionador que califica; el servidor guarda los tableros de cada ventana.
- **UI/UX:** teclado en la franja del pulgar; celdas grandes en 6×6.

---

## Límites

- No cubre variantes (Killer, Samurai, irregulares).

---

## Fuentes

Consultadas el 2026-12-07.

- The Word Finder — *LinkedIn Mini Sudoku*. https://www.thewordfinder.com/linkedin-games-hub/mini-sudoku-hints/
- Design Compass — *LinkedIn Launches Sudoku Mini Game*. https://designcompass.org/en/2025/08/14/linkedin-minigame-sudoku/
- Trend Hunter — *Mini Sudoku by Nikoli*. https://www.trendhunter.com/trends/nikoli
- Business Standard — *LinkedIn and Nikoli bring a twist to Sudoku*. https://www.business-standard.com/technology/tech-news/linkedin-and-nikoli-bring-a-twist-to-sudoku-with-bite-sized-daily-puzzles-125081400700_1.html
