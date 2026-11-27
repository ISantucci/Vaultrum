---
tipo: seguridad
estado: En la Biblioteca
firma: Escuela Vaultrum · Investigador, Destilador y Validador de Estudio · dos lecturas independientes y auditoría (2026-11-26) · aprobado por el owner (2026-11-27)
mision: EST-026_Mision_Estanteria_de_seguridad
consume: cualquier agente, antes de diseñar o de operar algo que navega, guarda llaves o actúa solo. Se carga el tomo puntual, nunca el estante entero
---

# Seguridad 04 — Criptografía moderna

> De 1973 a hoy: no inventar cifrado propio, y poder cambiarlo cuando envejece.
> **Enfoque:** defensivo e histórico. Explica por qué algo fue posible y qué lo frenó; no enseña a repetirlo.
> **IP:** hechos con cita y redacción propia. Nunca texto verbatim con copyright.

---

## Para qué sirve este tomo
Sostiene las decisiones criptográficas de un agente que guarda llaves, firma, respalda y habla con la red: qué primitivas usar, cuáles descartar, y por qué casi nunca conviene escribir criptografía propia. La historia muestra un patrón estable: mientras están vigentes, los algoritmos suelen resistir; lo que cae es la implementación, el manejo de claves y el azar, y con los años también el propio algoritmo. También enseña que toda primitiva envejece, así que el diseño sano es el que permite cambiarla sin rehacerlo todo, algo que hoy importa por la transición poscuántica.

## Línea de tiempo
| Año | Qué pasó | Por qué importó | Fuente |
|---|---|---|---|
| 1973-74 | Un estudio de NBS pide un estándar de cifrado; IBM presenta un diseño derivado de Lucifer. En GCHQ, Cocks (1973) y Williamson (1974) descubren en secreto equivalentes de RSA y Diffie-Hellman. | Nace el estándar civil y la clave pública existe, pero oculta. | [1][5] |
| 1974 | Merkle propone en un proyecto universitario cómo acordar un secreto por canal inseguro (publicado en 1978). | Primera idea pública de intercambio de claves. | [4] |
| 1975-77 | DES se publica para comentarios (1975) y como FIPS 46 (15 de enero de 1977), con clave de 56 bits. | Estándar abierto, pero con polémica por la clave corta. | [1] |
| 1976 | Diffie y Hellman publican "New Directions in Cryptography". | Clave pública y firma digital como ideas públicas. | [3] |
| 1977 | Rivest, Shamir y Adleman presentan RSA. | Primer sistema práctico de cifrado y firma con clave pública. | [7] |
| 1993-94 | Clipper con custodia de claves (copia de las claves guardada para que otros puedan abrir los mensajes); Blaze halla un fallo en su mecanismo en 1994. | La puerta trasera "para los buenos" se rompió por su diseño. | [9] |
| 1997-2001 | NIST abre un concurso público para AES; Rijndael gana el 2 de octubre de 2000 y es FIPS 197 el 26 de noviembre de 2001. | Estándar elegido con transparencia. | [16] |
| 1998 | La EFF rompe DES con una máquina de menos de 250.000 dólares. | Demostración de que 56 bits era insuficiente. | [2] |
| 2004 | Wang y colegas anuncian colisiones en MD5 completo. | Primera caída seria de un hash masivo. | [14] |
| 2007-2015 | Se sospecha de Dual_EC_DRBG (2007); en 2013 se reporta la puerta trasera; NIST lo saca de su guía en 2014 y lo retira formalmente en 2015. | Un estándar de azar pudo estar viciado. | [18] |
| 2014 | Heartbleed (7 de abril); POODLE contra SSL 3.0. | Fallas de implementación y de protocolo viejo. | [11][12] |
| 2017 | SHAttered: primera colisión práctica de SHA-1 (23 de febrero). | El fin de SHA-1 se vuelve concreto. | [15] |
| 2018 | TLS 1.3 (RFC 8446). | Elimina opciones viejas y exige secreto hacia adelante (robar una clave hoy no abre lo cifrado antes). | [13] |
| 2024 | NIST publica FIPS 203, 204 y 205 (13 de agosto). | Primeros estándares poscuánticos. | [24] |
| 2025 | NIST elige HQC (11 de marzo) como respaldo de ML-KEM, el método de acuerdo de claves pensado para resistir computadoras cuánticas. | Segunda familia matemática por si cae la primera. | [25] |
| 2026 | NIST IR 8547 final (27 de octubre): RSA y ECC deprecados tras 2030 y prohibidos tras 2035. | Calendario concreto de migración. | [26][30] |

