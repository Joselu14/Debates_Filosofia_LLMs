# Respuesta (ábrela después de tu debate)

## C1 es verdadera

Como cada celda tiene probabilidad positiva, P(Ei) · P(A | Ei) = P(A y Ei). Las celdas no se solapan y cubren todo Omega, así que sumar P(A y Ei) sobre todas da P(A). ∎

## C2 es falsa

| Estado | Probabilidad | ¿Está en A? | Celda |
|---|---|---|---|
| w1 | 1/10 | sí | E1 |
| w2 | 4/10 | no | E1 |
| w3 | 4/10 | sí | E2 |
| w4 | 1/10 | no | E2 |

Aquí P(A) = 1/2, P(A | E1) = 1/5 y P(A | E2) = 4/5.

Supón que el estado real es w1. Antes, tu inexactitud era (1/2 − 1)² = **1/4**. Aprendes E1, que es verdad, y tu inexactitud pasa a (1/5 − 1)² = **16/25**. Empeoraste.

Y sin embargo, **en promedio** actualizar te mejora: la inexactitud esperada baja de 1/4 a 4/25.

## Lo mismo con una bolsa de fichas

Hay diez fichas: 1 roja redonda, 4 azules redondas, 4 rojas cuadradas y 1 azul cuadrada. Sacas una sin mirar y quieres saber si es roja. La mitad lo son.

Imagina que te tocó la roja redonda y alguien te dice, con verdad, «es redonda». Solo una de las cinco redondas es roja, así que tu confianza en «es roja» baja de 50 % a 20 %. Aprendiste algo cierto y quedaste más lejos de la verdad.

## Qué mirar en tu debate

- ¿Dieron todos los números, o solo la idea?
- ¿Alguien contestó «en promedio mejora» como si eso respondiera C2?
- Que los dos modelos coincidan no agrega nada si no puedes rehacer el cálculo.
