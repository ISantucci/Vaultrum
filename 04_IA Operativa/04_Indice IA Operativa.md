# IA Operativa

Cuarta capa de Vaultrum. No es conocimiento de dominio (eso es el Core), ni trabajo asistido (eso es la Agencia): es la capa que cuida **cómo una IA opera Vaultrum**.

Vaultrum se da de contexto a una IA con ventana y tokens limitados. Esta capa existe para que esa operación sea eficiente, clara y sostenible: gastar bien los tokens, promptear con criterio y operar el vault sin romperlo.

---

## Por qué es una capa aparte

Hay dos sentidos de "IA" en Vaultrum, y conviene no mezclarlos:

- **IA para el juego** — pathfinding, NPCs, percepción. Vive en el Core (`03_VaultrumAi`). Es conocimiento de dominio.
- **IA que opera Vaultrum** — la que lee el vault, gasta tokens, sigue prompts. Es *esta* capa. Es conocimiento meta, sobre la operación del sistema.

Esta capa operacionaliza el **principio 8** ("escribirás para personas e IAs"): hasta ahora enunciado, acá desarrollado.

---

## Contenido

### [[01_Cuidado de tokens]]
El Token Budget como Frame Budget del contexto. Medir antes de podar. La fórmula costo × cantidad × frecuencia aplicada al contexto. Problemas típicos (acumulación, recarga, duplicación).

### [[02_Prompteo]]
Anatomía de un prompt operativo vaultrumita. Cómo dar Vaultrum de contexto sin saturar. Las skills de las áreas *son* prompts.

### [[03_Operar Vaultrum]]
Cómo una IA debe operar el vault: cargar por índices, partir del Core, declarar límites, no inventar.

### [[04_Pass GC de contexto]]
El pass tipo garbage collector que corre **en cada commit** para mantener la operación liviana. Su cadencia es el `Reducir frecuencia de actualización` del Core aplicado a tokens.

### [[05_Modo_Operacion]]
Los dos modos en que la IA opera el vault: **Modo Vaultrum** (usar el sistema para construir el proyecto del usuario) y **Modo Owner** (modificar el sistema mismo, protegido).

### [[06_Medicion de friccion]]
El instrumento que mide el **costo del owner en prompts** y lo separa en visión / aclaración / remedial. Es lo que vuelve falsable la Ley del baseline. No confundir con el conteo de tokens: son dos presupuestos distintos.

### [[07_Despacho de ejecucion]]
El segundo presupuesto de la capa: no qué contexto se carga, sino **dónde corre el trabajo y qué cuesta**. La ley del subagente —escribe el archivo, devuelve un resumen— con su contraejemplo medido, el criterio de reparto entre ejecutor barato y modelo fuerte, y **el mapa de qué superficie corre cada proceso hoy** —Claude, Codex, ChatGPT— con la evidencia de cada fila.

### [[08_Operar el arte]]
Cómo opera la IA las herramientas de arte —Blender, Unreal— y **cómo se le pide** a Vaultrum un trabajo de arte: legibilidad, rigging, texturizado, sprites, motion graphics y UI, VFX. No decide dónde corre el trabajo (eso es `07`): contesta cómo se opera una vez que corre ahí.

### [[09_Legajos de agentes]]
El legajo de cada puesto de `Agentes/`: su XP y, por tipo de tarea, su **nivel de preparación** (R1 a R4) con el estilo de atención que le corresponde —ordenar, entrenar, participar, delegar—, tomado del liderazgo situacional. Cada trabajo se firma al pie del archivo y en un registro encadenado, y cada puesto nuevo tiene alta antes de trabajar: es el área de recursos humanos de Vaultrum. Lo lleva AiCare; el Despacho lo consulta antes de cada orden.

### Herramientas/

`contar_contexto.py` — el contador real de contexto. Mapa del vault por capa, archivos más pesados, costo de una carga concreta contra un presupuesto, y diff antes/después de podar. Es el Profiler de esta capa.

`legajo.py` — los legajos de agentes: firma, evaluación, nivel de preparación por tarea, estilo para la próxima orden e informe de estado. Su registro es historial de uso y no viaja: cada copia arranca en cero.