## Casos
### DES: la clave de 56 bits y las S-boxes (1973-1998)
- **Qué pasó:** NBS pidió propuestas en 1973 y 1974; IBM presentó un diseño basado en el Lucifer de Feistel [1]. La NSA participó en las S-boxes (tablas fijas que mezclan los bits dentro del cifrado) y empujó hacia una clave menor; se acordaron 56 bits, y Diffie y Hellman criticaron en 1975 la clave y las S-boxes [1]. El Senado concluyó en 1978 que la NSA no manipuló el diseño; en 1990 Biham y Shamir publicaron el criptoanálisis diferencial y las S-boxes lo resistían [1]. En julio de 1998 la EFF ganó el desafío DES II con una máquina de menos de 250.000 dólares [2].
- **Cómo funcionó la falla o la técnica:** 56 bits era poco frente a hardware especializado: probar todas las claves se volvió barato. Lo de las S-boxes fue un problema de transparencia: sin conocer los criterios, nadie podía descartar una debilidad.
- **Qué lo frenó o lo habría frenado:** Una clave más larga; Triple DES como parche y luego AES (concurso abierto de NIST, Rijndael elegido en 2000, FIPS 197 en 2001) [16]. NIST retiró DES en 2005 [1].
- **Principio que deja:** El tamaño de la clave es una decisión de seguridad, y un diseño opaco genera desconfianza aunque sea correcto.

### La clave pública, pública y secreta (1973-1977)
- **Qué pasó:** Diffie y Hellman describieron en 1976 el acuerdo de claves por canal público y las firmas digitales [3]. Merkle había escrito su idea en 1974 [4]. RSA se presentó en 1977 [7]. En diciembre de 1997 GCHQ reveló que Ellis, Cocks y Williamson habían llegado antes a lo equivalente: Cocks en 1973, Williamson en 1974 [5][6].
- **Cómo funcionó la falla o la técnica:** Su fuerza descansa en problemas matemáticos fáciles en un sentido y difíciles al revés, como el logaritmo discreto (cálculo inverso de una potencia, muy costoso de resolver) [3]. Ya no hace falta compartir un secreto antes de hablar. La debilidad típica no es la matemática sino el uso: RSA sin relleno es predecible y un generador de azar pobre produce primos repetidos que permiten factorizar claves [7].
- **Qué lo frenó o lo habría frenado:** Rellenos modernos como OAEP (que vuelve impredecible el mensaje) y buena entropía (grado de azar real disponible para generar algo imprevisible) en la generación de claves [7].
- **Principio que deja:** La idea puede ser sólida y el uso concreto no; en cripto, los descubrimientos secretos no protegen a nadie hasta que se examinan en público.

### Las crypto wars: exportación, PGP y Clipper (1991-2000)
- **Qué pasó:** El cifrado estaba en la lista de municiones; las versiones de exportación de SSL se redujeron a 40 bits [8]. Zimmermann distribuyó PGP en 1991, fue investigado por exportación desde 1993 (cerrado en 1996 sin cargos) y en 1995 publicó el código en un libro [10]. Clipper (1993) incluía custodia de claves y un cifrado secreto, Skipjack, desclasificado en 1998 [9]. En noviembre de 1996 el cifrado comercial salió de esa lista y en 2000 se simplificó la exportación [8].
- **Cómo funcionó la falla o la técnica:** Clipper agregaba un campo de acceso para la policía protegido por un control de apenas 16 bits; Blaze mostró en 1994 que se podía fabricar uno que pasara la verificación sin servir para recuperar la clave [9]. Debilitar el cifrado por política dejó clientes inseguros durante años [8].
- **Qué lo frenó o lo habría frenado:** La revisión pública y el rechazo del mercado; Clipper se abandonó hacia 1996 [9].
- **Principio que deja:** Una puerta trasera para los buenos es una puerta, y un diseño secreto no se puede auditar.

