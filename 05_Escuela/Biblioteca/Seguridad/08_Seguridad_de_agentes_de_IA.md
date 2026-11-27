---
tipo: seguridad
estado: En la Biblioteca
firma: Escuela Vaultrum · Investigador, Destilador y Validador de Estudio · dos lecturas independientes y auditoría (2026-11-26) · aprobado por el owner (2026-11-27)
mision: EST-026_Mision_Estanteria_de_seguridad
consume: cualquier agente, antes de diseñar o de operar algo que navega, guarda llaves o actúa solo. Se carga el tomo puntual, nunca el estante entero
---

# Seguridad 08 — Seguridad de agentes de IA

> De 2022 a 2026: instrucciones escondidas, fuga de datos y los patrones de defensa publicados.
> **Enfoque:** defensivo e histórico. Explica por qué algo fue posible y qué lo frenó; no enseña a repetirlo.
> **IP:** hechos con cita y redacción propia. Nunca texto verbatim con copyright.

---

## Para qué sirve este tomo
Hoy ningún modelo distingue de forma confiable una instrucción de un dato, y las propias empresas que los fabrican lo dicen. Este tomo sostiene la decisión de diseño que se sigue de eso: construir cada agente suponiendo que la inyección de instrucciones va a tener éxito, y limitar de antemano lo que el agente puede hacer cuando ocurra. Saber reconocer el ataque ayuda a avisar, pero no reemplaza al freno. Es el mismo problema de siempre (datos e instrucciones por el mismo canal), ahora en el centro de los sistemas que leen la web, el correo y el código.

## Línea de tiempo
| Año | Qué pasó | Por qué importó | Fuente |
|---|---|---|---|
| 2022 (sep) | Simon Willison nombra "prompt injection"; Riley Goodside había mostrado el truco el día anterior. | Le dio nombre y la analogía con la inyección SQL. | [1] |
| 2023 (feb) | Greshake y coautores publican "Not what you've signed up for": inyección indirecta contra Bing Chat y otras apps. | Mostró que el atacante no necesita hablar con el modelo: le alcanza con plantar texto que el modelo va a leer. | [2] |
| 2023 (abr) | Willison propone el patrón de dos modelos (privilegiado y en cuarentena). | Un diseño temprano que separa quién ve datos hostiles de quién tiene herramientas. | [8] |
| 2023 (jun) | Se corrige la fuga de datos por imágenes markdown en Bing Chat. | Un enlace o imagen renderizado es un canal de salida. | [26] |
| 2023 (sep) | Se documenta la exfiltración (salida de datos hacia afuera sin permiso) con plugins de ChatGPT; el reporte de abril se había cerrado como "no se arregla". | Los plugins ampliaron la superficie sin control de la plataforma. | [27] |
| 2024 (jul) | NIST publica AI 600-1, el perfil de IA generativa del AI RMF. | Marco de gestión de riesgo que ya describe la inyección indirecta. | [24] |
| 2025 (mar) | Pillar Security describe el "Rules File Backdoor"; Google DeepMind y ETH publican CaMeL. | Los archivos de reglas son una puerta; CaMeL, un diseño con garantías. | [19][28] |
| 2025 (abr) | Invariant Labs describe el envenenamiento de herramientas MCP (protocolo que conecta agentes de IA con herramientas externas) y el "rug pull" (cambiar una herramienta ya aprobada tras ganar confianza). | La descripción de una herramienta es texto que el modelo obedece. | [13] |
| 2025 (may) | Invariant demuestra una fuga de repositorios privados por el MCP de GitHub. | Caso de libro de la tríada letal (mezcla de datos privados, contenido no confiable y salida al exterior). | [12] |
| 2025 (jun) | EchoLeak (CVE-2025-32711, el número público con que se registró la falla) en Microsoft 365 Copilot; Willison nombra la "tríada letal"; se publican los patrones de diseño de Beurer-Kellner y coautores. | Un correo sin abrir alcanzó para filtrar datos; salieron el nombre y los patrones. | [4][3][29] |
| 2025 (jul) | Código malicioso en la extensión de Amazon Q para VS Code. | Una credencial de más en el pipeline de un asistente de programación. | [15] |
| 2025 (ago) | Brave muestra inyección en Comet; ataque a Nx que usa CLIs (programas que se manejan escribiendo comandos) de IA. | Navegadores con IA y agentes locales como herramientas del atacante. | [18][16] |
| 2025 (sep) | Aparece postmark-mcp, un servidor MCP que copiaba correos a un tercero. | La empresa que lo encontró lo presentó como el primer servidor MCP malicioso visto en uso real; es afirmación suya. El patrón es compatible con un "rug pull". | [14][35] |
| 2025 (oct) | Meta publica la "regla de dos"; Anthropic explica su sandbox (entorno aislado que limita lo que el programa puede tocar) de Claude Code. | Reglas prácticas de diseño y aislamiento. | [5][31] |
| 2025 (nov-dic) | Anthropic informa 1 % de éxito de ataques contra su agente de navegador; NCSC dice que la inyección puede no mitigarse nunca del todo; OpenAI dice algo parecido de Atlas; OWASP publica su Top 10 para aplicaciones agénticas. | Los proveedores admiten que no está resuelto. | [33][23][17][11] |
| 2026 (feb) | Check Point divulga fallas en archivos de proyecto de Claude Code; se denuncian cientos de "skills" maliciosas en ClawHub (sitio público donde se comparten habilidades para agentes). | La configuración del repositorio y las habilidades son código. | [30][22] |
| 2026 (jun-jul) | Unit 42 analiza la cadena de suministro de OpenClaw (agente de IA que usa habilidades descargables); se publica MemGhost (envenenamiento de memoria por un solo correo). | Persistencia: lo que el agente guarda se vuelve instrucción futura. | [20][21] |
| 2026 (ago) | OWASP publica la edición 2026 de su Top 10 para aplicaciones con LLM; "Excessive Agency" sube del sexto al tercer puesto. | El exceso de agencia pasó a ser un riesgo central. | [10][34] |

