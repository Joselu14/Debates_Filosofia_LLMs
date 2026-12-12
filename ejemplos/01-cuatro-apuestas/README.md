# Ejemplo 01: las cuatro elecciones de Rosa

¡Bienvenido! Es el ejemplo formal que mostramos en el taller, para que se vea el nivel de detalle que puede alcanzar un debate. Vamos despacio. No hace falta saber teoría de la decisión: basta con sumar y comparar.

## La pregunta de fondo

No podemos mirar dentro de la cabeza de nadie, pero sí podemos ver qué elige una persona. ¿Podemos saber qué **cree** mirando solamente sus elecciones?

Supongamos que te ofrezco un café y puedes elegir cómo ganarlo: «si mañana llueve» o «si no llueve». Si eliges lo primero, parece que la lluvia te resulta más probable.

Frank Ramsey y L. J. Savage convirtieron esa idea en una receta. Hay dos ingredientes: con cuánta confianza crees que pasará cada cosa (una **probabilidad**) y cuánto te importa cada premio (unos **puntos**). Una apuesta vale la suma de cada probabilidad multiplicada por los puntos de lo que ganas en ese caso. La teoría dice que una persona razonable elige como si hiciera ese cálculo. Si es así, se puede ir al revés: de lo que elige a lo que cree.

## El concurso

Rosa (nombre ficticio) participa en un concurso de televisión, de esos como «¿Quién quiere ser millonario?», donde cada nivel que se alcanza da un premio mejor. Llegó a la ronda final. Hay **cinco niveles de premio**, y para ella cada uno es mejor que el anterior:

```
   una beca      <- nivel más alto
   una laptop
   un libro
   un café
   nada          <- nivel más bajo
```

En la ronda final el conductor ya no hace preguntas. Le muestra a Rosa **dos tarjetas**, y ella se queda con una. Cada tarjeta es una apuesta sobre la lluvia: dice a qué nivel llega Rosa si mañana llueve en Cusco, y a cuál si no llueve. Mañana se sabrá qué pasó y ella se llevará ese premio.

Escribimos primero lo que gana **si llueve** y después lo que gana **si no llueve**. Estas son cuatro elecciones suyas:

| | Se queda con la tarjeta | y deja la tarjeta |
|---|---|---|
| 1 | (nada, libro) | (café, nada) |
| 2 | (café, libro) | (libro, nada) |
| 3 | (laptop, libro) | (libro, beca) |
| 4 | (beca, libro) | (laptop, beca) |

## Cada mitad es normal

Para hacer cálculos, demos puntos parejos a los niveles: nada 0, café 1, libro 2, laptop 3, beca 4. (Es solo un recurso para esta primera mirada. Más abajo veremos qué pasa sin suponerlo.)

Con niveles bajos, Rosa hace lo que haría alguien que cree que llueve con **60 %**:

| Elección | La que prefiere | La otra |
|---|---|---|
| 1 | 0.6 × 0 + 0.4 × 2 = **0.8** | 0.6 × 1 + 0.4 × 0 = 0.6 |
| 2 | 0.6 × 1 + 0.4 × 2 = **1.4** | 0.6 × 2 + 0.4 × 0 = 1.2 |

Con niveles altos, hace lo que haría alguien que cree que llueve con **75 %**:

| Elección | La que prefiere | La otra |
|---|---|---|
| 3 | 0.75 × 3 + 0.25 × 2 = **2.75** | 0.75 × 2 + 0.25 × 4 = 2.5 |
| 4 | 0.75 × 4 + 0.25 × 2 = **3.5** | 0.75 × 3 + 0.25 × 4 = 3.25 |

Pero es la misma lluvia, la de mañana. ¿Con cuánta confianza cree Rosa que lloverá: 60 % o 75 %?

## Ninguna probabilidad sirve para las cuatro

Quizá otros puntos permitan usar una sola probabilidad. Veamos qué pasa **sin suponer cuántos puntos vale cada nivel**. Para eso solo necesitamos dos palabras:

- Un **salto** es el paso de un nivel al siguiente.
- Un **tramo** es una serie de saltos seguidos.

No decimos cuánto vale cada salto. Solo que subir un nivel es mejor que quedarse donde se estaba.

**Elecciones 1 y 2.** El tramo va de «nada» a «libro» y tiene dos saltos: de nada a café, y de café a libro. Elegir A en lugar de B es aceptar este riesgo (A frente a B):

| | si no llueve, sube | si llueve, baja |
|---|---|---|
| Elección 1 | todo el tramo | el primer salto |
| Elección 2 | todo el tramo | el segundo salto |
| **Juntas** | **dos tramos** | **un tramo** |

Rosa acepta arriesgar un tramo para ganar dos. Eso solo conviene si la lluvia es **menos del doble** de probable que la no lluvia. Es decir, la probabilidad de lluvia es **menor que 2/3**.

**Elecciones 3 y 4.** Ahora el tramo va de «libro» a «beca», otra vez con dos saltos.

| | si llueve, sube | si no llueve, baja |
|---|---|---|
| Elección 3 | el primer salto | todo el tramo |
| Elección 4 | el segundo salto | todo el tramo |
| **Juntas** | **un tramo** | **dos tramos** |

