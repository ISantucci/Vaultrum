# Producción — lo que el `RQ` declara (Pasos 2 y 3)

> Parte de la skill `vaultrum-produccion`. Se carga desde su `SKILL.md`, en el paso que la nombra; no se usa sola.

### Quién declara que Arte aplica: vos, y en el `RQ`

Igual que `UXS`, y por el mismo motivo: **la mitad A de `ART` corre antes que el primer asset**, no después. Fija la dimensión maestra —que sale del `LDS`—, el presupuesto de caras por familia y la paleta. Un proyecto que modela primero y decide la escala después la decide al revés, y eso ya pasó una vez.

```txt
ART aplica    — el entregable tiene assets visuales propios: <cuáles>
ART aplica    — animación por claves: <qué> (08 Animador) · sonido: <qué> (09 Sonidista)
ART no aplica — <qué dimensión falta> : <por qué falta>
                (usa assets de terceros, es sólo lógica, es una herramienta
                 sin representación visual…)
```

**Tu límite:** declarás **si** el entregable tiene arte propio. No decidís la escala, ni el presupuesto de caras, ni la paleta — eso es del `01_Director_Escala`. Es la misma línea que separa marcar un `RQ` como jugable de diseñar el gameplay.

Y una advertencia que el área trae medida: **`ART` tiene dos cortes**, como `QA`. El `ART-XXX.n` cierra un hilo; el `ART-XXX` cierra la entrega y es el único que puede decir si el set es coherente y si entra en presupuesto, porque **eso son propiedades del conjunto**. No lo saltees: doce assets que pasan individualmente pueden ser un set incoherente.

### Quién declara la fase del producto, y si Métricas aplica: vos

Cada fase hace una pregunta distinta —¿vale la pena construirlo? ¿funciona el núcleo? ¿el jugador se comporta como esperaba el diseño? ¿funciona a escala?— y la métrica correcta es la que responde la pregunta de la fase. Sin fase declarada, cualquier área que mida termina contestando la pregunta de otra fase: medir ARPPU en un prototipo que todavía no sabe si su loop funciona.

```txt
Planning         ¿vale la pena construirlo?
Pre-Production   ¿funciona el núcleo?
Production       ¿los sistemas funcionan como deberían?
Testing          ¿el jugador real se comporta como esperaba el diseño?
Pre-Launch       ¿funciona como producto completo antes de escalar?
Launch           ¿qué pasa con el mercado real, a escala?
Post-Launch      ¿cómo evoluciona?
Live Ops         ¿cómo se mantiene y mejora un producto vivo?
```

La fase es **tuya**: la escribís en el cuaderno y la copiás en el `Objetivo` de cada `TL`. Cambia cuando el proyecto cambia de pregunta, no por entrega. El detalle de qué se mide en cada una vive en el Core, en `Fases del producto y que medir`.

Y en cada `RQ`, igual que con `UXS` y `ART`:

```txt
MET aplica    — hay una pregunta sobre lo que el jugador va a hacer, y su respuesta decide algo: <cuál>
MET no aplica — <qué dimensión falta> : <por qué>
                (no juega nadie más que el owner, es infraestructura, es una herramienta sin usuarios…)
```

**Tu límite:** declarás la fase, el objetivo y **si** se mide. No elegís el KPI ni diseñás eventos — eso es del `01_Analista_Objetivo` y el `02_Disenador_Medicion`. Y cuando la lectura vuelve, **decidís vos**: Métricas mide y lee, no decide.

### Quién declara que UI/UX aplica: vos

`UXS` **no cuelga solo del `GDS`**: su mitad A cuelga del `RQ` y corre antes que Game Design. Por eso la decisión es de Producción y se escribe **en el `RQ`**, no en el `GDS`:

```txt
UXS aplica    — el entregable tiene interfaz: <cuál>
UXS no aplica — el jugador no ve, navega ni decide a través de ninguna
                pantalla: no hay menú, HUD ni estado que comunicar.
```

Formato mínimo: `UXS no aplica — <qué dimensión falta> : <por qué falta>`. Un "no aplica" sin la segunda mitad **no cierra el gate**, y se comprueba al cerrar el `VE` con el test del "no aplica".

**Tu límite:** declarás **si** el entregable tiene interfaz. No diseñás la interfaz. Es la misma línea que separa marcar un `RQ` como jugable de diseñar el gameplay.

> Esto habilita un caso que antes no tenía rama: un entregable **con interfaz y sin gameplay** —una herramienta, un instalador, un flujo conversacional— ahora puede pasar por UI/UX sin necesitar un `GDS` del cual colgar.

`LDS` sigue colgando del `GDS`, y es correcto: el espacio jugable no existe sin reglas de juego. La asimetría es real y se declara en vez de aplicar simetría por prolijidad.

Si tres o más `GDS` del timeline van a compartir definiciones (geometría, paleta, contrato de eventos), Game Design abre un **`GDS-XXX.0`** — marco común que cuelga del `TL`, no de un `RQ`. Se registra en el `TL` como parte del alcance.

El Productor decide **qué área toca y en qué orden**, según el RQ. No ejecuta el trabajo de esas áreas: las invoca con el insumo correcto y espera su salida. Cada vez que un área arranca o entrega, la tarjeta de ese trabajo se mueve (Paso 1.6).

**Comienzo de desarrollo =** hay `TL` + al menos un `RQ` con entorno definido, y (si es jugable) su `GDS` y las specs de nivel/interfaz que apliquen, listos para que Programación arranque.
