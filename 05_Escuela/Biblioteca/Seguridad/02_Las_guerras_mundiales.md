---
tipo: seguridad
estado: En la Biblioteca
firma: Escuela Vaultrum · Investigador, Destilador y Validador de Estudio · dos lecturas independientes y auditoría (2026-11-26) · aprobado por el owner (2026-11-27)
mision: EST-026_Mision_Estanteria_de_seguridad
consume: cualquier agente, antes de diseñar o de operar algo que navega, guarda llaves o actúa solo. Se carga el tomo puntual, nunca el estante entero
---

# Seguridad 02 — Las guerras mundiales

> De 1917 a la Guerra Fría: los sistemas que se rompieron por procedimiento y no por fuerza.
> **Enfoque:** defensivo e histórico. Explica por qué algo fue posible y qué lo frenó; no enseña a repetirlo.
> **IP:** hechos con cita y redacción propia. Nunca texto verbatim con copyright.

---

## Para qué sirve este tomo
Entre 1917 y 1960 (con Venona, que siguió hasta 1980) los sistemas criptográficos se mecanizaron y las rupturas dejaron de ser hazañas de un genio solitario para ser trabajo industrial. Lo que se repite en los casos en que algo cayó es que casi nada cayó por fuerza bruta: cayó por reutilización de claves, procedimientos previsibles y hábitos humanos. Este tomo sostiene decisiones de defensa actuales: no reutilizar material secreto, no dejar patrones en lo que se cifra, cuidar el procedimiento tanto como el algoritmo y apilar capas en lugar de confiar en una sola.

## Línea de tiempo
| Año | Qué pasó | Por qué importó | Fuente |
|---|---|---|---|
| 1917 | Gran Bretaña obtiene en México una copia del telegrama Zimmermann y lo entrega a EE. UU. el 22 de febrero. | Un secreto leído por el adversario y una fuente que había que ocultar. | [1] |
| 1918 | ADFGX (1 de marzo) y ADFGVX (30 de mayo); Painvin resuelve claves el 5 de abril y un mensaje clave a comienzos de junio. | Cayó por trabajo analítico. | [2][3] |
| 1932 | Rejewski, Różycki y Zygalski descifran Enigma (31 de diciembre). | Ruptura matemática, no lingüística. | [4] |
| 1938 | Los polacos construyen la bomba (máquina que probaba ajustes posibles de Enigma), mientras Alemania va cambiando el procedimiento de Enigma. | Carrera entre ataque y defensa. | [4][5] |
| 1939 | Japón introduce la máquina Type B (PURPLE, febrero); Polonia entrega sus métodos a Francia y Gran Bretaña en Pyry (25 de julio). | Cooperación que llevó la ruptura a Bletchley. | [12][4] |
| 1940 | Primera bombe británica (18 de marzo), máquina parecida a la polaca que probaba ajustes por otro método; el 1 de mayo Alemania abandona el doble cifrado del indicador (letras iniciales que señalan el ajuste de la máquina). | La bomba polaca queda inútil; el método pasa a depender de cribs (fragmentos de texto claro que se suponen conocidos). | [6] |
| 1941 | En agosto, un operador alemán reenvía casi 4.000 caracteres con la misma clave de mensaje (ajuste inicial que el operador elegía para cada mensaje). | Abre la ruptura de Lorenz/Tunny. | [8][9] |
| 1942 | Tutte deduce la estructura de Lorenz (enero); Enigma naval de cuatro rotores (febrero) y libros de U-559 (octubre); Midway: el aviso falso de falta de agua provoca un mensaje japonés que se traduce el 22 de mayo; navajos en Guadalcanal (7 de agosto). | El año de mayor tensión entre cambio de máquina, captura y engaño. | [9][7][11][14] |
| 1943 | Empieza el análisis serio de Venona (1 de febrero). | Un one-time pad mal fabricado. | [20] |
| 1944 | Primer Colossus entregado el 18 de enero; Mark II el 1 de junio. | Primer computador electrónico programable a gran escala. | [9] |
| 1946 | Gardner lee el primer mensaje de Venona. | Inicia la identificación de espías. | [20] |
| 1949 | Shannon publica su teoría de los sistemas de secreto. | Define el secreto perfecto. | [21] |
| 1980 | Termina Venona (1 de octubre). | Décadas de trabajo sobre tráfico viejo. | [20] |

