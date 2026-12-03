---
tipo: fundamento
estado: En la Biblioteca
firma: Escuela Vaultrum · destilado por el Destilador de Estudio (EST-030) · manual de Blender 5.3 releído el 2026-12-03 por Producción con el navegador de la app, autorizado por el owner; el Validador de Estudio juzgó sobre ese registro y leyó por sí mismo solo la página Output (2026-12-01) · lectura independiente del Validador de Estudio, posterior a la última corrección (2026-12-03) · aprobado por el owner (2026-12-03)
mision: EST-030_Mision_Cine_y_montaje_corto_animado
profundiza: Pilar 4 — Claridad y legibilidad (aplicado a video lineal, no a juego)
cruza: 11_Camara_y_encuadre, 12_Pacing_y_estructura
---

# Fundamento 18 — Cine y montaje del corto animado 3D

> Criterio de cámara, montaje y luz para un **corto lineal** (~40 s, seis planos, Blender 5.3), chequeable plano por plano.
> **No cubre:** guion, animación del personaje, arte, sonido; la cámara de juego es `11_Camara_y_encuadre`.
> **IP:** conceptos destilados con palabras propias. Nada verbatim.

## Índice del libro
1. Cómo se lee · 2. Plano y escala · 3. Movimiento · 4. Continuidad · 5. Ritmo · 6. Composición · 7. Lente y foco · 8. Luz narrativa · 9. Blender 5.3 · 10. Errores típicos · 11. Aplicación · 12. Límites · 13. Fuentes

## 1. Cómo se lee
Cada regla lleva una marca de qué tan firme es:
- **[M]** leída en el manual de Blender 5.3 por quien destiló el libro (consultado 2026-11-13) y releída el 2026-12-03 por Producción, que no escribió ni corrigió el libro, en las páginas de marcadores, cámaras, Follow Path y NLA (R27, R28, R31, R39, R40, R44, R45): coinciden con el manual 5.3. R48 se comprobó en parte (2026-12-01).
- **[C]** consenso de oficio. **No la verifiqué contra una fuente consultada en esta misión**; es el canon de la disciplina.
- **[H]** hipótesis propia para un corto calmo de ~40 s. Se ajusta con el animatic.
- **[no verificado]** no leí la página del manual ni hay fuente de oficio; es un punto de partida.

## 2. Plano y escala
| Tipo | Dice | Usalo cuando |
|---|---|---|
| General | dónde estamos; el personaje es pequeño | abrir, cerrar, mostrar el mundo |
| Medio | el personaje y su gesto | acción corporal legible |
| Primer plano | detalle con peso narrativo (mano, visor) | un solo gesto clave |
| Contrapicado | grandeza, importancia del sujeto | el objeto o acto que se enaltece |
| Picado | pequeñez, panorama | vista de conjunto, fragilidad |

- **R1 [C]** Entre planos consecutivos cambia la escala al menos un escalón (general, medio, primer plano).
- **R2 [C]** Si dos planos seguidos tienen la misma escala, cambia el ángulo al menos 30° (regla de los 30°), o declará el eco como decisión.
- **R3 [H]** A lo sumo un primer plano o inserto en 40 s.

## 3. Movimiento
| Movimiento | Comunica |
|---|---|
| Cámara fija | calma, observación |
| Dolly (acercarse o alejarse) | atención que crece o se retira; cambia el paralaje |
| Travelling lateral | acompaña; el mundo desfila |
| Grúa ascendente | revelación, amplitud, cierre |
| Paneo (gira sin desplazarse) | sigue o descubre |

- **R5 [C]** Un movimiento está motivado si responde a algo del plano (el personaje camina, se revela algo, crece el foco de atención). Si no sabés qué descubre o a qué se acerca, la cámara va fija.
- **R6 [C]** Arranque y frenada suaves; la velocidad lineal se lee mecánica. Revisá la curva en el Graph Editor.
- **R7 [H]** Un movimiento de cámara dura al menos 4 s, o se lee como temblor.
- **R8 [H]** En travelling lateral, velocidad de cámara igual a la del personaje: así se mantiene en su lugar del cuadro.

## 4. Continuidad
- **R10 [C]** Regla de los 180°: definí la línea de acción entre el personaje y su objetivo. Todas las cámaras quedan de un mismo lado de esa línea. Cruzarla invierte la dirección en pantalla.
- **R11 [C]** Dirección de pantalla: si el robot avanza hacia la derecha en un plano, el siguiente que lo muestre en marcha también va hacia la derecha.
- **R12 [C]** Corte en movimiento: cortá a mitad de la acción, que empieza antes del corte y sigue después. El corte en reposo pide justificación.
- **R13 [C]** Raccord de mirada: lo que el personaje mira fuera de cuadro aparece del mismo lado en el plano siguiente.
- **R14 [H]** En un solo `.blend` el tiempo corre continuo bajo los cortes: el robot está donde la animación lo puso, no hay elipsis gratis.