### SSL/TLS: de dónde fallaron los protocolos (1995-2018)
- **Qué pasó:** RFC 7457 clasifica los ataques conocidos: POODLE (relleno en SSL 3.0), BEAST (vector de inicialización predecible en TLS 1.0), CRIME (compresión), Lucky Thirteen (tiempo de respuesta del relleno) y las debilidades del RC4; Heartbleed es un error de programación, no del protocolo [11]. Heartbleed se hizo público el 7 de abril de 2014 y permitía leer memoria del servidor, incluidas claves privadas [12]. También hay ataques de degradación: quitar el cifrado o forzar versiones viejas [11].
- **Cómo funcionó la falla o la técnica:** Dos categorías distintas. De diseño: aplicar MAC antes de cifrar (calcular primero el código de control y luego cifrar todo) y verificar el relleno deja un oráculo (pista que el sistema da sin querer sobre datos secretos), y negociar versiones permite que un atacante empuje hacia la peor. De implementación: falta una comprobación de límites [11][12][22].
- **Qué lo frenó o lo habría frenado:** TLS 1.3 deja solo cifrados autenticados, exige secreto hacia adelante, elimina RSA estático, compresión y renegociación, y agrega protección contra degradación [13]. Para Heartbleed: actualizar, revocar y reemitir certificados, cambiar contraseñas [12].
- **Principio que deja:** Cada opción heredada en un protocolo es superficie de ataque; hay que poder borrarla.

### MD5 y SHA-1: la caída de los hashes (1996-2017)
- **Qué pasó:** Dobbertin halló una colisión en la función de compresión de MD5 en 1996; en 2004 Wang y colegas lo hicieron con el hash completo [14]. En 2008 se usaron colisiones para convertir un certificado legítimo en una autoridad certificadora falsa, y según Microsoft el malware Flame forjó un certificado de firma de código con una colisión en 2012 [14]. El 23 de febrero de 2017 CWI y Google presentaron SHAttered, la primera colisión práctica de SHA-1, con un costo enorme (más de 6.500 años de CPU) pero muy inferior a la fuerza bruta [15]. En diciembre de 2022 NIST anunció el retiro de SHA-1, con plazo hasta fines de 2030 para migrar [29].
- **Cómo funcionó la falla o la técnica:** Una colisión son dos entradas distintas con la misma huella. Si una firma o un certificado confía en la huella, una entrada inocente puede sustituirse por otra [14][15].
- **Qué lo frenó o lo habría frenado:** Migrar a la familia SHA-2 o SHA-3 apenas aparecen las primeras grietas teóricas, y no esperar a la demostración práctica.
- **Principio que deja:** Cuando un hash muestra grietas teóricas, el reloj ya corre.

### Dual_EC_DRBG: el azar con posible puerta trasera (2004-2015)
- **Qué pasó:** Fue uno de cuatro generadores aprobados en NIST SP 800-90 (2006) [18]. En 2007 Shumow y Ferguson mostraron que quien conociera ciertos valores secretos podría recuperar el estado interno a partir de poca salida [18]. En 2013, documentos de Snowden publicados por el New York Times indicaron que la NSA lo insertó; NIST recomendó no usarlo y lo retiró en 2014 y 2015; Reuters informó de un pago de 10 millones de dólares a RSA [18]. En 2015 Juniper reveló que su firmware ScreenOS usaba el generador con valores sospechosos [18].
- **Cómo funcionó la falla o la técnica:** Un generador de números aleatorios con constantes elegidas por una parte puede permitirle predecir el "azar" de todos. Quien predice el azar predice las claves [18].
- **Qué lo frenó o lo habría frenado:** Preferir generadores sin constantes inexplicadas; auditar los parámetros. Las curvas de NIST motivaron proyectos de curvas con diseño verificable [17].
- **Principio que deja:** Todo lo que sale de un generador de azar es tan fuerte como el generador.

### Contraseñas: sal, costo y por qué no en claro (1976-hoy)
- **Qué pasó:** Diffie y Hellman ya describían guardar f(contraseña) y no la contraseña, y atribuían la idea a Needham [3]. El crypt de Unix tenía costo fijo y sal de 12 bits, y pasó de pocos hashes por segundo en 1977 a más de 200.000 en 1999 [20]. Provos y Mazières crearon bcrypt con costo ajustable (1999) [20]. OWASP hoy recomienda Argon2id, luego scrypt, y bcrypt solo en sistemas heredados [19]; Argon2 tiene RFC 9106 (2021) [21].
- **Cómo funcionó la falla o la técnica:** Un hash rápido como MD5 o SHA-256 permite probar enormes cantidades de candidatas en GPU; la sal única por usuario impide tablas precalculadas y evita que se vean claves repetidas [19]. Las funciones con memoria exigen más recursos al atacante [19].
- **Qué lo frenó o lo habría frenado:** Funciones lentas con sal, costo reajustable y rehash en el siguiente ingreso [19].
- **Principio que deja:** El costo de verificar una contraseña debe poder subir con el hardware.