## Casos

### El telegrama Zimmermann (1917)
- **Qué pasó:** Zimmermann propuso a México una alianza con la recuperación de Texas, Nuevo México y Arizona [1]. La Sala 40 (oficina británica que descifraba mensajes alemanes) tenía libros alemanes recuperados del Báltico y Gran Bretaña había cortado el cable alemán, de modo que el tráfico pasaba por redes neutrales o enemigas [1]. Hall obtuvo una copia en México, en un código más viejo que ya había recuperado en gran parte [1]. Para ocultar a la Sala 40, Gran Bretaña atribuyó el hallazgo a esa copia y EE. UU. descifró el original de Western Union con claves británicas [1].
- **Cómo funcionó la falla o la técnica:** Un mensaje sensible viajó por canales que el adversario podía leer y se retransmitió en un código ya comprometido [1].
- **Qué lo frenó o lo habría frenado:** No usar infraestructura ajena ni retransmitir el mismo contenido en un código viejo.
- **Principio que deja:** Un mensaje es tan seguro como el más débil de sus canales.

### ADFGVX y Painvin (1918)
- **Qué pasó:** Fritz Nebel propuso una doble transposición como segunda etapa, pero sus superiores eligieron una simple; Painvin dijo después que la doble lo habría detenido [2]. Painvin halló dos claves el 5 de abril y descifró hacia el 2 o 3 de junio un mensaje que apuntaba a una ofensiva cerca de Compiègne, lo que permitió a Foch concentrar reservas [2].
- **Cómo funcionó la falla o la técnica:** Es un cifrado de producto, sustitución más reordenamiento; quedaba estructura estadística aprovechable [3].
- **Qué lo frenó o lo habría frenado:** La doble transposición que su inventor había propuesto [2].
- **Principio que deja:** Recortar una capa por comodidad puede ser lo que deja pasar al atacante.

### Enigma: diseño y por qué cayó (1932–1942)
- **Qué pasó:** Los polacos descifraron Enigma con teoría de ciclos y hojas perforadas [4], apoyados en un defecto de procedimiento: la clave de mensaje se cifraba dos veces [5]. Alemania lo abandonó el 1 de mayo de 1940 [6]. En Bletchley, Turing diseñó la bombe y Welchman le añadió el tablero diagonal (pieza que aceleraba la búsqueda de ajustes posibles); se construyeron más de 200 [6]. En febrero de 1942 el Enigma naval de cuatro rotores dejó ciego a Bletchley hasta que los libros capturados de U-559 dieron cribs en forma de partes de clima [7].
- **Cómo funcionó la falla o la técnica:** El reflector impide que una letra se cifre como ella misma, y eso descarta alineaciones de texto probable [5]. La bombe parte de un crib, un trozo supuesto de texto claro [6]. Los operadores elegían claves previsibles (BBB, secuencias de teclado) y los mensajes tenían fórmulas fijas [5].
- **Qué lo frenó o lo habría frenado:** Claves de mensaje aleatorias, sin repetición y sin fórmulas fijas.
- **Principio que deja:** Una propiedad matemática más hábitos humanos previsibles valen más para el atacante que cálculo bruto.

