## Que es

Tres instrumentos distintos de la misma entrega hacen todos lo mismo: **ocupan el lugar de algo que no está**.

```txt
el stub de la API de Unity      ocupa el lugar del motor, que el entorno no puede correr
el simulador de balance         ocupa el lugar del jugador, que todavía no jugó
la marca verified por dato      ocupa el lugar de la fuente, que no se consultó para ese dato
```

Los tres son legítimos y los tres sirvieron. Lo que decide si un sustituto suma o miente no es su calidad: es si **declara en qué se parece al original y en qué no**.

> **Un sustituto que miente es peor que no tenerlo: le presta la autoridad de una medición a un hecho que no ocurrió.**

Es `Direccion de falla de un guardrail` aplicada a lo que se mide en vez de a quién lo mide. Un stub que inventa una firma no falla: devuelve verde. Un simulador que no reproduce la regla real no avisa: devuelve un balance.

---

## Las tres mitades

### 1. El sustituto se construye antes del volumen

`TL-001` cerró con la deuda *"nadie compiló"*. Recién en `TL-002` se armó el harness —`mono mcs` + stubs fieles de la API de Unity 6— y desde entonces cada cambio se entregó con **0 errores / 0 warnings medidos**, con el gate atrapando errores reales antes de llegar al disco del owner.

> **Cuando el entorno no puede correr el destino real, el piso de entrega es un sustituto ejecutable, y se construye ANTES de escribir volumen de código — no después, para certificar lo ya escrito.**

Un sustituto construido al final se diseña, sin querer, para aprobar lo que ya existe.

### 2. El sustituto declara su fidelidad, y la fidelidad se elige

Los stubs se escribieron con **firmas reales**: para que los errores reales afloren y los deprecados avisen con warning.

> **Un stub que "ayuda" mintiendo una firma es peor que no tener stub.** La comodidad de que compile es exactamente el valor que el instrumento existía para no dar.

Y en el otro sustituto, la fidelidad es la vara: el simulador (`sim.py`) reproduce las reglas reales —targeting por avance, capas tierra/aire, rango mínimo, estrategias, armadura— y juega con **dos jugadores de referencia**:

```txt
jugador competente          tiene que GANAR, con margen declarado (14–20 vidas)
jugador que compra al azar  tiene que PERDER
```

Una sola vara no separa nada: un nivel imposible y un nivel trivial pasan igual si solo se mide uno de los dos. La doble vara es lo que convierte al simulador en instrumento.

Y su límite se declara en el mismo párrafo: **el simulador es un proxy y se dice como tal. No reemplaza el playtest; reemplaza el "a ojo".**

### 3. Cuando lo sustituido es un conjunto de datos, el alcance se marca por registro

Un relevamiento sin marca de procedencia por dato no cierra. Esta mitad es un corolario de `Verificacion parcial declarada` y está escrita ahí, no acá.

---

## Cuando aplica

Siempre que algo ocupe el lugar del original en una medición: stub, mock, simulador, dataset de referencia, dato traído de memoria. Tres preguntas, antes de usar el resultado:

```txt
1. ¿En qué se parece al original, y en qué no? — escrito, no supuesto
2. ¿Su modo de fallar es "avisa" o es "pasa"?
3. Si lo que sustituyo es un conjunto: ¿cada registro dice de dónde salió?
```

---

## Que NO es

**No es pedir fidelidad total.** Un sustituto fiel al 100 % es el original. Lo que se pide es que la distancia esté escrita.

**No convierte al sustituto en el gate.** El harness cierra una clase de errores, no la entrega: la deuda *"nadie abrió el Editor"* siguió abierta las tres entregas y así quedó declarada. Ver `Verificacion parcial declarada`.

**No es un instrumento por cada cosa.** El sustituto se construye cuando el original **no está disponible**, no cuando está a un `open()` de distancia — ahí `Alcance del instrumento` ya dice qué hacer: abrir el original.

---

## El intercambio va a la vista

Decisión del maintainer (2026-11-27): usar un sustituto es un intercambio, y **el intercambio se escribe siempre**. Dos líneas, al lado del resultado:

```txt
Por que el sustituto y no el original   que impedia usar el original en este entorno
Que cambio por usarlo                   que deja de estar probado, y quien lo prueba despues
```

Un resultado medido contra un sustituto que no trae esas dos líneas se lee como medido contra el original, y ahí empieza la mentira que esta nota existe para evitar.

---

## De donde salio

Tres sustitutos de una misma serie de entregas, cada uno con su fidelidad escrita:

| Sustituto | De qué | Fidelidad declarada | Resultado medido |
|---|---|---|---|
| harness de compilación con stubs | del motor | firmas reales de la API; lo deprecado avisa | 0 errores / 0 warnings en dos gates de calidad |
| simulador de balance | del jugador | reglas reales; proxy, no playtest | seis niveles pasados por la doble vara |
| catálogo con marca por registro | de la fuente | `verified` por dato: 8 de 118 | deuda contada; nulos detectados y reparados |

---

## Regla final

Un sustituto vale lo que vale su declaración de distancia con el original.

Si no la trae, no midió: prestó autoridad.