### Secreto hacia adelante, cifrado autenticado y Signal (2000s-hoy)
- **Qué pasó:** Los modos CBC de TLS hasta 1.2 aplicaban MAC antes de cifrar, que no es seguro en general; Bellare y Namprempre mostraron que cifrar y luego autenticar sí lo es [22]. ChaCha20-Poly1305 apareció en 2015 como alternativa a GCM en protocolos de internet [22] y se estandarizó para TLS en 2016 (RFC 7905) [31]. TLS 1.3 solo admite cifrados autenticados y obliga al secreto hacia adelante [13]. El Double Ratchet de Signal deriva una clave distinta por mensaje y la borra, y se recupera tras un compromiso en cuanto llegan nuevos intercambios [23].
- **Cómo funcionó la falla o la técnica:** Cifrar sin autenticar permite alterar el texto o aprovechar oráculos de relleno; sin secreto hacia adelante, robar una clave larga descifra todo el tráfico archivado [22][23].
- **Qué lo frenó o lo habría frenado:** Modos AEAD (cifrado que además comprueba que nadie alteró el mensaje), claves efímeras y borrado de claves usadas [13][23].
- **Principio que deja:** Cifrar sin autenticar es incompleto, y una clave de larga vida no debe proteger el pasado.

### La transición poscuántica y "cosechar ahora, descifrar después" (2016-hoy)
- **Qué pasó:** NIST publicó el 13 de agosto de 2024 ML-KEM (FIPS 203), ML-DSA (FIPS 204) y SLH-DSA (FIPS 205) [24]; en marzo de 2025 eligió HQC, basado en códigos, como respaldo [25]; FIPS 206 (FN-DSA) seguía sin estándar final a mediados de 2026 [28]. El IR 8547 final (27 de octubre de 2026) depreca RSA y ECC tras 2030 y los prohíbe tras 2035 [26][30]. "Cosechar ahora, descifrar después" es guardar hoy tráfico cifrado para abrirlo cuando exista una computadora cuántica útil; afecta datos de vida larga [27].
- **Cómo funcionó la falla o la técnica:** El algoritmo de Shor rompería RSA y las curvas elípticas en una computadora cuántica grande [17]. Lo que se roba hoy puede leerse mañana, así que el riesgo existe antes de que la máquina exista [27].
- **Qué lo frenó o lo habría frenado:** Intercambios híbridos (clásico más poscuántico) en TLS y otros protocolos para datos de larga vida, e inventario de dónde se usa cada algoritmo [26][27].
- **Principio que deja:** Migrar antes de la urgencia, y diseñar para poder cambiar de algoritmo.

## Principios que quedan
1. **No inventar criptografía propia:** usar bibliotecas auditadas con primitivas estándar; AES ganó confianza con un concurso público [16], mientras Clipper (secreto) y Dual_EC (parámetros sin explicar) la perdieron [9][18].
2. **Mientras un algoritmo está vigente, lo que suele fallar es la implementación:** Heartbleed fue un error de programación, no una debilidad matemática [11][12]; los algoritmos que cayeron lo hicieron por envejecer (principio 5).
3. **El azar es parte del sistema:** un generador viciado o con poca entropía compromete claves enteras [7][18].
4. **Las claves se gestionan, no solo se generan:** tamaño, custodia y rotación decidieron DES, el escrow de Clipper y las revocaciones tras Heartbleed [1][9][12].
5. **Toda primitiva envejece, y hay que poder cambiarla:** DES, MD5, SHA-1, SSL 3.0 y RC4 cayeron en secuencia; las especificaciones nuevas borran lo viejo [1][11][13][14][15].
6. **Lo barato llega antes de lo que se dice:** se afirmó que romper DES era carísimo y en 1998 costó menos de 250.000 dólares [2].
7. **Cifrar no es autenticar:** modos AEAD y cifrar-luego-autenticar [13][22].
8. **Las contraseñas se guardan con sal y función lenta ajustable,** nunca en claro [19][20].
9. **Las puertas traseras debilitan a todos:** Clipper se rompió por su propio diseño [9]; de Dual_EC se sospechó una puerta trasera para quien conociera ciertos valores, y en 2015 Juniper reveló que sus equipos lo usaban con valores sospechosos [18].
10. **Los datos con vida larga ya están en riesgo:** "cosechar ahora, descifrar después" [27].