### Lorenz/Tunny y Colossus (1941–1944)
- **Qué pasó:** Lorenz cifraba teleprinter del alto mando con suma módulo 2 [8][10]. En agosto de 1941 un receptor pidió retransmisión y el operador reenvió con la misma clave de mensaje, a mano y con atajos; ese par casi idéntico dio unos 4.000 caracteres de flujo de clave [9]. Tutte dedujo la estructura de la máquina en enero de 1942 sin haberla visto [9]. Flowers construyó Colossus, entregado el 18 de enero de 1944; llegaron a ser diez y se desmontaron tras la guerra [9][10].
- **Cómo funcionó la falla o la técnica:** Dos mensajes con la misma clave se suman y la clave desaparece, y quedan los textos mezclados [8]. Además la máquina generaba una secuencia pseudoaleatoria, no una clave verdaderamente aleatoria [8].
- **Qué lo frenó o lo habría frenado:** No retransmitir con la misma configuración: reiniciar con clave nueva.
- **Principio que deja:** Un reenvío "inocente" con la misma clave puede entregar todo el sistema.

### PURPLE, MAGIC y Pearl Harbor (1939–1941)
- **Qué pasó:** Friedman dirigió la ruptura de PURPLE, Rowlett la condujo y Grotjan, Small y Snyder contribuyeron [12]. Rosen construyó un prototipo y se hicieron tres copias, una para Gran Bretaña [12]. Según la tradición que recoge la NSA, Friedman acuñó "MAGIC" para lo que necesitaba protección extra, y en enero de 1941 la distribución se limitó a diez personas [12]. Hubo tres alertas generales en noviembre de 1941, pero la advertencia final llegó tarde [13].
- **Cómo funcionó la falla o la técnica:** La máquina separaba las letras en dos grupos, de 20 y de 6, y los japoneses enviaban con frecuencia el mismo mensaje por RED y por PURPLE [12].
- **Qué lo frenó o lo habría frenado:** No duplicar contenido por sistemas de distinta fuerza. Del lado aliado, interpretar a tiempo: el COMINT (inteligencia obtenida al interceptar comunicaciones ajenas) no tenía la misión de analizar y los informes del Pacífico llegaban con semanas de retraso [13].
- **Principio que deja:** Duplicar un mensaje por un canal débil anula el fuerte; y leer un secreto no sirve si no llega interpretado a quien decide.

### JN-25 y la trampa de "AF" en Midway (1942)
- **Qué pasó:** La Armada había resuelto lo suficiente de JN-25 para informar a Nimitz, pero el objetivo figuraba solo como "AF" y algunos pensaban en Samoa, Hawái o la costa oeste [11]. De una conversación entre Rochefort y Holmes salió la idea de que Midway enviara en claro un falso aviso de falta de agua [11]. El 22 de mayo de 1942 se publicó la traducción de un mensaje japonés sobre agua para dos semanas, que confirmó que AF era Midway [11].
- **Cómo funcionó la falla o la técnica:** Provocar una reacción en claro que el adversario luego cifra convierte su sistema en un oráculo [11].
- **Qué lo frenó o lo habría frenado:** Verificar por otra vía la información que llega tras un hecho inducido.
- **Principio que deja:** Quien pueda provocar un mensaje puede aprender de la respuesta cifrada.

### Los code talkers navajos (1942–1945)
- **Qué pasó:** Philip Johnston instó a los Marines a reclutar hablantes de navajo; 29 recibieron entrenamiento y diseñaron el primer código [14]. Quince desembarcaron en Guadalcanal el 7 de agosto de 1942 y más de 375 sirvieron en la guerra [14]. El código usaba 211 palabras asignadas a términos militares y letras, memorizadas [14]. En Iwo Jima seis enviaron más de 800 mensajes sin error [14].
- **Cómo funcionó la falla o la técnica:** No hubo falla. El navajo no era escrito, lo que complicaba la interceptación, y la memorización evitaba libros capturables [14].
- **Qué lo frenó o lo habría frenado:** Nada en la guerra; su límite es depender de pocas personas y de que el idioma siguiera siendo ajeno al enemigo.
- **Principio que deja:** Un secreto en la memoria no se captura como un libro, pero tampoco escala.

