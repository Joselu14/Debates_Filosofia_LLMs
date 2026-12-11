#!/usr/bin/env python3
"""Comprueba el ejemplo de actualizar y acertar con fracciones exactas."""
from fractions import Fraction as F

P = {"w1": F(1, 10), "w2": F(4, 10), "w3": F(4, 10), "w4": F(1, 10)}
A = {"w1", "w3"}
celdas = [{"w1", "w2"}, {"w3", "w4"}]


def prob(X):
    return sum(P[w] for w in X)


def despues(w):
    celda = next(c for c in celdas if w in c)
    return prob(A & celda) / prob(celda)


def inexactitud(q, w):
    return (q - (1 if w in A else 0)) ** 2


antes = prob(A)
esperada_antes = sum(P[w] * inexactitud(antes, w) for w in P)
esperada_despues = sum(P[w] * inexactitud(despues(w), w) for w in P)

pruebas = {
    "las probabilidades suman 1": sum(P.values()) == 1,
    "C1 se cumple en este caso": antes == sum(prob(c) * prob(A & c) / prob(c) for c in celdas),
    "en w1 la inexactitud pasa de 1/4 a 16/25": (
        inexactitud(antes, "w1") == F(1, 4) and inexactitud(despues("w1"), "w1") == F(16, 25)
    ),
    "en promedio baja de 1/4 a 4/25": (esperada_antes, esperada_despues) == (F(1, 4), F(4, 25)),
}
for nombre, ok in pruebas.items():
    print(("OK    " if ok else "FALLA ") + nombre)
raise SystemExit(0 if all(pruebas.values()) else 1)
