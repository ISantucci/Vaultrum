## Estante de Seguridad

**Cómo se rompieron los sistemas a lo largo de la historia, y qué los frenó.** Es el mecanismo del ataque y de la defensa, leído con una sola pregunta: qué tiene que traer de fábrica algo que navega, guarda llaves y actúa solo.

El enfoque es defensivo. Cada tomo explica por qué algo fue posible y qué lo habría frenado; ninguno enseña a repetirlo. Lo que no entra: recetas de ataque, código de explotación y pasos operativos.

No es un estante de diseño de juegos. Sostiene a quien construye el sistema y a quien lo opera.

---

## Quién lo consulta

**Cualquier agente, antes de diseñar o de operar algo que navega, guarda llaves o actúa sin una persona delante**, y solo el tomo de lo que está haciendo. La puerta es el tomo `09`: diez preguntas, y en cuál tomo está la historia de cada una.

```txt
diseñar una herramienta, un rol o un conector   → Las fallas que se repiten · Seguridad de agentes de IA
tocar llaves, cifrado o respaldos               → Criptografía moderna · Gusanos, ransomware y cadena de suministro
un pedido raro, urgente o por otro canal        → Ingeniería social
entender por qué las reglas son las que son     → los tres primeros tomos
```

**El freno va en la máquina.** Un tomo sirve para reconocer un ataque y avisar; no reemplaza a un permiso.

---

## Registro

### [[01_Del_secreto_antiguo_a_Kerckhoffs|Del secreto antiguo a Kerckhoffs]]

De la antigüedad a 1917: análisis de frecuencias, cifras rotas por repetición y el principio de que el método no puede ser el secreto · `EST-026` · En la Biblioteca

### [[02_Las_guerras_mundiales|Las guerras mundiales]]

De 1917 a la Guerra Fría: Zimmermann, Enigma, Lorenz y Venona; lo que cayó, cayó por procedimiento y reutilización, no por fuerza · `EST-026` · En la Biblioteca

### [[03_Telefonos_y_primeros_hackers|Teléfonos y primeros hackers]]

De 1955 a 1995: el canal de control mezclado con los datos, los principios de diseño de 1975 y los primeros incidentes en red · `EST-026` · En la Biblioteca

### [[04_Criptografia_moderna|Criptografía moderna]]

De 1973 a hoy: clave pública, la caída de los algoritmos viejos y lo poscuántico; no inventar cifrado propio y poder cambiarlo · `EST-026` · En la Biblioteca

### [[05_Gusanos_ransomware_y_cadena_de_suministro|Gusanos, ransomware y cadena de suministro]]

De 1988 a hoy: se entra por lo aburrido, la confianza se hereda por la cadena y el respaldo probado decide el final · `EST-026` · En la Biblioteca

### [[06_Las_fallas_que_se_repiten|Las fallas que se repiten]]

Las pocas clases de falla que más se repiten: confiar en una entrada y tener más permiso del necesario · `EST-026` · En la Biblioteca

### [[07_Ingenieria_social|Ingeniería social]]

El ataque que no necesita una falla técnica: convencer a quien tiene permiso, y cómo se verifica a quien pide · `EST-026` · En la Biblioteca

### [[08_Seguridad_de_agentes_de_IA|Seguridad de agentes de IA]]

De 2022 a 2026: instrucciones escondidas, fuga de datos, herramientas y memorias envenenadas, y los patrones de defensa publicados · `EST-026` · En la Biblioteca

### [[09_Lo_que_dicen_los_ocho_juntos|Lo que dicen los ocho juntos]]

La puerta del estante: las diez ideas que se repiten y las diez preguntas para revisar un diseño · `EST-026` · En la Biblioteca

---

## Regla

- Numeración correlativa (01, 02, ...). Estados: Reservado / En estudio / En destilación / En validación / En la Biblioteca / A actualizar.
- Cada tomo de casos (`01` a `08`) trae: para qué sirve, línea de tiempo, casos explicados por su mecanismo, principios que quedan, aplicación, límites y fuentes. El `09` es la síntesis: solo ideas, aplicación y límites.
- **Un hecho sin fuente no entra**, y lo que no se pudo confirmar se dice en la sección de límites del propio tomo.
- **Defensivo siempre.** Un caso se cuenta por qué fue posible y qué lo frenó. Un texto que sirva para repetir un ataque no entra, venga de donde venga.
- Los hechos recientes envejecen rápido: el tomo de agentes se revisa primero.
- Se actualizan, no se duplican.
- **Cada tomo lleva firma** en su ficha: qué agente lo hizo, quién lo leyó y quién lo aprobó. Quien lo actualiza agrega la suya.

---

## Territorio pendiente

Lo que esta primera tanda deja afuera a propósito: seguridad física y de hardware, privacidad y datos personales, seguridad específica de juegos en línea (trampas, economía, cuentas) y respuesta a incidentes paso a paso.