### SIGABA: la máquina que no cayó en servicio (1940s–1950s)
- **Qué pasó:** Tenía quince ruedas en tres bancos; las de control e índice determinaban el avance de las de cifrado [16]. La NSA la llama la única máquina de cifrado de la guerra que ningún enemigo rompió [15], y los interrogatorios TICOM indicaron que Alemania y Japón no lo lograron [16]. Hubo más de 10.000 máquinas y siguió en uso hasta los años cincuenta [16]. Un trabajo de 2023 en *Cryptologia* (Lasry) describe un ataque que, partiendo de un tramo de texto original ya conocido, corre en menos de 24 horas en una PC de gama alta [16].
- **Cómo funcionó la falla o la técnica:** No hubo falla en servicio. Su avance parecía aleatorio, a diferencia del patrón regular de Enigma [15]. Que esa irregularidad le quitara apoyos al atacante es una inferencia de este tomo, no un dato de la fuente.
- **Qué lo frenó o lo habría frenado:** Nada en servicio; que hoy se rompa en un día muestra que "nunca rota" significa "no rota entonces".
- **Principio que deja:** No aparecer rota no equivale a ser invulnerable.

### Ultra y el dilema de usar sin delatar (1940–1945)
- **Qué pasó:** Las Unidades de Enlace Especial llevaban Enigma a los comandantes: el oficial presentaba el resumen, esperaba y lo destruía [18]. Los receptores no podían referir las señales ni exponerse a ser capturados, y la distribución se manejaba para que nadie delatara la lectura [18]. Sobre Coventry, un descifrado del 11 de noviembre de 1940 aludía a una operación inusual, pero las lecturas eran ambiguas y el Estado Mayor aéreo juzgó probable Londres [17]. GCHQ llama "mito" a que se sacrificara la ciudad para proteger la fuente [17], y Hinsley no ve fundamento para atribuir a Ultra influencia en el Blitz y fecha su aporte desde la primavera de 1941 [19].
- **Cómo funcionó la falla o la técnica:** Es un dilema de explotación: toda acción basada en lo leído puede revelar que se lee [18].
- **Qué lo frenó o lo habría frenado:** Cobertura (otra explicación plausible, como la copia obtenida en México en el caso Zimmermann [1]) y limitar a pocos quienes conocían el origen [18].
- **Principio que deja:** Proteger la fuente a veces cuesta ventaja inmediata; hay que decidirlo de antemano.

### Venona y la teoría de Shannon (1943–1980; 1949)
- **Qué pasó:** Los mensajes soviéticos se codificaban y se sobrecifraban (se cifraban otra vez encima del código) con clave de un solo uso; el fabricante de la KGB produjo unas 35.000 páginas duplicadas, aparentemente por la presión de la guerra [20]. El equipo de Hallock encontró en octubre de 1943 indicios de que la clave se había usado más de una vez y Gardner leyó el primer mensaje en febrero de 1946; solo unos 3.000 se leyeron al menos en parte, y ayudaron a identificar a los Rosenberg, Fuchs y más de 200 personas [20]. Shannon mostró en 1949 que el secreto perfecto exige que interceptar el criptograma no cambie las probabilidades del adversario y una clave al menos tan incierta como el mensaje; el Vernam aleatorio y no repetido es su ejemplo [21].
- **Cómo funcionó la falla o la técnica:** El pad es perfecto solo sin repetición: con duplicados, dos mensajes se alinean y se quita la clave [20][8].
- **Qué lo frenó o lo habría frenado:** Control de calidad en la fabricación y detección de duplicados.
- **Principio que deja:** La teoría garantiza el algoritmo, no la disciplina: un pad usado dos veces ya no es un pad.

## Principios que quedan
1. **Reutilizar clave es el pecado capital.** Venona y el reenvío de Lorenz [20][9].
2. **Los patrones humanos son la entrada del atacante.** Las claves BBB y los inicios fijos de Enigma [5].
3. **Quien conoce un trozo del texto abre todo.** El crib de la bombe y el clima naval [6][7].
4. **Un canal débil anula uno fuerte.** El telegrama Zimmermann y RED/PURPLE [1][12].
5. **No recortar capas por comodidad.** La doble transposición de Nebel [2].
6. **Provocar al adversario hace hablar a su sistema.** AF y Midway [11].
7. **Leer no basta: hay que interpretar a tiempo y proteger la fuente.** Pearl Harbor y Ultra [13][18].
8. **El secreto perfecto existe pero depende de la gestión de la clave.** Shannon y Venona [21][20].

