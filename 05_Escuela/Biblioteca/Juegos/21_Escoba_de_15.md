---
tipo: juego
genero: Cartas
subtipo: Escoba de 15 con baraja española: levantar cartas que sumen 15, escobas y conteo final; 1v1 o contra la máquina
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 03_Definicion_de_terminado, 06_Dificultad_y_curva, 14_UI_HUD_y_menus
---

# Libro 21 — Escoba de 15

> Vigesimoprimer libro del estante de Juegos. Género: Cartas / de pesca.
> Lo específico: **es un juego de sumar, y la decisión es qué dejar en la mesa.** Cada carta que tirás sin levantar es una oportunidad para el otro.
> **IP:** juego tradicional (pariente de la *scopa* italiana). *Escoba Blyts* y otras apps son marcas. La baraja se dibuja propia, la misma que el truco (`14_Truco_online`).
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Conteo de la mano
- Table-stakes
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
LOOP ATÓMICO    (3–10 s)    mirar la mesa → elegir una carta de la mano → levantar si suma 15, o dejarla
LOOP DE MANO    (minutos)   repartir de a tres hasta agotar el mazo → conteo
LOOP DE PARTIDA (varias manos)  hasta llegar a 15 o a 30 tantos
```

**Qué lo hace juego.** El objetivo es juntar tantos; el obstáculo aceptado es que la mesa la comparten los dos. La tensión está en no dejarle una escoba al otro.

---

## Reglas núcleo

- Baraja española de 40 cartas. `GBA, reglamento` · `Focus GN`
- Valores para sumar: del 1 al 7 su número; sota 8, caballo 9, rey 10 (el `GDS` lo fija).
- Se reparten tres cartas por jugador y cuatro a la mesa.
- En cada turno se juega una carta: si sumada con una o más de la mesa da 15, se levantan; si no, queda en la mesa. `GBA, reglamento`
- **Escoba:** levantar todas las cartas de la mesa; vale un tanto. `Wikipedia`
- **Escoba de mano:** si las cuatro cartas iniciales de la mesa suman 15 (o dos grupos de 15), las levanta el que reparte. `App Store, La Escoba HD` · `Focus GN`
- Al terminar el mazo, las cartas que quedan en la mesa son del último que levantó.

---

## Conteo de la mano

Según el reglamento de los Juegos Bonaerenses, se juega a 30 tantos y en cada mano se disputan: **cartas, oros, setenta, siete de oro y escobas**. `GBA, reglamento`

| Concepto | Tanto |
|---|---|
| Más cartas | 1 |
| Más oros | 1 |
| Setenta (mejor combinación de sietes y cartas altas; el reglamento da el valor de cada carta para calcularla) | 1 |
| Siete de oro ("siete de velo") | 1 `pagat` |
| Cada escoba | 1 |

Las variantes regionales cambian este conteo (por ejemplo, tantos extra por todos los oros o los cuatro sietes `itch.io, Escoba del 15`): el `GDS` elige una tabla y la declara.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| E1 | **Elegir qué levantar** cuando hay varias combinaciones que suman 15 | es la decisión del juego; el motor no puede elegir por el jugador |
| E2 | **Ayuda opcional** que marca combinaciones posibles | enseña a sumar; las apps lo venden como ejercicio de cálculo `App Store, Escoba de 15` |
| E3 | **Conteo final transparente**, concepto por concepto | sin esto nadie confía en el resultado |
| E4 | **Reparte el servidor** | información oculta |
| E5 | **Motor de cartas compartido con el truco** (baraja, reparto, mesa, turnos) | una pieza, dos juegos |
| E6 | **1v1 y contra la máquina** | partida con o sin rival |
| E7 | **Reloj por jugada** | el que se va no secuestra la mesa |
| E8 | **Tabla de conteo declarada** (a 15 o a 30, qué suma) | evita discusiones regionales |

---

## Juice / game feel

- La carta que barre la mesa en la escoba, con sonido de escoba.
- El siete de oro con brillo propio.
- El conteo como una cuenta animada al final de la mano.

---

## Duración: la relación

```txt
manos por partida ≈ tantos objetivo ÷ tantos promedio por mano
duración de mano ≈ jugadas por jugador (6 repartos de 3 en 1v1) × tiempo por jugada
```

Una partida a 15 pasa los 3 minutos: se ofrece solo si el viaje alcanza.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| A 15 o a 30 | duración |
| Parejas | turnos y conteo por equipo |
| Escoba italiana (a 11) | otro conteo `App Store, iEscoba italiana` |

---

## Definición de Terminado

```txt
[ ] la batería de manos guionadas pasa: combinaciones múltiples, escoba, escoba de mano, última levantada
[ ] el conteo de cada mano coincide con la tabla declarada
[ ] el jugador elige entre combinaciones posibles
[ ] el cliente nunca conoce las cartas del otro ni del mazo
[ ] partida completa 1v1 y contra la máquina
```

---

## Aplicación

- **Game Design:** tabla de conteo, objetivo, la máquina (qué levanta, qué deja).
- **Programación:** reusa el motor del truco; el servidor reparte.
- **Arte:** la misma baraja española de Bondi.

---

## Límites

- No cubre la escoba de más de dos jugadores en detalle.

---

## Fuentes

Consultadas el 2026-12-07.

- Juegos Bonaerenses — reglamento de Escoba de 15. https://juegos.gba.gob.ar/wp-content/uploads/documentos/reglamentos/especificos/adultos_mayores_deportes/escoba_de_15.pdf
- Focus GN — *Reglas de escoba de 15*. https://focusgn.com/latinoamerica/reglas-de-escoba-de-15
- Wikipedia — *Escoba*. https://www.wikipedia.org/wiki/Escoba
- pagat — *Escoba*. https://www.pagat.com/fishing/escoba.html
- App Store — *La Escoba HD*. https://apps.apple.com/us/app/id548989620
- App Store — *Escoba de 15*. https://apps.apple.com/mx/app/escoba/id560988878
- App Store — *Escoba Blyts*. https://apps.apple.com/ar/app/escoba-blyts/id1023358972
- App Store — *iEscoba italiana*. https://apps.apple.com/es/app/iescoba-italiana/id1529939116
- itch.io — *Escoba del 15*. https://clarkalent.itch.io/escoba-del-15