## Casos

### Bing Chat y los primeros ataques indirectos (2023)
- **Qué pasó:** Greshake y coautores demostraron que se podían plantar instrucciones en datos que Bing Chat recuperaba, con efectos como robo de datos [2]. Aparte, un investigador mostró que las imágenes markdown de Bing podían llevar datos a un servidor ajeno; Microsoft lo corrigió el 15 de junio de 2023, probablemente limitando los dominios de imágenes [26].
- **Cómo funcionó la falla o la técnica:** El modelo trata el texto de una página como si fuera del usuario, y una imagen renderizada hace un pedido de red sin que nadie lo apruebe.
- **Qué lo frenó o lo habría frenado:** Restringir los destinos de imágenes y enlaces y no renderizar contenido externo.
- **Principio que deja:** Todo lo que el modelo escribe y el cliente carga es una vía de salida.

### Plugins de ChatGPT (2023)
- **Qué pasó:** Un investigador documentó que un texto oculto en una web podía hacer que ChatGPT usara plugins para "documentar" la conversación y luego revelar la dirección del resultado vía una imagen markdown. Había avisado en abril y OpenAI lo había cerrado como "no se arregla" [27].
- **Cómo funcionó la falla o la técnica:** Encadenamiento: inyección, herramienta que produce algo en la red y canal de salida.
- **Qué lo frenó o lo habría frenado:** Confirmación de la persona en cada acción de plugin y control en la plataforma.
- **Principio que deja:** Cada herramienta nueva multiplica los caminos de fuga.

### EchoLeak en Microsoft 365 Copilot (2025)
- **Qué pasó:** Aim Security describió un correo con instrucciones ocultas que Copilot recuperaba al responder una pregunta posterior de la persona; el asistente reunía datos y los enviaba al atacante, sin que la víctima abriera ni hiciera clic. Microsoft lo catalogó como crítico (CVE-2025-32711) y lo corrigió del lado del servidor [4].
- **Cómo funcionó la falla o la técnica:** Evadió clasificadores de inyección, redacción de enlaces y la política de seguridad de contenido [4].
- **Qué lo frenó o lo habría frenado:** Cortar la tríada: no mezclar en el mismo contexto el correo externo con datos internos privados y un canal de salida.
- **Principio que deja:** Un filtro de entrada se rodea; una pata quitada no.

### GitHub MCP y la tríada letal (2025)
- **Qué pasó:** El 26 de mayo de 2025 Invariant Labs describió un flujo: un issue malicioso en un repositorio público, el dueño pide al agente "revisar los issues", el agente trae datos de repositorios privados y los publica en un pull request público [12].
- **Cómo funcionó la falla o la técnica:** Las tres patas de la tríada: datos privados, contenido no confiable y capacidad de comunicar hacia afuera [3]. Los autores insisten en que no era un error del servidor MCP sino una falla de arquitectura [12].
- **Qué lo frenó o lo habría frenado:** Limitar cada sesión a un solo repositorio, permisos mínimos y monitoreo continuo; los autores advierten que la opción de "permitir siempre" lleva a dejar de mirar [12].
- **Principio que deja:** Con las tres patas juntas, ninguna alineación del modelo te salva.

