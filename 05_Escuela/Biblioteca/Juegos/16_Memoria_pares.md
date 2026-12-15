---
tipo: juego
genero: Puzzle
subtipo: Memoria de pares (Concentration): grilla boca abajo, dar vuelta dos, individual por movimientos y tiempo o versus por turnos
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 02_Game_feel, 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 14_UI_HUD_y_menus
---

# Libro 16 — Memoria (pares)

> Decimosexto libro del estante de Juegos. Género: Puzzle de memoria.
> Lo específico: **el juego entero vive en el medio segundo en que las dos cartas quedan a la vista.** Si ese tiempo está mal, el juego es injusto o aburrido.
> **IP:** juego tradicional (Concentration, Memory, Pairs, Pexeso). "Memotest" puede ser marca registrada en Argentina: no usar el nombre sin chequear.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Table-stakes
- Juice / game feel
- Duración: la relación
- Variantes
- Baseline de parámetros
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

```txt
LOOP ATÓMICO    (1–3 s)     dar vuelta una → dar vuelta otra → par o no par
LOOP DE PARTIDA (1–3 min)   hasta encontrar todos los pares
META                        menos movimientos, menos tiempo, mejor posición
```

**Qué lo hace juego.** El objetivo es limpiar la grilla; el obstáculo aceptado es la memoria propia. La tensión crece con el tablero: al principio se adivina, al final se recuerda.

---

## Reglas núcleo

- Cartas boca abajo en grilla; se dan vuelta dos por movimiento.
- Si son pareja quedan a la vista; si no, vuelven tras un instante. `Wikipedia` · `GitHub mdevworks`
- Se gana al encontrar todas. Un juego perfecto son N movimientos para N pares. `DEV, Ultimate Tools`
- **Versus clásico:** por turnos; quien encuentra un par sigue jugando; gana quien junta más pares.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| M1 | **Tiempo de vista del segundo par** fijo y suficiente antes de volver | demasiado corto es injusto; demasiado largo regala la memoria |
| M2 | **Bloqueo de entrada** mientras hay dos cartas abiertas | evita la tercera carta por toque rápido (destilación propia) |
| M3 | **Contador de movimientos y tiempo** visibles | son el puntaje `GitHub keilalily` |
| M4 | **Mismo mezclado para todos** (semilla) cuando se compite | si no, la suerte decide |
| M5 | **Caras distinguibles sin color**: forma + dibujo | accesibilidad y bondi con sol en la pantalla |
| M6 | **Tamaños de grilla** para regular duración y dificultad | 4×4 = 8 pares, 4×6 = 12, 6×6 = 18 `DEV, Ultimate Tools` |
| M7 | **Versus: acertar repite turno** | es la regla que todos conocen |
| M8 | **Resultado comparado al terminar** | el momento de verdad del género social |

---

## Juice / game feel

- Volteo con giro 3D corto y sonido distinto para par y no par.
- El par encontrado "salta" y queda marcado.
- Racha de pares seguidos con aviso (algunas versiones dan tiempo extra por racha `Chrome Web Store, Memory Master`).
- Vista previa de toda la grilla al empezar, unos segundos (variante `MobyGames`).

---

## Duración: la relación

```txt
duración ≈ movimientos × (tiempo de dos toques + tiempo de vista)
movimientos: entre N (perfecto) y bastante más; en 4×4 la gente suele terminar en 14–22  (DEV, Ultimate Tools)
```

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| Contra reloj | puntaje por tiempo restante |
| Precisión | puntaje por errores mínimos `App Store, Memory` |
| Vista previa | suma memoria inicial; acorta la partida |
| Versus por turnos | M7; el reloj es por turno |
| Carrera con misma semilla | M4; se compara movimientos y tiempo |

---

## Baseline de parámetros

| Parámetro | Valor inicial | De dónde |
|---|---|---|
| Grilla para 1–3 min | 4×4 o 4×6 | fuentes de grillas + destilación |
| Tiempo de vista del no-par | a calibrar (orden de un segundo) | destilación propia |
| Puntaje | menos movimientos primero, tiempo desempata | `DEV, Ultimate Tools` |

---

## Definición de Terminado

```txt
[ ] no se puede abrir una tercera carta con dos abiertas
[ ] movimientos y tiempo correctos al final
[ ] dos teléfonos con la misma semilla tienen la misma grilla
[ ] versus: acertar repite turno; gana quien junta más
[ ] las caras se distinguen en escala de grises
```

---

## Aplicación

- **Game Design:** grilla, tiempo de vista, puntaje, modos.
- **Arte:** juego de caras propio (un tema por temporada es contenido barato).
- **Programación:** mezclado por semilla, validación de movimientos en el servidor para el ranking.

---

## Límites

- No cubre variantes de tríos ni de memoria de secuencias (Simon).

---

## Fuentes

Consultadas el 2026-12-07.

- Wikipedia — *Concentration (card game)*. https://www.wikipedia.com/wiki/Pairs
- GitHub — mdevworks/memory-game. https://github.com/mdevworks/memory-game
- GitHub — keilalily/memory-game. https://github.com/keilalily/memory-game
- DEV — guías de Memory y Pairs de Ultimate Tools. https://dev.to/shaishav_patel_271fdcd61a/play-memory-game-online-free-flip-and-match-cards-track-your-best-score-no-download-3hd0 · https://dev.to/shaishav_patel_271fdcd61a/how-to-play-pairs-game-online-for-free-flip-cards-and-match-all-pairs-no-download-45a8
- MobyGames — *Memory*. https://www.mobygames.com/game/69921/memory/
- Chrome Web Store — *Memory Master*. https://chrome.google.com/webstore/detail/memory-master/cmhijgcjdhjlklainhonijjncaklooai
- App Store — juego de memoria con modos y grillas. https://apps.apple.com/app/id500028364
