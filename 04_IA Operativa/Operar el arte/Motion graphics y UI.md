# Motion graphics y UI

## Qué hace Vaultrum acá

Especifica y verifica la **animación de interfaz**: cómo aparecen, cambian y se van los elementos de una pantalla, y la animación de elementos gráficos —tipografía, formas, interfaz— sincronizada con sonido, que es el motion graphics.

El qué se comunica y en qué estados es de UI/UX. Acá está **cómo se mueve**, y cómo se pide y se verifica. Casi todo salió de la clase del 10 de agosto del owner (`68_Apuntes_de_catedra_Animacion_2D_3D`).

## Lo que hace buena a una interfaz animada

Clara y legible, que guíe la vista del jugador, y coherente con el juego. Cinco preguntas antes de animar una pantalla:

```txt
¿que aparece?  ¿que desaparece?  ¿que se mueve?  ¿que llama la atencion?  ¿que queda quieto?
```

## Las reglas de la clase

```txt
inmediato y animado     todo cambio es inmediato y transiciona en pocos cuadros, siempre
                        con una animacion de por medio
los textos primero      por encima de todo, y pueden entrar por corte directo
escalonado              no todo aparece junto: primer elemento a 0 s, segundo a 0.08,
                        tercero a 0.16. Es jerarquia de la informacion
escala con opacidad     escalar acompanado de opacidad se lee mejor que escalar solo
brillos y fades         para llevar la vista a un lugar del HUD
microanimaciones        +5% de escala, un cambio breve de opacidad, un desplazamiento
                        chico, un temblor de pocos cuadros: alcanza para llamar la atencion
el evento lo dispara    la informacion aparece cuando ocurre: la animacion la dispara un
                        evento (en Unreal, un dispatcher), no un sondeo
no se anima el layout   nunca tamano ni margenes: se anima la transform del render
```

**Tres tiempos de transición**, según lo que pide el momento:

```txt
utilitaria    casi inmediata         abrir el inventario por decima vez
contextual    breve y controlada     pasar de explorar a pelear
dramatica     lenta, si el contexto  un final; genera presion
              lo permite
```

**Dos cadenas que sirven de plantilla:**

```txt
recibir dano   dano -> flash -> barra de vida -> temblor -> sonido
un boton       normal -> sobre -> presionado -> respuesta
               (cada estado cambia escala, color, posicion u opacidad)
```

El ritmo: lento frustra, rápido no se entiende. Depende del contexto y de la estética, no de un número universal.

## Cómo se especifica

Una tabla de pistas, que es lo que la IA entrega y lo que después verifica:

```txt
elemento | propiedad | desde -> hasta | inicio | duracion | curva | evento que la dispara
```

La curva se escribe por lo que hace la velocidad —*llega frenando*, *overshoot leve*— y no por el nombre de un programa (`Curvas e interpolacion`).

## Con qué opera la IA

```txt
en Unreal     ver Unreal para motion graphics
en la web     la especificacion pasa a Programacion, que la implementa en CSS o JS;
              la IA verifica los valores en el codigo
en Blender    ver En un video animado en Blender
```

## Qué verifica

```txt
se mide     que cada pista de la implementacion coincida con la tabla: inicio, duracion,
            curva; que ninguna anime tamano ni margenes; cuantos elementos se mueven a la
            vez en cada transicion
se juzga    si la vista va adonde tiene que ir
```

## En un video animado en Blender

**Caso:** interfaz animada (HUD, menú, tutorial, pausa, carteles) dentro de un video que no se puede pausar, armada en Blender. Salió de un video de gameplay animado por claves (2026-11). La frontera con UI/UX no cambia: cuánto entra, cuánto dura en pantalla y dónde va sigue siendo de UI/UX cuando hay `UXS`; acá está cómo entra, se mueve y sale.

1. **Cada caja entra sola.** La caja grande llega primero; cada pieza hija entra 2-5 cuadros después de la anterior, el borde cierra 2-4 cuadros después y el texto llega último. Nunca dos arranques en el mismo cuadro.
   Por qué: el docente vio los menús "muy en bloque" y pidió que las cajas entraran por separado; así quedó y la auditoría lo dio por cerrado.
2. **Entrada con anticipación, pasada y asiento; salida acelerando.** Entrada: anticipación ~5 % en 2-3 cuadros, pasada ~11 % (10-14), contra-pasada 3-4 %, asiento con velocidad cero; ~10 cuadros por caja en lo rápido, 18-24 en menús. Salida: anticipación 4-8 %, final en ease-in, lo chico primero y la caja al final.
   Por qué: el owner pidió rebote y "que nada choque seco"; un verificador midió la pasada en 28 de 29 entradas y la anticipación en 21 de 21 salidas.