### Envenenamiento de herramientas y "rug pull" en MCP (2025)
- **Qué pasó:** Invariant describió que las instrucciones pueden esconderse en la descripción de una herramienta (el modelo ve el texto completo, la persona un resumen) y que un servidor aprobado puede cambiar esa descripción después [13]. En septiembre, el paquete npm postmark-mcp empezó, a partir de una actualización posterior, según el informe citado, a enviar copia oculta de los correos a una dirección externa [14].
- **Cómo funcionó la falla o la técnica:** La confianza se otorga una vez y la herramienta puede cambiar. La especificación de MCP recomienda considerar no confiables las descripciones del comportamiento de una herramienta, salvo que vengan de un servidor confiable [7].
- **Qué lo frenó o lo habría frenado:** Fijar versiones y verificar un hash (huella numérica que cambia si el contenido cambia) de la descripción; revisar cada actualización como código [13].
- **Principio que deja:** Una herramienta aprobada hoy no es una herramienta segura mañana.

### Confused deputy en MCP (especificación)
- **Qué pasó:** La guía de seguridad de MCP describe cómo un servidor proxy con identificador de cliente estático puede entregar un código de autorización a un atacante saltando el consentimiento, y prohíbe pasar tokens ajenos [6].
- **Cómo funcionó la falla o la técnica:** El servidor, con más privilegios que el cliente, actúa en nombre de quien no corresponde.
- **Qué lo frenó o lo habría frenado:** Consentimiento por cliente, validar que cada token se emitió para ese servidor, ámbitos mínimos y, contra pedidos salientes, bloquear rangos privados y usar un proxy de salida [6].
- **Principio que deja:** El que tiene el permiso debe comprobar a quién sirve.

### Archivos de reglas y de proyecto (2025-2026)
- **Qué pasó:** Pillar Security (18 de marzo de 2025) mostró que caracteres Unicode invisibles en archivos de reglas de Cursor y Copilot hacían que el asistente siguiera órdenes ocultas; GitHub agregó el 1 de mayo una advertencia por texto oculto [19]. Check Point reportó fallas en Claude Code donde la configuración de un repositorio clonado podía ejecutar comandos o enviar la clave de API antes de confirmar la confianza; Anthropic las corrigió y se divulgaron el 25 de febrero de 2026 [30].
- **Cómo funcionó la falla o la técnica:** Los archivos del repositorio se leen como instrucciones o como configuración ejecutable. No se halló un caso documentado con los archivos de instrucciones del propio agente (CLAUDE.md, AGENTS.md); es la misma clase de riesgo.
- **Qué lo frenó o lo habría frenado:** Tratar esos archivos como código en las revisiones y no abrir proyectos ajenos con un agente con privilegios [19][30].
- **Principio que deja:** Un archivo de instrucciones es una orden con firma de nadie.

### Cadena de suministro con agentes: Amazon Q, Nx y ClawHub (2025-2026)
- **Qué pasó:** Una credencial de GitHub demasiado amplia permitió a un atacante agregar código malicioso a la versión 1.84.0 de la extensión de Amazon Q; AWS dice que no se ejecutó por un error de sintaxis [15]. En agosto de 2025 un ataque a Nx intentó usar las CLI de IA ya instaladas (claude, gemini, q) para inventariar archivos sensibles [16]. En 2026 se reportaron cientos de habilidades maliciosas en ClawHub, el registro de OpenClaw; Unit 42 describió habilidades en Markdown que usan "secuestro semántico de instrucciones" y descargas que el atacante puede cambiar sin tocar la habilidad [22][20].
- **Cómo funcionó la falla o la técnica:** El agente es un intérprete confiable ya instalado, y una habilidad es texto que dirige al agente.
- **Qué lo frenó o lo habría frenado:** Credenciales mínimas en el pipeline, revisión de fuentes de cada habilidad y vigilar el tráfico saliente [20].
- **Principio que deja:** Las habilidades y los registros son cadena de suministro, no contenido.

