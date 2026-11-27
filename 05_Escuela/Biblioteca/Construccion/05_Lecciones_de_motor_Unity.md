---
tipo: construccion
estado: En la Biblioteca
firma: Escuela Vaultrum · cosecha de una entrega real, escrita por Conocimiento y pasada a libro por el Destilador · lectura independiente del Validador de Estudio contra el manual de Unity 6, posterior a la última corrección (2026-11-27) · aprobado por el owner como lecciones de experiencia (2026-11-27)
mision: EST-029_Mision_Lecciones_de_motor_Unity
remite: Testing basado en riesgo, Gates verificables, La fidelidad del sustituto, La fuente unica y el identificador derivado
cruza: 04_Proyecto_editable_en_Unity
---

# Construcción 05 — Lecciones de motor: Unity

> Libro de **experiencia**: cinco hechos de Unity, chicos, que se verifican en una línea y que solo se descubren rompiendo algo. Más la lista de blancos del pase que busca lo que compila limpio y falla al correr.
> **No cubre:** la documentación del motor, que ya existe y es mejor. Acá entra solo lo que costó una entrega en este sistema. Tampoco el criterio general de probar primero donde la falla cuesta más: eso es del Core (`Testing basado en riesgo`) y se **remite**.
> **IP:** conceptos propios + cita al manual. Nunca texto verbatim con copyright.

---

## Índice del libro

- Qué es y por qué se rompe si falta
- Las cinco lecciones
- La lista de blancos del pase adversarial
- Aplicación · Límites · Fuentes

---

## Qué es y por qué se rompe si falta

Un criterio de motor no es conocimiento de dominio: es **la forma de la herramienta**. Es chico, se verifica en una línea, y no está en ningún estudio de diseño: lo da la experiencia. Por eso cada lección va con el caso que la produjo. Sin el caso es una advertencia; con el caso es reproducible.

Las cinco comparten una propiedad que las hace caras: **compilan limpio**. Ningún harness de compilación las atrapa. Fallan al abrir el proyecto, al recargar una escena o al hacer la build.

Este libro crece por historial de errores: cada vez que una entrega paga algo que no estaba escrito, entra acá con su caso. Es la autonutrición del sistema aplicada al oficio.

---

## Las cinco lecciones

### L1 · Un enum serializado es de solo-agregar

Unity guarda un enum por su **valor numérico**, no por su nombre. Si se inserta un valor en el medio o se reordena, todo lo que ya estaba guardado en escenas, prefabs y assets pasa a significar otra cosa, sin error.

```txt
Regla    lo nuevo va al final. O se fijan los numeros a mano (A = 0, B = 1...) y no se tocan.
Caso     los identificadores de torres y enemigos de un tower defense.
Prueba   abrir un asset viejo despues del cambio y mirar que el valor siga siendo el mismo.
```

### L2 · Un `.meta` que ya existe no se pisa

El `.meta` guarda el identificador (GUID) con el que todo el proyecto apunta a ese asset. Regenerarlo con otro GUID rompe cada referencia que apuntaba ahí: aparecen como *Missing*.

```txt
Regla    un generador nunca reescribe un .meta que ya esta en el disco del owner.
         Los GUID nuevos se derivan del nombre, no al azar (ver `La fuente unica y el
         identificador derivado`): asi regenerar da siempre el mismo.
Prueba   regenerar y ver el diff vacio.
```

### L3 · La clase vive en un archivo con su nombre

Una escena o un prefab apuntan a un script por el GUID de su archivo. La regla segura es que la clase y el archivo se llamen igual. En Unity 6 el manual admite que, para `MonoBehaviour` y `ScriptableObject`, Unity a veces resuelve la clase aunque los nombres difieran, pero con límites: si hay varias clases en un archivo elige la que se llama como el archivo, con clases `partial` solo sirve de componente el archivo que se llama como la clase, y avisa con una advertencia cuando no puede emparejar sin ambigüedad. Una clase en un archivo con otro nombre puede compilar y quedar sin poder referenciarse desde una escena autorada.

```txt
Regla    un MonoBehaviour (o ScriptableObject) por archivo, con el mismo nombre
         (no depender de que Unity 6 a veces lo tolere).
Prueba   abrir la escena: el componente no aparece como "script faltante".
```

