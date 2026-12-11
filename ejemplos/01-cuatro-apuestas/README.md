# Ejemplo 01: cuatro apuestas que ninguna probabilidad explica

¡Bienvenido! Es el ejemplo formal que mostramos en el taller, para que se vea el nivel de detalle que puede alcanzar un debate. Vamos despacio. No hace falta saber teoría de la decisión: basta con sumar y comparar.

## La pregunta de fondo

No podemos mirar dentro de la cabeza de nadie, pero sí podemos ver qué elige. ¿Podemos saber qué **cree** una persona mirando sus elecciones?

Supongamos que te ofrezco un café y puedes elegir cómo ganarlo: «si mañana llueve» o «si no llueve». Si eliges lo primero, parece que la lluvia te resulta más probable.

Frank Ramsey y L. J. Savage convirtieron esa idea en una receta. Hay dos ingredientes: cuán probable te parece cada caso (una **probabilidad**) y cuánto te importa cada premio (unos **puntos**). Una apuesta vale la suma de cada probabilidad multiplicada por los puntos de lo que ganas en ese caso. La teoría dice que una persona razonable elige como si hiciera esa cuenta. Si es así, se puede ir al revés: de sus elecciones a sus números.

## El juego

Mañana llueve o no llueve. Hay cinco premios, y para Rosa (nombre ficticio) cada uno es mejor que el anterior:

> 1. nada → 2. un café → 3. un libro → 4. una laptop → 5. una beca

Una apuesta dice qué recibe Rosa en cada caso. Escribimos primero lo que gana **si llueve** y después lo que gana **si no llueve**. Estas son cuatro elecciones suyas:

| | Prefiere | antes que |
|---|---|---|
| 1 | (nada, libro) | (café, nada) |
| 2 | (café, libro) | (libro, nada) |
| 3 | (laptop, libro) | (libro, beca) |
| 4 | (beca, libro) | (laptop, beca) |

## Cada mitad es normal

Demos puntos parejos a los premios: nada 0, café 1, libro 2, laptop 3, beca 4.

Con premios pequeños, Rosa hace lo que haría alguien que cree que llueve con **60 %**:

| Elección | La que prefiere | La otra |
|---|---|---|
| 1 | 0.6 × 0 + 0.4 × 2 = **0.8** | 0.6 × 1 + 0.4 × 0 = 0.6 |
| 2 | 0.6 × 1 + 0.4 × 2 = **1.4** | 0.6 × 2 + 0.4 × 0 = 1.2 |

Con premios grandes, hace lo que haría alguien que cree que llueve con **75 %**:

| Elección | La que prefiere | La otra |
|---|---|---|
| 3 | 0.75 × 3 + 0.25 × 2 = **2.75** | 0.75 × 2 + 0.25 × 4 = 2.5 |
| 4 | 0.75 × 4 + 0.25 × 2 = **3.5** | 0.75 × 3 + 0.25 × 4 = 3.25 |

Pero es la misma lluvia, la de mañana. ¿60 % o 75 %?

## Ningún número sirve para las cuatro

Quizá otros puntos permitan usar un solo número. Veamos qué pasa **sin suponer cuántos puntos vale cada premio**. Basta con pensar los premios como una escalera.

**Elecciones 1 y 2.** La escalera va de «nada» a «libro» y tiene dos escalones: de nada a café, y de café a libro. Al preferir lo que prefiere, Rosa acepta este trato:

| | si no llueve, gana | si llueve, pierde |
|---|---|---|
| Elección 1 | la escalera entera | el escalón 1 |
| Elección 2 | la escalera entera | el escalón 2 |
| **Juntas** | **dos escaleras** | **una escalera** |

Arriesga una escalera para ganar dos. Eso solo conviene si la lluvia es **menos del doble** de probable que la no lluvia. Es decir, la probabilidad de lluvia es **menor que 2/3**.

**Elecciones 3 y 4.** Ahora la escalera va de «libro» a «beca».

| | si llueve, gana | si no llueve, pierde |
|---|---|---|
| Elección 3 | el escalón 1 | la escalera entera |
| Elección 4 | el escalón 2 | la escalera entera |
| **Juntas** | **una escalera** | **dos escaleras** |

Arriesga dos escaleras para ganar una. Eso solo conviene si la lluvia es **más del doble** de probable que la no lluvia: la probabilidad es **mayor que 2/3**.

Ningún número está a los dos lados. Por lo tanto, ninguna probabilidad explica las cuatro elecciones, demos a los premios los puntos que les demos.

<details>
<summary>La misma prueba con letras</summary>

Sea *p* la probabilidad de lluvia, *q* = 1 − *p*, y u1, ..., u5 los puntos de los cinco premios.

- De la elección 1: *q*(u3 − u1) > *p*(u2 − u1). De la 2: *q*(u3 − u1) > *p*(u3 − u2). Sumando, 2*q*(u3 − u1) > *p*(u3 − u1), así que 2*q* > *p*, es decir, *p* < 2/3.
- De la elección 3: *p*(u4 − u3) > *q*(u5 − u3). De la 4: *p*(u5 − u4) > *q*(u5 − u3). Sumando, *p*(u5 − u3) > 2*q*(u5 − u3), así que *p* > 2*q*, es decir, *p* > 2/3.

Contradicción. ∎

</details>

## ¿No será que Rosa es irracional?

Rosa ordena las 25 apuestas posibles sumando dos números:

| Premio | nada | café | libro | laptop | beca |
|---|---|---|---|---|---|
| Si llueve | 0 | 9 | 18 | 198 | 378 |
| Si no llueve | 0 | 6 | 12 | 72 | 132 |

Por ejemplo, (nada, libro) vale 0 + 12 = 12 y (café, nada) vale 9 + 0 = 9. Con esto, Rosa:

- tiene un orden completo, sin círculos y sin empates,
- nunca prefiere una apuesta que le da menos pase lo que pase (dominancia),
- ignora lo que dos apuestas tienen en común (el principio de la cosa segura),
- con cualesquiera dos premios, siempre prefiere que el mejor le toque si llueve (el postulado P4 de Savage).

De hecho cumple los postulados P1 a P5 de Savage.

## Tres salidas, y ninguna es gratis

1. **«Rosa es irracional».** Entonces hay que decir qué regla rompe. No es ninguna de las anteriores, así que hay que proponer otra y mostrar que la razón la exige.
2. **«Es razonable, pero no tiene un número».** Considera más probable que llueva, y no hay un *cuánto*. Entonces elegir bien no garantiza tener grados de creencia medibles.
3. **«Tiene un número, pero con lluvia los premios le importan distinto».** Entonces cualquier número sirve, 10 % o 90 %, si ajustamos los puntos. Sus elecciones ya no dicen cuál es el suyo.

Hay más salidas. ¿Con cuál te quedas?

## La moraleja

Para leer lo que alguien cree en lo que hace no basta con que elija de manera coherente. Quien interpreta tiene que añadir supuestos que la conducta no le entrega.

Savage sí obtiene un único número, porque supone además que siempre se pueden ofrecer apuestas más finas (por ejemplo, agregando tantos lanzamientos de moneda como haga falta). Ese es su postulado P6. No es tanto una regla de buen razonamiento como una exigencia de que haya muchísimas apuestas disponibles. El ejemplo deja ver cuánto trabajo hacen esos supuestos «estructurales».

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