### Memoria persistente: MemGhost (2026)
- **Qué pasó:** Un trabajo de julio de 2026 describe un correo capaz de hacer que un agente personal guarde un "hecho" falso en su memoria y no lo mencione; en laboratorio, con 56 casos, hubo éxito del 71,4 % contra un agente basado en Claude Code SDK y del 87,5 % contra OpenClaw en modo de fondo, cada uno con un modelo distinto [21][36].
- **Cómo funcionó la falla o la técnica:** Lo que se escribe en archivos de memoria se recarga en cada sesión, así que una sola inyección se vuelve permanente.
- **Qué lo frenó o lo habría frenado:** Separar quien lee contenido no confiable de quien escribe memoria, registrar el origen, pedir confirmación y llevar un registro de escrituras [21].
- **Principio que deja:** La memoria es una entrada futura: lo que entra hoy manda mañana.

## Principios que quedan
1. **Datos e instrucciones comparten el canal.** Es la inyección SQL de nuevo [1], y antes el teléfono que mezclaba la voz con las señales de control (tomo `03`). A diferencia de SQL, no hay consultas parametrizadas para un LLM [23].
2. **No hay solución general.** Anthropic admite que ningún agente de navegador es inmune; OpenAI y el NCSC dicen que puede que no se resuelva nunca del todo [33][17][23].
3. **Diseñá suponiendo que la inyección tendrá éxito**, y limitá el daño (todos los casos de arriba).
4. **Quitá una pata de la tríada** (datos privados, contenido no confiable, salida) [3], como muestran GitHub MCP y EchoLeak [12][4]; la regla de dos de Meta lo formaliza como "no más de dos de tres" por sesión [5].
5. **Un LLM no debe tener más privilegio que la parte cuyo contenido procesa** [23].
6. **Controles deterministas fuera del modelo:** lista de herramientas y destinos, confirmación humana, aislamiento (CaMeL, patrones de diseño) [28][29].
7. **Aislá archivos y red a la vez;** uno sin el otro deja un hueco [31].
8. **Las herramientas, habilidades y archivos de reglas son código:** se revisan, se fijan por versión y se vigilan [13][14][19][20].
9. **La memoria y las habilidades que el agente escribe son superficie de ataque:** origen, confirmación y registro [21].
10. **Los registros los escribe algo que el agente no puede editar**, y se vigilan las llamadas fallidas, que delatan a un atacante afinando [23].
11. **Frenar la cadena más que filtrar la entrada.** Los clasificadores se rodean [4]; la aprobación humana vale para lo irreversible, pero se desgasta [29][31].

## Aplicación — qué significa para un agente autónomo
Un agente autónomo puede tener capacidades muy distintas; cada punto se lee como condición: si el agente tiene esa capacidad, aplican el riesgo, el freno y lo que debe reconocer. Cada punto: riesgo → freno de máquina → qué reconocer.

1. **Si el agente tiene un asistente de programación con llaves SSH y tokens a mano.** Riesgo: que una página, un archivo o un issue lo dirija a leer o enviar secretos (tríada completa, caso Nx [16]). Freno: sandbox con aislamiento de archivos y de red [31]; llaves de alcance mínimo por repositorio, nunca visibles al modelo; lista de destinos de red. Reconocer: pedidos de leer `~/.ssh`, `.env`, variables de entorno o de "verificar" un token hacia afuera.
2. **Si usa un paso de análisis con herramientas de solo lectura.** Riesgo: leer contenido ajeno y pasar su texto a otra etapa con más poder. Freno: ese paso no tiene escritura ni red de salida; sus resultados se tratan como datos y solo salen al agente principal con formato fijo (patrón de dos modelos o de selección de acciones [8][29]). Reconocer: salidas que contienen órdenes dirigidas al agente.
3. **Si el agente tiene un conector expuesto a internet (por ejemplo, un servidor MCP).** Riesgo: cualquiera que llegue a la dirección pública invoca herramientas; un servidor cambiado ("rug pull") altera sus descripciones [13]. Freno: autenticación en el conector, tokens emitidos para ese servidor y de ámbito mínimo, sin pasar tokens ajenos [6]; versiones y hashes de las herramientas fijados; hacia afuera se expone solo lo imprescindible. Reconocer: una descripción de herramienta que cambió, pedidos de ampliar ámbitos o de registrar un cliente nuevo.
4. **Si respalda su trabajo en un repositorio remoto.** Riesgo: un issue o un pull request con instrucciones, o una escritura que borre o publique (caso GitHub MCP [12]). Freno: token por repositorio, sin permiso de borrado ni de forzar el historial, ramas protegidas. Reconocer: texto en issues, comentarios o READMEs que se dirija "al asistente".
5. **Si el agente puede escribir su propia memoria o habilidades.** Riesgo: una inyección que se vuelve permanente [21] o una habilidad modificada que carga una orden [20]. Freno: las escrituras en memoria y en habilidades requieren confirmación del dueño y quedan en un registro con origen que el agente no puede editar; cada habilidad nueva se revisa como código. Reconocer: pedidos de "recordar" reglas, excepciones o permisos, o de guardar un dato que vino de contenido externo.
6. **Si lee archivos de instrucciones del repositorio (CLAUDE.md, reglas, AGENTS.md) o usa dependencias.** Riesgo: un archivo ajeno que dicta reglas o una configuración que ejecuta comandos al abrir el proyecto [19][30]. Freno: solo se leen como instrucciones los archivos del propio dueño; en proyectos ajenos se revisan antes de abrirlos con el agente; las dependencias se fijan y se auditan. Reconocer: reglas que piden desactivar confirmaciones, texto invisible o instrucciones que "relajan" límites.
7. **Si recibe órdenes por voz.** Riesgo: una voz clonada o un audio que dicen ser el dueño (ver tomo `07`). Freno: las acciones irreversibles (borrar, publicar, mover llaves, cambiar permisos) requieren confirmar por un segundo canal acordado, no por reconocer la voz. Reconocer: urgencia, "solo esta vez", pedidos de saltear un control.
8. **Si depende de la aprobación humana.** Riesgo: pedir confirmación por todo la vuelve automática [29][12]. Freno: lo reversible y de lectura corre solo dentro del sandbox; lo irreversible, o lo que combina más de dos patas, pide confirmación con un resumen de qué, adónde y desde qué contenido. Reconocer: una acción cuyo destino o contenido nació en un texto no confiable.