Rosa acepta arriesgar dos tramos para ganar uno. Eso solo conviene si la lluvia es **más del doble** de probable que la no lluvia: la probabilidad es **mayor que 2/3**.

Ninguna probabilidad está a los dos lados a la vez. Por lo tanto, ninguna probabilidad explica las cuatro elecciones, sin importar los puntos que demos a los niveles.

<details>
<summary>La misma prueba con letras</summary>

Sea *p* la probabilidad de lluvia, *q* = 1 − *p*, y u1, ..., u5 los puntos de los cinco niveles.

- De la elección 1: *q*(u3 − u1) > *p*(u2 − u1). De la 2: *q*(u3 − u1) > *p*(u3 − u2). Sumando, 2*q*(u3 − u1) > *p*(u3 − u1), así que 2*q* > *p*, es decir, *p* < 2/3.
- De la elección 3: *p*(u4 − u3) > *q*(u5 − u3). De la 4: *p*(u5 − u4) > *q*(u5 − u3). Sumando, *p*(u5 − u3) > 2*q*(u5 − u3), así que *p* > 2*q*, es decir, *p* > 2/3.

Contradicción. ∎

</details>

## ¿No será que Rosa es irracional?

Rosa ordena las 25 tarjetas posibles (cinco niveles si llueve, por cinco si no) sumando dos puntajes:

| Premio | nada | café | libro | laptop | beca |
|---|---|---|---|---|---|
| Si llueve | 0 | 9 | 18 | 198 | 378 |
| Si no llueve | 0 | 6 | 12 | 72 | 132 |

Por ejemplo, (nada, libro) vale 0 + 12 = 12 y (café, nada) vale 9 + 0 = 9. Con esto, Rosa:

- tiene un orden completo, sin círculos y sin empates,
- nunca prefiere una tarjeta que le da menos, pase lo que pase (dominancia),
- ignora lo que dos tarjetas tienen en común (el principio de la cosa segura),
- con cualquier par de premios, siempre prefiere que el mejor le toque si llueve (el postulado P4 de Savage).

De hecho cumple los postulados P1 a P5 de Savage.

## Tres salidas, y ninguna es gratis

1. **«Rosa es irracional».** Entonces hay que decir qué regla rompe. No es ninguna de las anteriores, así que hay que proponer otra y mostrar que la racionalidad la exige.
2. **«Es racional, pero ninguna probabilidad la representa».** Rosa ve más probable que llueva, pero no hay una probabilidad que diga cuánto más. Entonces la elección racional no garantiza tener grados de creencia medibles.
3. **«Sí tiene una probabilidad, pero con lluvia los premios le importan distinto».** Entonces sirve cualquier cifra, 10 % o 90 %, si ajustamos los puntos. Sus elecciones ya no dicen cuál es la suya.

Hay más salidas. ¿Con cuál te quedas?

## La moraleja

Para leer lo que alguien cree a partir de sus decisiones no basta con que elija de manera coherente. Quien interpreta tiene que añadir supuestos que la conducta no le entrega.

Savage sí obtiene una sola probabilidad, porque supone además que siempre se pueden ofrecer apuestas más finas (por ejemplo, agregando tantos lanzamientos de moneda como haga falta). Ese es su postulado P6. No es tanto una regla de racionalidad como una exigencia de que haya muchísimas apuestas disponibles. El ejemplo deja ver cuánto trabajo hacen esos supuestos «estructurales».

## Qué muestra y qué no

- **No** refuta el teorema de Savage: aquí solo hay dos estados, y P6 no se cumple.
- **No** muestra que Rosa sea irracional. Tampoco que sea racional. Esa es la pregunta filosófica.
- El fenómeno es conocido. Un mecanismo muy parecido está en Fitelson, [*Savage's Dream Come True?*](https://fitelson.substack.com/p/episode-4-savages-dream-come-true) (2026), y en la sección 3 de su [suplemento](https://fitelson.org/substack/episode-4/Supplement.pdf): cinco premios y dos grupos de elecciones que piden probabilidades distintas.
- Nuestro debate llegó a este agente concreto, sin empates, al poner a prueba si una condición adicional inspirada en Ramsey bastaba para recuperar la probabilidad. La respuesta fue que no: Rosa también la cumple, junto con una condición de cancelación para actos enteros. Esas partes más técnicas no se reconstruyen aquí.
- No ha pasado por revisión de pares.

## ¿Hacen falta cinco premios?

No, si solo se exigen P1 a P5. Fitelson (2026, apéndice B) da un ejemplo del mismo tipo con cuatro premios, también con lluvia, y muestra además que con tres premios esos postulados sí alcanzan. El agente de cinco premios interesa porque cumple, además, las condiciones extra que se estaban probando.

## Compruébalo

```bash
python3 verificar.py
```

## Inténtalo tú

Pon [`pregunta.txt`](pregunta.txt) a debate y compara. Es una versión simplificada para el taller, no la pregunta original. Allí los premios van del 1 (nada) al 5 (la beca).

## Para seguir leyendo

¿Qué nos dicen estos teoremas sobre lo que alguien cree? Ver L. Zynda, *Philosophy of Science* 67 (2000), y C. Meacham y J. Weisberg, *Australasian Journal of Philosophy* 89 (2011).