## Aplicación — qué significa para un agente autónomo
1. **Criptografía casera.** Riesgo: el agente escribe su propio cifrado "rápido" para un respaldo. Freno de máquina: solo bibliotecas auditadas (libsodium, age, GnuPG, OpenSSL) con parámetros por defecto; ningún código con XOR o mezclas propias llega a producción. El agente debe tratar "hagamos nuestro cifrado" como señal de parada [16][18].
2. **Respaldos fuera del equipo.** Riesgo: subir datos sensibles en claro a un repositorio remoto, aunque sea privado. Freno: cifrar con un modo autenticado antes de subir, con la llave guardada aparte del repositorio. El agente debe reconocer archivos con secretos (llaves, `.env`, tokens) y negarse a subirlos sin cifrar [22].
3. **Llaves SSH y tokens.** Riesgo: llaves de vida larga sin rotación. Freno: llaves por función con permisos mínimos, rotación periódica, y revocación inmediata ante sospecha. El agente debe reconocer una filtración posible (token en logs o en el historial de git) y pedir rotarla [12].
4. **Verificación de TLS y de descargas.** Riesgo: desactivar la verificación de certificados "para que funcione" o aceptar versiones viejas de protocolo. Freno: política que prohíbe desactivar la verificación y exige TLS 1.2 o superior. El agente debe reconocer una instrucción que pide ignorar certificados o forzar un protocolo viejo [11][13].
5. **Hashes e integridad.** Riesgo: verificar descargas o firmas con MD5 o SHA-1. Freno: allowlist de SHA-256 o superior (y Argon2id o bcrypt con sal para contraseñas propias). El agente debe rechazar una verificación que solo ofrece un hash roto [14][15][19].
6. **Azar en un dispositivo de pocos recursos.** Riesgo: generar llaves en el primer arranque, con poca entropía. Freno: generar las llaves una vez que el sistema lleva tiempo funcionando, y no clonar imágenes con llaves incluidas. El agente debe reconocer llaves idénticas entre dispositivos como señal de falla [7][18].
7. **Agilidad criptográfica y poscuántica.** Riesgo: respaldos de larga vida protegidos solo con RSA o curvas, que pueden ser cosechados hoy. Freno: inventario de algoritmos, uso de intercambios híbridos cuando estén disponibles, fecha de revisión del esquema. El agente debe registrar qué algoritmo protege qué dato y avisar cuando uno se acerque a su deprecación [26][27].

## Límites — lo que no se pudo confirmar
- **Tamaño de clave de Lucifer.** Dicen que era mayor que 56 bits, pero la fuente consultada no da el dato [1].
- **Cuánto influyó la NSA en los 56 bits.** Se acordó un compromiso tras presión de la NSA; el Senado (1978) sostuvo que no manipuló el diseño. Versiones en disputa [1].
- **Si IBM conocía el criptoanálisis diferencial en 1974** y la NSA le pidió callarlo: lo reporta Steven Levy; no se verificó en un documento primario [1].
- **Fecha del descubrimiento de Ellis.** La nota de Schneier consultada ubica su trabajo en 1960, mientras otras versiones hablan de 1969 o 1970; la página de GCHQ no da año para Ellis, y la de Williamson tampoco [5][6]. No se afirma.
- **Pago de NSA a RSA** (10 millones): Reuters lo informó; RSA negó un "contrato secreto" sin negar con claridad el pago. Sigue siendo un reporte, no un hecho judicial [18].
- **Puerta trasera en Dual_EC:** la sospecha técnica es sólida y hay reportes de filtraciones, pero no se consultó un documento primario [18].
- **Estado de FIPS 206 y del borrador de HQC:** solo fuentes secundarias, de mediados de 2026; no se confirmó que haya salido el borrador público de ninguno de los dos. NIST anunció en marzo de 2025 que el borrador de HQC saldría en cerca de un año y el estándar final en 2027 [25][28].
- **NIST IR 8547 final:** la página oficial de NIST confirma el título y la fecha (27 de octubre de 2026); el calendario de 2030 y 2035 se apoya en la nota de la Cloud Security Alliance, una fuente secundaria [26][30]. Según esa nota, la versión final aplica las dos fechas a todos los algoritmos de clave pública que una computadora cuántica rompería, sin importar el tamaño de la clave; el borrador de 2024 solo retiraba los más débiles en 2030. El documento de NIST no se leyó completo.

