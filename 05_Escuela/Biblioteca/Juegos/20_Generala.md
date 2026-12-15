---
tipo: juego
genero: Dados
subtipo: Generala argentina: cinco dados, tres tiros por turno, planilla de categorías, servida y generala doble; individual o versus por turnos
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 03_Definicion_de_terminado, 07_Economia_y_balance, 10_Input_y_respuesta, 14_UI_HUD_y_menus
---

# Libro 20 — Generala

> Vigésimo libro del estante de Juegos. Género: Dados.
> Lo específico: **la decisión no está en tirar, está en qué guardar y dónde anotar.** El azar lo pone el dado; el juego lo pone la planilla.
> **IP:** juego tradicional. Comparte esencia con el póker de dados y con juegos comerciales de cinco dados; no se usan nombres ni planillas de esos productos.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo (versión argentina)
- Table-stakes
- El azar tiene que parecer justo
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
LOOP ATÓMICO    (3–8 s)     tirar → elegir qué dados guardar → volver a tirar (hasta 3 tiros)
LOOP DE TURNO   (≈15–25 s)  anotar en una categoría o tachar
LOOP DE PARTIDA (11 turnos por jugador)  completar la planilla; gana el que suma más
```

**Qué lo hace juego.** El objetivo es sumar más; el obstáculo aceptado es el azar con tres oportunidades. La tensión está en el tercer tiro y en la decisión de tachar.

---

## Reglas núcleo (versión argentina)

- Cinco dados, hasta tres tiros por turno guardando los que se quiera. `La Voz`
- **Números (1 al 6):** suma de los dados de ese número.
- **Escalera:** 20 armada, 25 servida; vale 1-2-3-4-5, 2-3-4-5-6 y 3-4-5-6-1 (escalera al as). `La Voz`
- **Full:** 30 armado, 35 servido. **Póker:** 40 armado, 45 servido. `La Voz`
- **Generala:** 50. **Generala servida gana la partida en el acto**; pero si ya se tachó la generala, una servida posterior no gana sola. `La Voz` · `Focus GN`
- **Generala doble:** la segunda generala (100 en la versión habitual; el `GDS` la fija).
- **Servida:** la combinación sale en el primer tiro con los cinco dados.
- **Tachar:** si no hay combinación o no conviene, se anota cero en una categoría.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| G1 | **El servidor tira los dados**, con animación que muestra el resultado real | si tira el teléfono, se puede hacer trampa |
| G2 | **Guardar dados con un toque**, bien visible cuáles quedan | la decisión central del juego |
| G3 | **Planilla que muestra cuánto suma cada categoría** con los dados actuales | el jugador decide, no calcula |
| G4 | **Reglas argentinas exactas**: servida, escalera al as, generala servida, generala doble | el jugador de generala lo nota al primer turno |
| G5 | **Tachar con confirmación** | un toque mal puesto arruina la partida |
| G6 | **Reloj por turno** | el que se va no secuestra la mesa |
| G7 | **Versus por turnos y contra la máquina** | partida con o sin rival |
| G8 | **Azar que se pueda verificar** | ver abajo |

---

## El azar tiene que parecer justo

En Plato, una queja repetida es que los juegos de dados parecen favorecer a ciertos jugadores (libro `13_Social_de_minijuegos`). El dado tiene que ser justo **y parecerlo**:

```txt
destilación: el servidor compromete la semilla de la partida antes de empezar (publica su huella)
             y la revela al final: cualquiera puede comprobar que los dados no se cambiaron
```

---

## Juice / game feel

- Los dados que ruedan y rebotan en un cubilete o una mesa de bar.
- Los guardados se apartan y brillan.
- "¡Servida!" y "¡Generala!" con voz y festejo.

---

## Duración: la relación

```txt
duración ≈ 11 turnos × jugadores × duración de turno
```

Con dos jugadores y turnos de 15–25 s, una partida completa pasa los 3 minutos. Se ofrece solo si el viaje alcanza, o en versión corta.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| Generala exprés (menos categorías) | acorta la partida; cambia el balance de la planilla |
| Individual por puntaje con misma semilla | comparación justa sin rival en vivo |

---

## Definición de Terminado

```txt
[ ] la batería de pruebas de puntaje pasa (cada categoría, servida, escalera al as, generala servida, tachada)
[ ] los dados los tira el servidor y la semilla se puede verificar al final
[ ] guardar y soltar dados funciona con un toque
[ ] la planilla muestra el puntaje posible de cada categoría
[ ] partida completa 1v1 y contra la máquina
```

---

## Aplicación

- **Game Design:** reglas exactas, puntajes, versión exprés, la máquina (qué guarda y dónde anota).
- **Programación:** dados en el servidor, compromiso de semilla, motor de puntaje con pruebas.

---

## Límites

- Las variantes regionales de puntaje (por ejemplo, el valor de la generala doble) se fijan en el `GDS`.

---

## Fuentes

Consultadas el 2026-12-07.

- La Voz — *Cómo se juega la generala*. https://grupoclarin-la-voz-prod.cdn.arcpublishing.com/viral/como-se-juega-la-generala
- Focus GN — *Reglas de poker generala*. https://focusgn.com/latinoamerica/reglas-de-poker-generala