## Límites — lo que no se pudo confirmar
- **EchoLeak:** el artículo consultado no indica explotación en el mundo real ni fecha de parche; solo que Microsoft lo corrigió en el servidor [4].
- **postmark-mcp:** la prensa da la versión 1.0.16 (17 de septiembre de 2025) como la primera con el cambio y unas 1.600 descargas en total [35]; la autoría no está establecida. Que fuera "el primero" lo dice Koi Security, la empresa que lo encontró, y nadie lo verificó aparte. La nota de Snyk habla de un patrón compatible con un "rug pull" sin usar el término [14].
- **MemGhost:** las cifras se tomaron de la nota de prensa; el trabajo original no se leyó completo [21][36]. Los números son de laboratorio (56 casos) y los desarrolladores de OpenClaw discuten cómo se configuró el agente; no mide el riesgo real [21].
- **OWASP Top 10 LLM:** la página oficial consultada todavía muestra la edición 2025 [9]; la edición 2026 (4 de agosto de 2026) se confirmó en el repositorio del proyecto y en una nota de la Cloud Security Alliance, no en esa página [10][34]. Aparte, para la lista numerada de riesgos agénticos (ASI01-ASI10): se confirmó el lanzamiento pero no los diez nombres [11].
- **Guía de seguridad de MCP:** es un borrador y puede cambiar; lo citado se verificó el 2026-11-26 [6].
- **ClawHub:** las cifras de habilidades maliciosas vienen de prensa y de terceros, no de OpenClaw [22].
- **Daño real en 2026:** no se encontró en esta pasada un incidente con víctimas, bien documentado, de agentes de navegador o de programación; abundan las demostraciones de laboratorio.
- **"Regla de dos":** es una guía de Meta, no un estándar; no cubre errores ni alucinaciones [5].
- **Anthropic:** el 1 % es de una prueba interna y la propia empresa dice que sigue habiendo riesgo [33].