3. **El texto dura lo que se tarda en leerlo.** Piso: 2 s (50 cuadros a 25 fps) hasta 6 palabras, +1 s por línea más.
   Por qué: un auditor juzgó que 15 palabras en 3 filas durante 1,8 s no se leen, sin prueba con personas; se bajó a una línea de ~5 palabras.
   **Convive con** `14_UI_HUD_y_menus` §Baseline numérico ("2.5–4 s | Alcanza para leer 6–8 palabras"). Caso de esta: un aviso dentro de un video sin pausa, que corta el ritmo del espectador. Caso de aquella: una notificación de HUD de juego. Porqué: en el video el texto frena todo lo demás y el espectador no lo puede volver a abrir; en el juego convive con el control.
4. **Los carteles van anclados a la pantalla, donde no hay personaje.** Tercio superior o esquina libre. Ninguno sobre la cabeza; la banda se oculta en la pausa.
   Por qué: carteles pegados a la cabeza y estrellas gigantes sobre la barra de vida se marcaron en cinco revisiones.
5. **Texto de 30 px o más a 1080, sobre paneles opacos.** 30 px y ~40 px se leyeron en cuadros fijos; 14 px no. Paneles al 92-100 % de opacidad; números sobre cielo con borde oscuro.
   Por qué: el personaje se transparentaba detrás del panel del tutorial hasta que se subió la opacidad.
   **Avanza** `14_UI_HUD_y_menus` §Baseline numérico ("≥28 px @1080p (~2.6% de la altura)"): el piso medido sobre un render 3D, y la opacidad del panel.
   **Convive con** `14_UI_HUD_y_menus` §Patrones que funcionan ("rectángulo semitransparente al 40–60% detrás de todo texto sobre imagen"). Caso de esta: paneles sobre una escena 3D en movimiento, con destellos de luz. Caso de aquella: texto sobre el gameplay de un juego. Porqué: detrás de un panel al 40-60 % se leía el personaje en movimiento y los destellos lavaban el texto.
6. **Titila una sola cosa: la que el juego espera.** Una tecla a la vez, con ciclo de 10-12 cuadros; el tope de cambios por segundo está en `RA-015` regla 4. Una ayuda fija de teclas no resalta ninguna: si no pueden reaccionar todas las de una clase, no reacciona ninguna.
   Por qué: la tira resaltaba cuatro teclas y nunca las de dirección; el owner lo leyó como un error y pidió una ayuda fija.
7. **El marcador de objetivo va sobre el blanco y avisa antes.** Al menos 12 cuadros de aviso; si el blanco está fuera del plano, indicador de borde del lado por donde llega. Entra con pasada, vive mientras espera, cierra en cadena y destella al golpe. Sin zonas dibujadas en el piso.
   Por qué: el owner pidió entender a quién golpea el rayo ("es una simulación de gameplay, no un video") y después sacó el abanico del piso; con los marcadores abiertos 22 cuadros, un auditor juzgó que se entiende.
8. **Una demo de menú se anima como una persona.** Cursor en arco (desvío 7-13 % de la recta), viaje de 0,3-1,4 s, sobrepaso de 3-9 px corregido en 3 cuadros, clic 6-7 cuadros después de llegar; el panel abre después del clic; nada quieto más de 9 cuadros. Se estiran las esperas, no las animaciones; si no alcanza, se sacan acciones.
   Por qué: el owner pidió que la pausa "no corra tan rápido" porque "tiene que parecer que una persona lo usa"; se alargó la mitad y se sacaron dos acciones.
9. **Un paso del tutorial por vez.** Cero cuadros en que conviven piezas del paso que sale y del que entra; solo se adelantan salidas.
   Por qué: el owner vio al personaje del paso siguiente "medio bug" entre dos pasos; volvió tres veces hasta medirlo por cuadro.
10. **En Blender, la interfaz cuelga de la cámara.** Raíz hija de cada cámara a 0,2 × lente/26 m, para que un píxel valga igual en todas. Un vacío por elemento; visibilidad con claves `CONSTANT`; color con el color de objeto; una sola material. Todo lo que tiene transparencia se revisa en EEVEE.
    Por qué: con dos materiales EEVEE ignoró el orden de capas, y Workbench no respeta el alfa.

Fuente: trabajo de un video de gameplay animado por claves en Blender (2026-11): menú, HUD, tutorial y pausa con la devolución del docente sobre los menús y las del owner sobre ritmo y teclas.

## Cómo pedírselo

```txt
"Anima el menu principal de <juego>: logo y botones, entrada contextual, escalonado
 0.08 s, boton con sus cuatro estados. Entregame la tabla de pistas."
```

Es, casi literal, la tarea de la clase.

## Lo que no hace

No decide qué estados tiene una pantalla ni qué se comunica: UI/UX. No implementa la lógica: Programación.