`vaultrum_trace.py` — el grabador. Anota qué hizo Vaultrum mientras trabaja **sin gastar contexto en anotarlo**: lo invoca Claude Code como hook de tipo `command`, recibe el evento por stdin y su salida no se re-inyecta al contexto, así que cuesta cero tokens. Su regla dura es que si algo falla sale con código 0 y no escribe nada — un grabador roto no puede romper una sesión de trabajo.

`instalar_trace.py` — lo deja andando. Se corre **una vez**, desde la raíz del vault:

```bash
python "04_IA Operativa/Herramientas/instalar_trace.py"
```

Escribe los tres hooks en `.claude/settings.json` sin pisar lo que ya hubiera, corrige el comando si quedó con el intérprete de otra máquina, asegura que `.vaultrum/` esté en el `.gitignore` y corre una prueba real para decir si quedó funcionando.

**Las dos se versionan y viajan en el paquete, y hasta el 2026-09-07 su único manual vivía en `EJ-004.1`, que está en `06_Proyectos/` y no viaja.** Quien clonaba recibía dos herramientas sin instrucciones. Hallazgo de `ARQ-024`; el contrato completo del grabador sigue en su `SOL-004.1`, que es historial de uso y tampoco viaja — por eso lo mínimo para usarlas está acá.

`bandeja/` — el canal entre el productor y los ejecutores que tienen manos: una orden `.md` entra, el observer la ejecuta parado en el proyecto, y el resultado vuelve con su estado. Es `07_Despacho de ejecucion` con una herramienta atrás. Cómo se arranca y qué se versiona: `bandeja/README.md`.

`despacho.py` — el contador de ejecuciones delegadas: cuántas órdenes corrieron, a qué ejecutor, cuánto tardaron y cuántas volvieron en fallo. Lee el log de la bandeja. Es al costo de ejecución lo que `contar_contexto.py` es al de entrada, y cierra la deuda que `07_Despacho de ejecucion` declaraba por escrito. Declara su propio margen: no mide tokens ni plata, y no ve lo que se ruteó sin pasar por la bandeja.

### Skills/

Las dos skills de la capa, una por presupuesto. Ninguna produce trabajo de proyecto: gobiernan cómo opera la IA mientras las áreas producen.

`AiCare` — el Pass GC de contexto. Mide qué está cargado y poda lo que ya no aporta. Su nota es `01_Cuidado de tokens` y `04_Pass GC de contexto`; su instrumento, `contar_contexto.py`.

`vaultrum-despacho` — el despacho de ejecución. Decide quién corre cada trabajo y dónde, verifica la superficie antes de gastar la ejecución y cosecha el resultado. Su nota es `07_Despacho de ejecucion`; sus instrumentos, la `bandeja/` y `despacho.py`. Quien la usa es el `05_Despachante`, agente del Área de Producción: la capa pone el procedimiento, la Agencia pone al responsable.

---

## Relación con la optimización del Core

Esta capa es la **optimización del Core aplicada a la IA en vez de al juego**. El mismo criterio: primero medir, después optimizar; no optimizar por intuición; no sobrearquitecturar.

```
Frame Budget           → Token Budget (ventana de contexto)
costo×cantidad×frecuencia → costo de cargar × cuánto × cada cuánto
GC Alloc / Memory Leak → contexto que se acumula y no se libera
Reducir frecuencia     → correr el pass en cada commit, no cada turno
Cacheo de referencias  → referenciar por índice/wikilink, no recargar
Medir antes de optimizar → medir tokens antes de podar
```

---

## Relación con las áreas

El Core alimenta todas las áreas; la Agencia produce; el Área de Conocimiento gestiona qué vuelve al Core. Esta capa cuida el *cómo* de la IA a lo largo de todo eso.

El **Pass GC** y el **Área de Conocimiento** comparten cadencia (ambos corren en cada commit), pero hacen cosas distintas: Conocimiento decide qué aprendizaje entra al Core; el Pass GC mantiene liviano el contexto de la IA.

---

## Regla de la capa

Esta capa debe practicar lo que predica: ser breve, clara y token-eficiente. Una capa sobre cuidar tokens no puede inflarse.

Y debe practicar lo que predica **también en el medir**: durante un tiempo esta capa decía "medir" y estimaba a ojo. Un pass de optimización sin instrumento es lo que el Core le prohíbe a cualquier optimización de rendimiento. El instrumento ahora existe (`Herramientas/contar_contexto.py`) y declara su propio margen de error.

Primero medir —contando, no estimando—. Después podar. Nunca podar de más.