## Aplicación — qué significa para un agente autónomo
Para un agente de IA autónomo en general. Cada punto se lee como condición: aplica si el agente navega, lee archivos, guarda llaves y tokens o respalda su trabajo fuera de su equipo. Las medidas de esta lista son inferencia del tomo: la fuente citada en cada punto sostiene el caso histórico, no la medida actual.

1. **Reutilización (Venona, Tunny).** Riesgo: reusar tokens, nonces o claves, también al reintentar una operación fallida. Freno: valores de un solo uso generados por máquina y reintentos que renuevan el material. El agente debe reconocer un reintento y no reenviar el mismo material [9][20].
2. **Previsibilidad humana (Enigma).** Riesgo: contraseñas o nombres de llave con patrones. Freno: secretos de un generador aleatorio. El agente debe reconocer que "una frase fácil de recordar" es un crib [5].
3. **Capas (ADFGVX).** Riesgo: quitar una protección por comodidad. Freno: doble factor, tokens de alcance mínimo, cuentas separadas; ninguna capa se retira sin revisión. El agente debe reconocer un pedido de "simplificar" que baja una barrera [2].
4. **Mismo dato por dos canales (Zimmermann, PURPLE).** Riesgo: un secreto que sale por un canal fuerte y por uno débil, como un log o un respaldo sin cifrar. Freno: política de qué dato viaja por qué canal y filtros de salida. El agente debe reconocer un secreto hacia un destino sin cifrar [1][12].
5. **Señuelos (Midway).** Riesgo: una página o archivo que provoca una reacción del agente para observarla. Freno: acciones sensibles solo con orden del dueño y registro de lo pedido. El agente debe reconocer información "ofrecida" que busca una respuesta [11].
6. **Alerta sin interpretación (Pearl Harbor).** Riesgo: indicios de compromiso que quedan en un log. Freno: alertas con contexto por un canal independiente. El agente debe reconocer una combinación de señales y escalarla [13].
7. **Proteger la fuente (Ultra).** Riesgo: que el agente revele en issues o commits cómo detectó un intento o qué credencial vio. Freno: filtro de salida sobre lo publicado. El agente debe distinguir qué informar al dueño y qué no exponer [18].

## Límites — lo que no se pudo confirmar
- **Fecha de la ruptura de PURPLE.** Un resultado de búsqueda sugiere septiembre de 1940, pero esa página no se leyó; lo leído solo confirma lecturas hacia enero de 1941 [12].
- **Fecha de Painvin.** Wikipedia dice 2 de junio y su fuente citada titula 3 de junio [2]; el 3 de junio no se pudo contrastar con otra fuente, y Britannica no da fechas [3]. La fecha de diseño de ADFGVX tampoco está confirmada.
- **Zimmermann.** Hay dos fechas, 16 y 19 de enero de 1917, según sea la fecha cifrada o la de la versión publicada [1]. Que el telegrama causara la entrada de EE. UU. es interpretación [1].
- **Doble cifrado de la clave de mensaje.** La fuente polaca no lo menciona; sí la de vulnerabilidades [4][5].
- **Colossus.** Una fuente dice instalado en enero de 1944 [10] y otra entregado el 18 de enero y operativo el 5 de febrero [9]; no se contradicen.
- **Coventry.** GCHQ desmiente el mito, pero no se halló fuente primaria sobre qué se sabía exactamente [17].
- **Navajo.** Cifras de otras fuentes (por ejemplo 400) circulan y no se verificaron [14].
- **SIGABA.** No se encontró fuente que explique por qué resistió; que su avance irregular le quitara apoyos al atacante es inferencia de este tomo [15][16].
- **PURPLE.** La fuente describe la división de las letras en dos grupos, pero no confirma que facilitara el ataque; por eso no se afirma [12].
- **Bomba polaca.** La fecha difiere entre fuentes: septiembre de 1938 según la fuente polaca [4], octubre a noviembre según otras.
- **SIGABA, ataque de 2023.** El artículo de Lasry no se leyó; el dato viene de la página de Crypto Museum y de una cita en una lista de correo [16].
- **Venona.** Las fechas 1942–43 de las páginas duplicadas no están en la fuente leída; las 35.000 páginas son cifra de la NSA [20].

