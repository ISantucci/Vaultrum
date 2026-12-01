# Rigging y skinning

## Qué hace Vaultrum acá

Arma el esqueleto de un personaje (rigging), asigna cuánto sigue cada vértice a cada hueso (skinning, pesos) y lo **verifica con poses antes de que exista un solo clip**. Es la frase de `RA-012` —*el rig se valida con poses antes de producir los clips*— convertida en procedimiento.

## Con qué opera la IA

En Blender, por MCP (`Blender por MCP`), con Python:

```txt
esqueleto     una armadura con nombres que espejan (.L / .R) para poder simetrizar
pesos         asignacion automatica como punto de partida, despues normalizar y
              limitar las influencias por vertice al tope de la plataforma
exportacion   solo los huesos que deforman; sin huesos "hoja" extra que agregan
              algunos exportadores; ejes y escala verificados en el archivo entregado
```

## Lo que se verifica por script, sin mirar

```txt
huesos                cuantos, contra el presupuesto de la familia (Huesos e influencias)
influencias           maximo por vertice, contra el tope
vertices sin peso     ninguno: un vertice sin peso se queda atras al moverse
suma de pesos         1 en cada vertice
simetria              los pesos de I y D se espejan
```

## La prueba de poses

Antes de animar, el personaje se lleva a las poses extremas que la animación va a pedir, y en cada una se corre `arte.malla()` sobre la malla **deformada**:

```txt
poses      brazo arriba, rodilla al maximo, torso girado, las del encargo (el saludo
           con una mano, el agachado)
se mide    solapes (un accesorio que atraviesa es un solape real, RA-009), espesor
se juzga   si el volumen se sostiene, sobre los renders de las poses
```

Si falla, se corrige **antes** de animar. Si la causa es topología, no se tapa con pesos (`Topologia para deformar`).

## Para animar por claves: pies, topes y restricciones

**Caso:** un personaje que se va a animar por claves en Blender, con locomoción y contactos, y efectos o cámaras que lo siguen. Salió de un corto y su video de gameplay operados por agentes (2026-11). La prueba de poses de arriba sigue igual; esto es lo que agrega cuando el personaje camina, corre y toca cosas.

1. **El rig trae talón y punta, e IK con influencia animada.** Piezas rígidas, una influencia cada una. Piernas IK con huesos de talón y punta que pivotan en la suela. IK de mano con influencia animada de 0 a 1 en el contacto. Objetivo al 93-96 % del alcance.
   Por qué: sin talón y punta no hay rodadura del pie; con la IK animada, el contacto con una llave quedó a 0,05 mm.
2. **Los topes de extensión son restricciones, no claves.** `Limit Distance` (limita la distancia a un punto) en el objetivo IK, anclada a un hueso auxiliar de la cadera: tope 0,994 de extensión, ≈12,6° de rodilla, animable.
   Por qué: mover claves de cadera y pie para no estirar la pierna dobló piernas en otras tomas (una clave cubre muchos cuadros); con la restricción, el patinaje nuevo fue 0.
3. **Lo que sigue a otra cosa va con restricción.** `Copy Location`, `Damped Track` (apunta siempre a un objetivo), `Stretch To` (estira hasta otro objeto) o hijo del hueso: un efecto que va de la mano al blanco, y también la cámara de juego, un vacío que copia X e Y del `root` con cámara y mira como hijas. Se audita moviendo la causa y midiendo el extremo (0,0 mm). `Copy Rotation` pisa la clave: se mide la rotación en el mundo.
   Por qué: 18 objetos tenían la posición clavada a la mano a fuerza de claves (0,0 mm, pero frágil); con la cámara como pivote, los cuadros con tirón de la mira bajaron de 17 a 3.

Fuente: trabajo de un corto y su video de gameplay, animados por claves en Blender (2026-11): un robot y seis personajes secundarios con el mismo esqueleto.

## Cómo pedírselo

```txt
"Rigueá <personaje> para <motor>: presupuesto <N> huesos, <K> influencias por vertice.
 Poses de prueba: <lista>. Entregame los numeros del rig y los renders de las poses."
```

## Lo que no hace

No fija el presupuesto de huesos: sale del costo en pantalla y lo decide el Optimizador del área. No anima: produce el rig que se va a animar.