## 5. Ritmo
- **R15 [H]** Corte medio entre 5 y 8 s (en el v0, seis planos en 40 s dan 6,7 s de media).
- **R16 [H]** Plano fijo: mínimo 3 s. Plano con movimiento: mínimo 4 s (R7).
- **R17 [H]** Ningún plano supera el 25 % del total (10 s en 40 s).
- **R18 [H]** Cada plano deja 0,5 a 1 s de aire tras resolver su acción.
- **R19 [H]** El plano inicial dura ≥5 s para leer el espacio; el final cierra con fundido de ≥1 s.
- **R20 [H]** La suma de las duraciones iguala el rango de render. En el v0: 1000 cuadros a 25 fps son 40 s.

## 6. Composición
- **R21 [C]** Sujeto y puntos de interés sobre las líneas de tercios, no clavados al centro salvo simetría buscada.
- **R22 [C]** Aire de mirada y de movimiento: más espacio por delante del personaje (hacia donde mira o va) que por detrás.
- **R23 [C]** Aire de cabeza: ni al ras del borde ni con demasiado vacío.
- **R24 [C]** El horizonte, si se ve, va sobre un tercio y nivelado. El roll de cámara es 0 salvo decisión declarada.
- **R25 [C]** Líneas (camino, farol, banco) que conducen la vista al sujeto.
- **R26 [C]** Silueta legible: en blanco y negro el contorno del robot se separa del fondo.
- **R27 [M]** Lo importante queda dentro del margen de acción segura (*Action Safe*); títulos o créditos, dentro de *Title Safe*.

## 7. Lente y foco
- **R28 [M]** El campo de visión sale de la focal y del sensor; focal más larga acerca (*Focal Length*, *Sensor*).
- **R29 [C]** Focal corta exagera profundidad y velocidad del dolly; larga comprime y aísla. En un corto calmo, focales normales y la corta solo para el general.
- **R30 [C]** Para efecto de dolly no animes la focal (zoom): el zoom no cambia el paralaje.
- **R31 [M]** Profundidad de campo: *Focus Object* fija el punto de foco y desactiva *Focus Distance*. *F-Stop* regula cuánto desenfoca.
- **R32 [C]** Desenfoque solo donde dirige la atención. El sujeto del plano está siempre en foco, salvo que el cambio de foco lo pase a otro objeto.
- **R33 [H]** Un cambio de foco dura 1 a 2 s (25–50 cuadros) y lo motiva una mirada o acción.

## 8. Luz narrativa
- **R34 [C]** El paso de atardecer a noche es gradual y no retrocede: de plano en plano el cielo va de cálido a frío. La única luz que sube en calidez es la del farol encendido.
- **R35 [C]** Luz motivada: toda luz visible tiene fuente en cuadro o sugerida (sol, farol, ventanas).
- **R36 [H]** El encendido sincroniza: el cuadro en que la mano toca el farol es el de arranque de la emisión y de la luz puntual.
- **R37 [C]** De noche el personaje se lee: luz de borde o zona del farol contra fondo más oscuro (se chequea con R26).
- **R38 [H]** La noche no es negro: ningún plano con negro aplastado.

## 9. Blender 5.3
Verificado en el manual 5.3 salvo lo marcado.
- **Cortes.** **R39 [M]** *Bind Camera to Markers* (Ctrl-B) enlaza la cámara activa al marcador; sin marcador seleccionado, lo crea. El marcador toma el nombre del objeto y muestra un ícono de cámara; moverlo mueve el cuadro del corte. Una cámara por plano (`P1_General`, etc.).
- **Follow Path.** **R40 [M]** *Animate Path* anima el tiempo de evaluación con el cuadro de la escena; sin él, el objeto no se mueve salvo que se anime el tiempo de evaluación a mano. Con *Fixed Position* se anima *Offset Factor* de 0 a 1. *Follow Curve* gira el objeto con *Forward* y *Up*, que deben ser distintos o la restricción falla. **R41 [H]** Un travelling lateral sin giro va sin *Follow Curve*, para que la cámara no rote con la curva.
- **Track To.** **R42 [no verificado]** No leí la página. Uso de oficio: *Track To* sobre un vacío si el objetivo se mueve; si es estático, claves directas.
- **Foco.** **R43 [H]** Para cambiar el foco entre dos objetos, mové un vacío usado como *Focus Object*, o animá *Focus Distance* sin objeto.
- **Guías.** **R44 [M]** *Safe Areas* (márgenes de acción y de título, por defecto del estándar EBU) y *Passepartout* (oscurece fuera del cuadro) se activan en la cámara. *Composition Guides* → *Thirds* dibuja líneas de tercios en el cuadro.
- **NLA.** **R45 [M]** Las *Action Strips* son instancias de acciones; las pistas se apilan y la superior manda; el manual también deja mezclarlas; *Tab* entra en modo de edición (*Tweak*). **R46 [no verificado]** *Push Down* no figura en lo leído; la mezcla de pistas y la tira de transición (menú *Add*) aparecen sin detalle y no se comprobaron. **R47 [H]** Una acción por tira (`Idle`, `Walk`, `Encender`); la misma acción se reutiliza como dos tiras (P2 y P6).
- **Salida.** **R48 [M]** *Output* tiene *File Format* (PNG por defecto), *Overwrite* y *Placeholders*: *Overwrite* apagado con *Placeholders* encendido permite repartir un render entre varias máquinas; reanudar con ellos no lo confirmé en el manual. *Encoding* fija contenedor y codec. **R49 [no verificado]** 25 fps, MPEG-4 y H.264 no los confirmé en el manual: se miden en el MP4 resultante.