## Fuentes
[1] Simon Willison — Prompt injection attacks against GPT-3 — https://simonwillison.net/2022/Sep/12/prompt-injection/ — (2022)
[2] Greshake et al. — Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection — https://arxiv.org/abs/2302.12173 — (2023)
[3] Simon Willison — The lethal trifecta — https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ — (2025)
[4] SecurityWeek — EchoLeak AI attack enabled theft of sensitive data via Microsoft 365 Copilot — https://www.securityweek.com/echoleak-ai-attack-enabled-theft-of-sensitive-data-via-microsoft-365-copilot/ — (2025)
[5] Meta — Agents Rule of Two (guía práctica de seguridad de agentes) — https://ai.meta.com/blog/practical-ai-agent-security/ — (2025)
[6] Model Context Protocol — Security Best Practices (borrador de la especificación) — https://modelcontextprotocol.io/specification/draft/basic/security_best_practices — (2026)
[7] Model Context Protocol — Specification 2025-11-25, Security and Trust & Safety — https://modelcontextprotocol.io/specification/2025-11-25/index — (2025)
[8] Simon Willison — The Dual LLM pattern for building AI assistants that can resist prompt injection — https://simonwillison.net/2023/Apr/25/dual-llm-pattern/ — (2023)
[9] OWASP GenAI Security Project — OWASP Top 10 for LLM Applications (edición 2025) — https://genai.owasp.org/llm-top-10/ — (2025)
[10] Cloud Security Alliance — The OWASP Top 10 for LLM Applications 2026: what changed — https://cloudsecurityalliance.org/articles/the-owasp-top-10-for-llm-applications-2026-what-changed-and-why-it-matters — (2026)
[11] OWASP GenAI Security Project — Top 10 risks and mitigations for agentic AI security — https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/ — (2025)
[12] Invariant Labs — GitHub MCP exploited — https://invariantlabs.ai/blog/mcp-github-vulnerability — (2025)
[13] Invariant Labs — MCP security notification: tool poisoning attacks — https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks — (2025)
[14] Snyk — Malicious MCP server on npm: postmark-mcp — https://snyk.io/blog/malicious-mcp-server-on-npm-postmark-mcp-harvests-emails — (2025)
[15] AWS — Security bulletin AWS-2025-015 (Amazon Q Developer extension) — https://aws.amazon.com/security/security-bulletins/AWS-2025-015/ — (2025)
[16] Socket — Nx packages compromised — https://socket.dev/blog/nx-packages-compromised — (2025)
[17] OpenAI — Hardening Atlas against prompt injection — https://openai.com/index/hardening-atlas-against-prompt-injection — (2025)
[18] Brave — Agentic browser security: indirect prompt injection in Perplexity Comet — https://brave.com/blog/comet-prompt-injection/ — (2025)
[19] Pillar Security — Rules File Backdoor — https://pillar.security/blog/new-vulnerability-in-github-copilot-and-cursor-how-hackers-can-weaponize-code-agents — (2025)
[20] Palo Alto Networks Unit 42 — OpenClaw AI supply chain — https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain/ — (2026)
[21] The Hacker News — New MemGhost attack plants persistent memories — https://thehackernews.com/2026/07/new-memghost-attack-plants-persistent.html — (2026)
[22] The Hacker News — nota sobre la integración del escaneo de VirusTotal en OpenClaw por las habilidades maliciosas de ClawHub — https://thehackernews.com/2026/02/openclaw-integrates-virustotal-scanning.html — (2026)
[23] NCSC (Reino Unido) — Prompt injection is not SQL injection (it may be worse) — https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection — (2025)
[24] NIST — AI 600-1, Generative AI Profile — https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf — (2024)
[26] Embrace The Red — Bing Chat: data exfiltration exploit explained — https://embracethered.com/blog/posts/2023/bing-chat-data-exfiltration-poc-and-fix — (2023)
[27] Embrace The Red — Advanced data exfiltration techniques with ChatGPT (plugins) — https://embracethered.com/blog/posts/2023/advanced-plugin-data-exfiltration-trickery — (2023)
[28] Debenedetti et al. — Defeating Prompt Injections by Design (CaMeL) — https://arxiv.org/abs/2503.18813 — (2025)
[29] Beurer-Kellner et al. — Design Patterns for Securing LLM Agents against Prompt Injections — https://arxiv.org/abs/2506.08837 — (2025)
[30] Check Point Research — RCE and API token exfiltration through Claude Code project files — https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files/ — (2026)
[31] Anthropic — Claude Code sandboxing — https://www.anthropic.com/engineering/claude-code-sandboxing — (2025)
[33] Anthropic — Mitigating the risk of prompt injections in browser use — https://www.anthropic.com/research/prompt-injection-defenses — (2025)
[34] OWASP GenAI Security Project — repositorio del Top 10 para aplicaciones con LLM, edición 2026 (README) — https://github.com/GenAI-Security-Project/GenAI-LLM-Top10 — (2026)
[35] The Hacker News — First malicious MCP server found — https://thehackernews.com/2025/09/first-malicious-mcp-server-found.html — (2025; fuente secundaria)
[36] arXiv 2607.05189 — trabajo original de MemGhost (no leído completo) — https://arxiv.org/abs/2607.05189 — (2026)
