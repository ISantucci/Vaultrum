---
tipo: juego
genero: Deportes
subtipo: Tanda de penales 1v1: pateador y arquero alternados, elección simultánea más ejecución, contra persona o máquina
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 02_Game_feel, 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 16_Audio_como_gameplay
---

# Libro 18 — Penales

> Decimoctavo libro del estante de Juegos. Género: Deportes / duelo.
> Lo específico: **el penal es un juego de lectura del otro.** Si solo es puntería, es un juego de tiro; si solo es adivinar, es piedra, papel o tijera. Funciona cuando tiene las dos cosas.
> **IP:** tradicional. *Penalty Shooters* y similares son marcas; no se usan nombres ni escudos de clubes reales.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Las tres formas de patear
- Table-stakes
- Elección simultánea: por qué no hay lag
- Juice / game feel
- Duración: la relación
- Definición de Terminado
- Aplicación
- Límites
- Fuentes

---

## Loop de experiencia

```txt
LOOP ATÓMICO    (5–10 s)    elegir → ejecutar → revelación → gol o atajada
LOOP DE PARTIDA (≈1–2 min)  5 penales por lado, alternando roles; empate → muerte súbita
META                        torneos, ligas, ranking
```

Las referencias alternan pateador y arquero con cinco turnos por tanda. `Poki` · `CrazyGames`

**Qué lo hace juego.** El objetivo es convertir más; el obstáculo aceptado es que el otro elige a la vez. La tensión está en el historial: "ya pateó dos a la izquierda, ¿ahora?". Las versiones contra la máquina hacen que el arquero recuerde tus tiros anteriores. `CrazyGames, Penalty Shooters 2`

---

## Las tres formas de patear

| Forma | Cómo | Referencia |
|---|---|---|
| Indicadores en movimiento | tocar en el momento justo para fijar dirección, altura y potencia; el arquero toca a tiempo el blanco | `CrazyGames, Multi League` · `HahaGames` |
| Deslizar | deslizar para patear; el arquero se desliza | `App Store, Penalty Shootout VS Goalkeeper` |
| Elegir zona | el arquero adivina la dirección del tiro tocando una zona | `European Gaming, Evoplay` |

**Destilación propia para versus:** elegir zona (los dos, a la vez) + ejecución del pateador (un medidor de precisión que decide si va al ángulo, al medio o afuera). Hay lectura del otro y hay habilidad.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| PE1 | **Tanda de 5 por lado, alternando roles, y muerte súbita** | es la forma que todos conocen |
| PE2 | **Elección simultánea comprometida**: nadie ve la del otro hasta que los dos eligieron | sin eso, el último en elegir gana siempre |
| PE3 | **Habilidad en la ejecución** del pateador (precisión, riesgo de afuera) | que no sea solo adivinar |
| PE4 | **Historial de la tanda visible** (a dónde pateó y a dónde se tiró cada uno) | la lectura del otro es el juego |
| PE5 | **Reloj de decisión corto** | si no, se piensa de más; vencido, elige al azar |
| PE6 | **Marcador de la tanda** con círculos de gol y atajada | lectura instantánea del estado |
| PE7 | **Contra la máquina con tendencias** que se pueden leer | práctica y partida sin rival |

---

## Elección simultánea: por qué no hay lag

Cada jugador manda solo su elección (zona, y para el pateador el resultado de su medidor). El servidor espera las dos, las revela juntas y los dos teléfonos reproducen la misma animación. No hay física compartida en tiempo real: la conexión puede tener demora sin que nadie lo note, porque nada depende de reaccionar al otro al instante.

---

## Juice / game feel

- Cámara lenta en el momento del contacto.
- La red que se infla; el arquero que se estira.
- El estadio que reacciona (audio).
- Pausa antes de la revelación: es el clímax de cada turno.

---

## Duración: la relación

```txt
duración ≈ (10 penales + muerte súbita) × (reloj de decisión + ejecución + animación)
```

Con decisiones cortas la tanda entra en un par de minutos.

---

## Definición de Terminado

```txt
[ ] tanda completa de 5 por lado con muerte súbita
[ ] ninguna de las dos elecciones se conoce antes de la revelación (probado leyendo el tráfico)
[ ] reloj vencido → elección al azar
[ ] historial y marcador correctos
[ ] contra la máquina con al menos dos niveles de lectura
```

---

## Aplicación

- **Game Design:** zonas, medidor de precisión, tendencias de la máquina.
- **Programación:** el servidor recibe y revela; nunca manda la elección de uno al otro antes de tiempo.
- **Arte:** equipos y camisetas propios, nada de clubes reales.

---

## Límites

- No cubre fútbol jugado en tiempo real.

---

## Fuentes

Consultadas el 2026-12-07.

- Poki — *Penalty Shooters 2*. https://poki.com/en/g/penalty-shooters-2
- CrazyGames — *Penalty Shooters 2*. https://www.crazygames.com/es/game/penalty-shooters-2 · https://www.crazygames.com/it/game/penalty-shooters-2
- CrazyGames — *Penalty Shootout: Multi League*. https://www.crazygames.com/game/penalty-shootout-multi-league
- HahaGames — *Penalty Shootout Multi League*. https://www.hahagames.com/game/penalty-shootout-multi-league
- App Store — *Penalty Shootout VS Goalkeeper*. https://apps.apple.com/us/app/-/id1350133029
- European Gaming — lanzamiento de un juego de penales de Evoplay. https://europeangaming.eu/portal/?p=107301