## Fuentes
[1] Wikipedia — Data Encryption Standard — https://en.wikipedia.org/wiki/Data_Encryption_Standard — (apoyo)
[2] Electronic Frontier Foundation — Cracking DES — https://w2.eff.org/Privacy/Crypto/Crypto_misc/DESCracker — (1998)
[3] W. Diffie y M. Hellman — New Directions in Cryptography, IEEE Trans. Information Theory — https://www-ee.stanford.edu/~hellman/publications/24.pdf — (1976)
[4] Wikipedia — Merkle's Puzzles — https://en.wikipedia.org/wiki/Merkle%27s_Puzzles — (apoyo)
[5] B. Schneier — The Secret Story of Non-Secret Encryption — https://www.schneier.com/essays/archives/1998/04/the_secret_story_of — (1998)
[6] GCHQ — James Ellis — https://www.gchq.gov.uk/person/james-ellis — (sin fecha)
[7] Wikipedia — RSA cryptosystem — https://en.wikipedia.org/wiki/RSA_cryptosystem — (apoyo)
[8] Wikipedia — Export of cryptography from the United States / Crypto Wars — https://en.wikipedia.org/wiki/Crypto_Wars — (apoyo)
[9] Wikipedia — Clipper chip — https://en.wikipedia.org/wiki/Clipper_chip — (apoyo)
[10] Wikipedia — Pretty Good Privacy — https://en.wikipedia.org/wiki/Pretty_Good_Privacy — (apoyo)
[11] IETF — RFC 7457: Summarizing Known Attacks on TLS and DTLS — https://www.rfc-editor.org/rfc/rfc7457 — (2015)
[12] Codenomicon / Neel Mehta — The Heartbleed Bug — https://heartbleed.com/ — (2014)
[13] IETF — RFC 8446: TLS 1.3 — https://www.rfc-editor.org/rfc/rfc8446 — (2018)
[14] Wikipedia — MD5 — https://en.wikipedia.org/wiki/MD5 — (apoyo)
[15] CWI Amsterdam y Google — SHAttered — https://shattered.io/ — (2017)
[16] Wikipedia — Advanced Encryption Standard process — https://en.wikipedia.org/wiki/Advanced_Encryption_Standard_process — (apoyo)
[17] Wikipedia — Elliptic-curve cryptography — https://en.wikipedia.org/wiki/Elliptic-curve_cryptography — (apoyo)
[18] Wikipedia — Dual_EC_DRBG — https://en.wikipedia.org/wiki/Dual_EC_DRBG — (apoyo)
[19] OWASP — Password Storage Cheat Sheet — https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html — (vigente)
[20] N. Provos y D. Mazières — A Future-Adaptable Password Scheme, USENIX — https://www.usenix.org/legacy/events/usenix99/provos/provos.pdf — (1999)
[21] IETF/IRTF — RFC 9106: Argon2 — https://www.rfc-editor.org/rfc/rfc9106 — (2021)
[22] Wikipedia — Authenticated encryption — https://en.wikipedia.org/wiki/Authenticated_encryption — (apoyo)
[23] Signal — The Double Ratchet Algorithm (revisión 4) — https://signal.org/docs/specifications/doubleratchet/ — (2025)
[24] NIST — NIST Releases First 3 Finalized Post-Quantum Encryption Standards — https://www.nist.gov/news-events/news/2024/08/nist-releases-first-3-finalized-post-quantum-encryption-standards — (2024)
[25] NIST — NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption — https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption — (2025)
[26] Cloud Security Alliance — Research note: NIST IR 8547 final (resume el documento de NIST) — https://labs.cloudsecurityalliance.org/research/csa-research-note-nist-ir8547-pqc-transition-20261030-csa-st/ — (2026; fuente secundaria)
[27] Wikipedia — Harvest now, decrypt later — https://en.wikipedia.org/wiki/Harvest_now,_decrypt_later — (apoyo)
[28] Encryption Consulting — FN-DSA (FIPS 206) — https://www.encryptionconsulting.com/education-center/fn-dsa-fips-206/ — (2026; fuente secundaria)
[29] NIST — NIST Retires SHA-1 Cryptographic Algorithm — https://www.nist.gov/news-events/news/2022/12/nist-retires-sha-1-cryptographic-algorithm — (2022)
[30] NIST — IR 8547, Transition to Post-Quantum Cryptography Standards (final) — https://csrc.nist.gov/pubs/ir/8547/final — (2026)
[31] IETF — RFC 7905: ChaCha20-Poly1305 Cipher Suites for TLS — https://www.rfc-editor.org/rfc/rfc7905 — (2016)