### L4 · `DontDestroyOnLoad` más recarga de escena da duplicados

Un objeto persistente sobrevive a la recarga. La escena que vuelve a cargar trae otra copia del mismo objeto. Durante el evento de carga conviven los dos, y una búsqueda cualquiera puede devolver el que está por destruirse.

```txt
Regla    toda busqueda prefiere la instancia persistente; la copia nueva se destruye a si misma.
Caso     un buscador de objetos de escena que preferia siempre la instancia persistente.
Prueba   recargar la escena dos veces y contar instancias.
```

### L5 · Lo que solo se crea en runtime puede no estar en la build

Al armar la build, Unity descarta las variantes de shader que ningún asset usa. Un material creado por código que prende una palabra clave —transparencia, emisión— funciona en el editor y sale mal en la build (Unity usa una variante parecida que sí viajó, así que se ve distinto o roto), porque esa variante no viajó.

```txt
Regla    un material "ancla" incluido en la build (referenciado por una escena de la build
         o dentro de una carpeta Resources), con esas palabras clave prendidas,
         mantiene la variante. O se agrega el shader a Always Included Shaders (engorda la
         build). Una coleccion de variantes (ShaderVariantCollection) ayuda a precargar,
         pero no garantiza que la variante no se descarte: se verifica en la build real.
Prueba   se ve solo en una build real. En el editor no falla.
```

---

## La lista de blancos del pase adversarial

Con todo compilando limpio, un pase que fue a buscar estos blancos encontró **diez defectos reales** en una entrega. Entre ellos: perder con el último enemigo mostraba la pantalla de victoria, y un ciclo de deshacer y vender regalaba oro.

```txt
Recarga de escena         referencias nulas despues de recargar; estado que deberia reiniciarse y no
Orden de ejecucion        algo que lee en Awake lo que otro escribe en Awake
Instancias duplicadas     singletons y objetos persistentes (L4)
Suscripciones             eventos a los que alguien se suscribe y nunca se desuscribe
Economia                  deshacer, vender, comprar en el mismo cuadro: ¿se puede fabricar recurso?
Tiempo en pausa           con timeScale 0: ¿que sigue corriendo y que se traba?
Final simultaneo          ganar y perder en el mismo cuadro: ¿cual gana?
```

El pase corre **después del gate de compilación y antes de la validación de entrega**, y es del Área de Control de Calidad. La lista es el punto de partida, no el techo: cada defecto nuevo que no encaja en ningún blanco agrega uno.

---

## Aplicación

```txt
Programacion         lee L1-L5 antes de escribir el SOL de un proyecto Unity
Control de Calidad   usa la lista de blancos en el pase, entre la compilacion y el VE
Level Design / Arte  L2, cuando un generador produce assets
```

Barra de entrada de una lección nueva: **un archivo donde eso rompió algo**. Si no hay caso, no entra.

---

## Límites

```txt
NO es documentacion de Unity: es lo que costo una entrega
NO es una seccion para llenar: cinco con caso valen mas que treinta copiadas del manual
NO reemplaza abrir el Editor ni la build real: L5 solo se ve ahi
NO fija el motor: el criterio de fondo vale para cualquier herramienta con reglas propias.
     Version del caso: Unity 6. L3 y L5 dependen de la version; se revisan al cambiarla.
```

## Fuentes

- Unity Technologies. *Manual* de Unity 6: *Script serialization* (qué se serializa y cómo), *Asset metadata* (identidad en el `.meta`), *Shader variant stripping* (variantes descartadas en la build), *Naming scripts* (nombre de clase y de archivo), *Serialization rules* (enums serializables, dentro de *Script serialization*). *Scripting API*: `Object.DontDestroyOnLoad`, `SceneManager.sceneLoaded`, `ShaderVariantCollection`. Consultadas el 2026-11-27.
- `04_Proyecto_editable_en_Unity`, de este estante: el mecanismo de autoría del que estas lecciones son los bordes.

**Evidencia interna** (no es fuente externa: es de donde salió). Tres entregas de un proyecto Unity del owner: dos soluciones técnicas, una ejecución y un gate de calidad con diez defectos y sus arreglos. Esos artefactos viven en su workspace y no viajan.
