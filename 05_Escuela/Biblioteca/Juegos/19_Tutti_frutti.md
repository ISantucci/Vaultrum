---
tipo: juego
genero: Palabras
subtipo: Tutti frutti (Stop, Basta): una letra, varias categorías, reloj y "¡Basta!", con validación de palabras
estado: En la Biblioteca
mision: EST-026_Mision_Lote_minijuegos_Bondi
cruza: 03_Definicion_de_terminado, 06_Dificultad_y_curva, 10_Input_y_respuesta, 14_UI_HUD_y_menus
---

# Libro 19 — Tutti frutti

> Decimonoveno libro del estante de Juegos. Género: Palabras / categorías.
> Lo específico: **el juego de mesa se valida entre amigos discutiendo; el digital tiene que validar solo**, y eso es lo más difícil de construir.
> **IP:** juego tradicional de lápiz y papel con muchos nombres (tutti frutti, stop, basta, alto el lápiz). *Stop* (Fanatee) y otras apps son marcas.
> **Medido:** nada salió de jugar. Fuentes consultadas el 2026-12-07; la puntuación tradicional es destilación a verificar.

---

## Índice del libro

- Loop de experiencia
- Reglas núcleo
- Validar palabras: el problema central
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
LOOP ATÓMICO    (5–10 s)    leer la categoría → pensar una palabra con la letra → escribirla
LOOP DE RONDA   (≈60 s)     completar las categorías antes del reloj o del "¡Basta!"
LOOP DE PARTIDA (varias rondas)  sumar puntos por ronda
META                        ranking, categorías nuevas
```

**Qué lo hace juego.** El objetivo es completar más y mejor que el otro; el obstáculo aceptado es el reloj y la letra. La tensión está en el "¡Basta!": el otro puede cortarte el tiempo.

---

## Reglas núcleo

- Una letra al azar y una serie de categorías; se escribe una palabra por categoría que empiece con esa letra, con tiempo limitado. `itch.io, Basta`
- Las apps modernas usan una letra y unas cinco categorías por ronda `App Store, Basta - Stop`, rondas de 60 segundos `Skich, Stop`, y categorías que cambian al azar, incluso temas como jugadores de Mundiales. `El Cronista`
- **"¡Basta!":** el primero en completar puede cortar la ronda de todos. `App Store, Basta - Stop`
- **Puntuación tradicional de mesa (a verificar):** más puntos por una respuesta que nadie más dio, menos si se repite, cero si está vacía o no vale.

---

## Validar palabras: el problema central

| Método | A favor | En contra |
|---|---|---|
| **Listas cerradas por categoría** (curadas) | automático, rápido, sin discusión | hay que construirlas; respuestas válidas que faltan frustran |
| **Tolerancia** (tildes, mayúsculas, espacios, plurales, errores de una letra) | perdona el dedo en el teléfono | demasiada tolerancia acepta cualquier cosa |
| **Votación entre jugadores** ("¿vale?") | como en la mesa | lento; con desconocidos se presta a mala fe |
| **Comodines** | suma decisiones | complejidad (Fight List 2 los usa `App Store, Fight List 2`) |

**Destilación:** para empezar, categorías **cerradas** con listas curadas y tolerancia moderada; la votación se suma cuando hay grupos de conocidos.

---

## Table-stakes

| # | Table-stake | Por qué |
|---|-------------|---------|
| TF1 | **Letra al azar sin letras imposibles** para las categorías de la ronda | una ronda imposible es una ronda perdida |
| TF2 | **Categorías claras y validables** | sin ellas, la validación falla |
| TF3 | **Validación automática tolerante** con lista curada | ver arriba |
| TF4 | **"¡Basta!"** que corta el reloj de los demás | es el corazón del juego |
| TF5 | **Puntaje por unicidad** de la respuesta | premia el ingenio, no solo la velocidad |
| TF6 | **Teclado sin fricción**: pasar solo a la categoría siguiente, corrección mínima | se escribe con un dedo |
| TF7 | **Sin chat de texto libre** | StopotS lo sacó para hacer el juego más seguro `App Store, StopotS` |
| TF8 | **Filtro de palabras ofensivas** en las respuestas | las respuestas son texto libre que ve el otro |
| TF9 | **Categorías locales** (barrios, comidas, jugadores, bandas de rock nacional) | identidad; es lo que hace distinto al juego |
| TF10 | **Revisión al final de la ronda**: ver qué puso el otro y por qué valió | sin esto, no hay confianza en la validación |

---

## Juice / game feel

- El "¡Basta!" con sonido fuerte y la pantalla que se congela.
- La revisión una por una, con la respuesta del otro al lado.
- Animación distinta para "respuesta única".

---

## Duración: la relación

```txt
duración ≈ rondas × (reloj de ronda + revisión)
```

Con una ronda de un minuto y una revisión corta, dos o tres rondas entran en unos 3 minutos.

---

## Variantes

| Variante | Qué reescribe |
|---|---|
| Categorías al azar | más variedad; más listas que curar |
| Misma letra y categorías para todos (carrera) | comparación justa sin jugar a la vez |
| Votación entre amigos | TF3 se relaja dentro de grupos cerrados |

---

## Definición de Terminado

```txt
[ ] ninguna ronda sale con una letra sin respuestas en sus categorías
[ ] las respuestas de la batería de prueba se validan como se espera (con tildes, plurales y errores de una letra)
[ ] "¡Basta!" corta la ronda de todos
[ ] revisión final con las respuestas de todos
[ ] las respuestas ofensivas de la lista de prueba no se muestran
```

---

## Aplicación

- **Game Design:** categorías, tolerancia, puntaje, reloj.
- **Contenido:** las listas curadas por categoría son el activo; se amplían sin actualizar la app.
- **Programación:** la validación vive en el servidor.

---

## Límites

- No cubre la validación por inteligencia artificial: si se usa, pide su propio análisis de costo y errores.

---

## Fuentes

Consultadas el 2026-12-07.

- itch.io — *Basta - tutti frutti online*. https://gdlapps.itch.io/basta-online
- App Store — *Basta - Stop* (Fanatee). https://apps.apple.com/us/app/basta-stop/id687877464?l=es-MX
- App Store — *Stop 2* (Fanatee). https://apps.apple.com/us/app/basta-2-stop/id1581869942?l=es
- App Store — *StopotS*. https://apps.apple.com/MX/app/id1451540497
- App Store — *Tutti Frutti - Fight List 2*. https://apps.apple.com/MX/app/id1308371227
- Skich — *Stop, Basta*. https://skich.app/es/games/stop-basta-juego-tutti-chat
- El Cronista — *El tutti frutti para el celular que quiere convertirse en el nuevo Preguntados*. https://www.cronista.com/infotechnology/gadgets/el-tutti-frutti-para-el-celular-que-quiere-convertirse-en-el-nuevo-preguntados
