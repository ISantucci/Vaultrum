---
tipo: juego
genero: Cartas
subtipo: Solitario con baraja española (Klondike adaptado a 40 cartas): columnas descendentes de palos distintos, bases por palo; mismo reparto para todos
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 14_UI_HUD_y_menus
---

# Libro 22 — Solitario español

> Vigesimosegundo libro del estante de Juegos. Género: Cartas / paciencia.
> Lo específico: **la baraja española no tiene colores, tiene palos**, así que la regla de alternar cambia; y cuando se compite con el mismo reparto, **el reparto tiene que poder ganarse**.
> **IP:** juego tradicional. Las apps de solitario español son marcas. La baraja se dibuja propia, la misma que el truco.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Table-stakes
- El reparto tiene que poder ganarse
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
LOOP ATÓMICO    (2–6 s)     ver una jugada → mover una carta o una escalera
LOOP DE PARTIDA (minutos)   descubrir todas las cartas → subirlas a las bases por palo
META                        mismo reparto para todos → tiempo y movimientos → posición
```

**Qué lo hace juego.** El objetivo es subir todo a las bases; el obstáculo aceptado es el orden en que salen las cartas. La tensión está en elegir qué columna destapar primero.

---

## Reglas núcleo

- Baraja española de 40 cartas (o de 48 con ochos y nueves). `App Store, iSolitario Español`
- Columnas en el tablero; la última carta de cada una boca arriba.
- **En las columnas se baja de mayor a menor alternando palos** (no colores, porque la baraja española no los tiene). `App Store, Solitario Español`
- **Bases:** una por palo, del as al rey.
- Variante "fácil": se mueven escaleras enteras y en los huecos solo van reyes; "verdadero solitario español": solo se mueve la última carta de cada columna, pero en un hueco va cualquier carta. `App Store, Solitario Español`
- Se roba del mazo de a una o de a tres. `App Store, iSolitario Español`

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| SO1 | **Reparto ganable verificado** cuando se compite | si no, el ranking lo decide la suerte del reparto |
| SO2 | **Tocar para mover** al mejor destino, además de arrastrar | una mano, de pie |
| SO3 | **Deshacer** | error de dedo `App Store, iSolitario Español` |
| SO4 | **Autocompletar** cuando ya no quedan cartas tapadas | el final no tiene decisiones |
| SO5 | **Palos muy legibles** | la regla depende del palo, y en la española no hay color que ayude |
| SO6 | **Pista opcional** con costo en el ranking | aprende el nuevo sin romper la competencia |
| SO7 | **Robo de a una o de a tres**, declarado | cambia la dificultad |
| SO8 | **Puntaje por tiempo y movimientos** | la comparación |
| SO9 | **Aviso de "sin movimientos"** y salida | no hay estado muerto |

---

## El reparto tiene que poder ganarse

```txt
destilación: un solucionador prueba cada reparto antes de publicarlo
             se publica solo si se puede ganar, y se califica por cuántos movimientos necesita
```

---

## Juice / game feel

- La carta que vuela sola a la base con un toque.
- La cascada final de cartas cuando se gana.
- Sonido de naipe al apoyar.

---

## Duración: la relación

```txt
duración ≈ movimientos necesarios × tiempo por movimiento
```

Con 40 cartas el tablero es más corto que el clásico de 52; la duración real se mide con el solucionador y con jugadores.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| Fácil (escaleras y reyes en huecos) | más ganable, más rápido |
| Verdadero español (solo la última carta) | más difícil; otro solucionador |
| 48 cartas | más largo |
| Robo de a tres | más difícil |

---

## Definición de Terminado

```txt
[ ] todo reparto competitivo pasó por el solucionador y se puede ganar
[ ] dos jugadores en la misma ventana tienen el mismo reparto
[ ] tocar para mover elige un destino válido
[ ] deshacer y autocompletar funcionan
[ ] "sin movimientos" ofrece terminar
```

---

## Aplicación

- **Game Design:** variante, robo, puntaje, costo de las pistas.
- **Programación:** solucionador que valida y califica repartos; reusa la baraja del motor de cartas.
- **Arte:** palos grandes y claros en la baraja de Bondi.

---

## Límites

- No cubre otros solitarios españoles (40 ladrones, pirámide).

---

## Fuentes

Consultadas el 2026-12-07.

- App Store — *Solitario Español*. https://apps.apple.com/us/app/id568973804
- App Store — *iSolitario Español*. https://apps.apple.com/es/app/isolitario-espa%C3%B1ol/id1331631805
- App Store — *Solitarios de cartas españolas*. https://apps.apple.com/es/app/id1442198518
- Focus GN — *Cómo jugar al solitario con cartas españolas*. https://focusgn.com/latinoamerica/como-jugar-al-solitario-con-cartas-espanolas
