## Estante de Juegos

Un libro por juego/tipo, guardado por **género**. Cada libro son los fundamentos destilados de ese juego (table-stakes + juice + definición de terminado específicos), citados y reutilizables como baseline al pedir un juego de ese género.

Se apoya siempre en los `Fundamentos` transversales: el libro de Juego agrega lo *específico*, los Fundamentos aportan lo *común*.

---

## Registro (por género)

### [[01_Pong|Pong]]

Arcade · Paleta-y-pelota · EST-001 Mision Pong · En la Biblioteca

### [[02_Plataformero_2D|Plataformero 2D]]

Plataformas · Plataformero 2D de precision · EST-010 Mision Plataformero 2D · En la Biblioteca

### [[04_Tower_Defense|Tower Defense]]

Estrategia · Tower defense de colocación libre y cámara fija; economía de la partida y balance con bots (EST-018) · EST-018 Mision Balance Tower Defense · En la Biblioteca

### [[05_Endless_runner|Endless runner]]

Arcade · Endless runner lateral (auto-run, un carril, un golpe); la curva de velocidad como curva de dificultad, huecos derivados del salto y alturas por verbo; calibrado contra el Dino corriendo, con la síncopa legible (EST-021) · EST-021 Mision Chrome Dino jugado · En validación

### [[06_Contrarreloj|Contrarreloj]]

Arcade · Contrarreloj — el reloj como rival: cuenta regresiva, time trial y duración fija; medallas, splits y ghosts · EST-019 Mision Endless runner y contrarreloj · En validación


### [[07_Stealth|Stealth]]

Sigilo · Sigilo top-down 2D con conos de visión, estados de alerta y evasión; detección gradual y legibilidad del sistema (Metal Gear) · EST-022 Mision Lote Juegos Web y Sigilo · En validación

### [[08_Rhythm_tap|Rhythm tap]]

Ritmo · Rhythm tap de carriles (Piano Tiles): ventanas de acierto, relación entre velocidad de caída y cadencia, latencia de audio en la web · EST-022 Mision Lote Juegos Web y Sigilo · En la Biblioteca

### [[09_Snake|Snake]]

Arcade · Snake de grilla por ticks: input buffering y giro de 180°, comida, muros o wrap, desgaste; densidad y largo como dificultad · EST-022 Mision Lote Juegos Web y Sigilo · En validación

### [[10_2048|2048]]

Puzzle · Puzzle de fusión por deslizamiento en grilla (2048, Threes): reglas de movimiento y fusión, spawn, victoria y game over · EST-022 Mision Lote Juegos Web y Sigilo · En validación

### [[11_Wordle|Wordle]]

Puzzle · Puzzle de palabras diario con feedback por letra: regla de colores con letras repetidas, un intento por día, compartir sin spoilers · EST-022 Mision Lote Juegos Web y Sigilo · En validación

### [[12_Tetris|Tetris]]

Puzzle · Puzzle de piezas que caen: aleatorizador por bolsa, gravedad por nivel, lock delay, rotación, DAS · EST-022 Mision Lote Juegos Web y Sigilo · En validación

### [[13_Social_de_minijuegos|Social de minijuegos]]

Social / Party · Plataforma social de minijuegos mobile: sala en vivo con chat (Plato), reto diario de grupo (playus) y proximidad en tránsito sin referente; el pique como producto, temporada por posición · EST-025 Mision Social de minijuegos · En la Biblioteca

### [[14_Truco_online|Truco online]]

Cartas · Truco argentino online: bazas con apuestas cantadas, 1v1/2v2/3v3, a 15 o 30, contra personas o la máquina; la máquina tiene que mentir; duración por relación · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[15_Pool|Pool]]

Deportes / mesa · Pool de 8 bolas mobile por turnos: línea guía, potencia, efecto, reloj, física determinista; tacos cosméticos · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[16_Memoria_pares|Memoria (pares)]]

Puzzle · Memoria de pares: tiempo de vista, bloqueo de tercera carta, grillas por duración, versus por turnos · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[17_Sudoku|Sudoku]]

Puzzle · Sudoku de solución única, mini 6×6 y 9×9; dificultad por técnicas, mismo tablero para todos · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[18_Penales|Penales]]

Deportes · Tanda de penales 1v1: elección simultánea más ejecución, historial visible, sin lag · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[19_Tutti_frutti|Tutti frutti]]

Palabras · Tutti frutti: letra, categorías, ¡Basta!, validación tolerante con listas curadas, sin chat libre · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[20_Generala|Generala]]

Dados · Generala argentina: servida, escalera al as, generala doble; dados en el servidor con semilla verificable · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[21_Escoba_de_15|Escoba de 15]]

Cartas · Escoba de 15: sumar 15, escobas, conteo declarado; motor compartido con el truco · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

### [[22_Solitario_espanol|Solitario español]]

Cartas · Solitario con baraja española: palos alternados, repartos ganables verificados, mismo reparto para todos · EST-026 Mision Lote minijuegos Bondi · En la Biblioteca

---

## Regla

- Se numera correlativo por estante (01, 02, ...).
- **Género y tipo son obligatorios**: es la clave por la que Producción/Game Design encuentran el libro.
- Estados: En estudio / En destilación / En validación / En la Biblioteca / A actualizar.
- Un libro se **actualiza**, no se duplica. Si un nuevo estudio toca uno existente, edita el libro.
- Un libro pasa a "En la Biblioteca" tras handoff a Conocimiento + aprobación del owner.

---

## Nota de gobernanza (cerrada)

`01_Pong` estuvo *En validación* mientras ya se usaba como insumo de producción en `TL-003` — un libro sin aprobar alimentando una entrega real. El hueco se cerró: handoff a Conocimiento hecho, aprobación del owner registrada, y el libro pasó a **En la Biblioteca**.

Regla que queda: **si un libro se usa como insumo de un `RQ`, tiene que estar en estado *En la Biblioteca*.** Un libro *En estudio* o *En validación* no es insumo válido — es material en curso. Producción lo verifica en su gate de insumo.