## 10. Errores típicos
1. Dos planos seguidos casi iguales (R1, R2).
2. Cámara que se mueve sin motivo, o con velocidad lineal (R5, R6).
3. Eje cruzado: el robot cambia de lado de pantalla (R10, R11).
4. Corte en reposo, o a medio gesto sin aire (R12, R18).
5. Cortes fuera del marcador por un cuadro: asoma la cámara anterior (R39).
6. Horizonte inclinado sin querer (R24).
7. Robot ilegible de noche (R26, R37).
8. Foco en lo que no importa (R32). 9. Teletransporte entre planos (R14).
10. Fps o duración fuera de la consigna: la suma de planos no iguala el rango de render, o el MP4 no mide los fps previstos (R20, R49).
11. Final abrupto, sin aire ni fundido (R19).

## 11. Aplicación
Lista de chequeo para un corto de seis planos y ~40 s. Marcá cada ítem: [x] cumple · [ ] falla, con motivo al lado.

**Por plano (P1 a P6).**
- [ ] Una cámara con nombre de plano y un marcador enlazado en su primer cuadro (R39).
- [ ] Escala distinta de la del plano anterior, o ángulo ≥30° (R1, R2).
- [ ] Si se mueve, dice qué descubre; arranca y frena suave (R5, R6); dura ≥4 s (R7).
- [ ] Sujeto en tercios, con más aire adelante que atrás (R21, R22); horizonte nivelado (R24).
- [ ] Silueta legible en blanco y negro (R26).
- [ ] Lo importante dentro de *Action Safe* (R27).
- [ ] Duración ≥3 s (fijo) o ≥4 s (móvil), ≤10 s, con 0,5–1 s de aire (R16–R18).
- [ ] Foco sobre el sujeto, o un cambio de foco motivado de 1 a 2 s (R32, R33).

**Por cada corte (cinco cortes).**
- [ ] El robot mira o avanza hacia el mismo lado de pantalla (R11) y ninguna cámara cruza la línea (R10).
- [ ] El corte cae en movimiento, o se justifica el reposo (R12).
- [ ] Lo que mira el robot aparece del lado correcto (R13).
- [ ] El estado del robot en el primer cuadro del plano nuevo es el que dejó la animación (R14).

**Del conjunto.**
- [ ] Duraciones suman el rango de render y la media está entre 5 y 8 s (R15, R20).
- [ ] Una sola luz sube en calidez: la del farol (R34); su arranque coincide con el toque (R36).
- [ ] Ningún plano de noche con negro aplastado (R38).
- [ ] Salida: PNG por cuadro, MP4 con la duración del rango de render y 25 fps, medidos sobre el archivo (R20, R49).

## 12. Límites
- Las reglas [C] y [H] no se verificaron contra fuente consultada; los números [H] son punto de partida. Los ejemplos (robot, farol, v0, P1 a P6) vienen de un corto concreto de ~40 s: con otro personaje o duración, los números de la sección 5 se reescalan.
- Diálogo, música marcada o cortes rápidos piden otro ritmo.
- No cubre sonido ni subtítulos; EEVEE frente a Cycles no se estudió.

## 13. Fuentes
**Consultadas (manual vigente de Blender, 5.3, 2026-11-13):**
- Marcadores: https://docs.blender.org/manual/en/latest/animation/markers.html
- Cámaras: https://docs.blender.org/manual/en/latest/render/cameras.html
- Follow Path: https://docs.blender.org/manual/en/latest/animation/constraints/relationship/follow_path.html
- NLA, introducción: https://docs.blender.org/manual/en/latest/editors/nla/introduction.html
- Propiedades de salida: https://docs.blender.org/manual/en/latest/render/output/properties/output.html

**Canon, no consultado en esta misión (de ahí las marcas [C]):** Bordwell y Thompson, *Film Art*; Katz, *Film Directing: Shot by Shot*; Murch, *In the Blink of an Eye*; `60_The_Animators_Survival_Kit`.