## Fuentes
[1] NSA — The Zimmermann Telegram — https://media.defense.gov/2021/Jun/29/2002751727/-1/-1/0/THE_ZIMMERMANN_TELEGRAM.PDF
[2] Wikipedia — Georges Painvin (apoyo) — https://en.wikipedia.org/wiki/Georges_Painvin
[3] Britannica — Georges J. Painvin — https://www.britannica.com/biography/Georges-J-Painvin
[4] Agencja Wywiadu / Ministerio de Defensa de Polonia — Enigma decryption — https://aw.gov.pl/en/history/enigma-decryption/183,Enigma-decryption.pdf
[5] Codes and Ciphers (Bletchley Park) — The vulnerabilities of the Enigma machine — https://codesandciphers.org.uk/anoraks/vulns.htm
[6] Crypto Museum — Bombe — https://cryptomuseum.com/crypto/bombe
[7] Codes and Ciphers — The Breaking of German Naval Enigma — https://codesandciphers.org.uk/virtualbp/navenigma/navenig9.htm
[8] Codes and Ciphers — The Lorenz Cipher — https://codesandciphers.org.uk/lorenz/fish.htm
[9] Crypto Museum — Lorenz SZ40/42 — https://www.cryptomuseum.com/crypto/lorenz/sz40
[10] Britannica — Ultra: Tunny — https://www.britannica.com/topic/Ultra-Allied-intelligence-project/Tunny
[11] NSA — Water Shortage (Midway) — https://www.nsa.gov/Press-Room/News-Highlights/Article/Article/2644092/water-shortage
[12] NSA — Red and Purple — https://www.nsa.gov/History/Cryptologic-History/Historical-Events/Article-View/Article/2740690/red-and-purple/
[13] NSA — Pearl Harbor — https://www.nsa.gov/History/Cryptologic-History/Historical-Events/Article-View/Article/2740705/pearl-harbor/
[14] Intelligence.gov — Navajo Nation, Inventors of the Unbreakable Code — https://www.intelligence.gov/publics-daily-brief/publics-daily-brief-articles/navajo-nation-inventors-of-the-unbreakable-code
[15] NSA — SIGABA/ECM (Museo Nacional de Criptología) — https://www.nsa.gov/History/National-Cryptologic-Museum/Exhibits-Artifacts/Exhibit-View/Article/2719165/sigabaecm/
[16] Crypto Museum — SIGABA — https://cryptomuseum.com/crypto/usa/sigaba
[17] GCHQ — The bombing of Coventry in WWII — https://www.gchq.gov.uk/information/the-bombing-of-coventry-in-wwii
[18] Wikipedia — Special Liaison Unit (apoyo) — https://en.wikipedia.org/wiki/Special_Liaison_Unit
[19] Hinsley, F. H. — conferencia de 1992 sobre Ultra (King's College London) — https://www.kcl.ac.uk/library/assets/archives/1992-lecture.pdf — (1992)
[20] NSA — VENONA: An Overview — https://media.defense.gov/2021/Jun/29/2002752012/-1/-1/0/VENONA_AN_OVERVIEW.PDF
[21] Shannon, C. — Communication Theory of Secrecy Systems, Bell System Technical Journal 28(4), 1949 (texto) — https://www.eecs.yorku.ca/~roumani/book/repo/files/Shannon1949.txt — (1949)
