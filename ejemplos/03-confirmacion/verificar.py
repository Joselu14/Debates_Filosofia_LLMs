#!/usr/bin/env python3
"""Comprueba el contraejemplo de la baraja con fracciones exactas."""
from fractions import Fraction as F

baraja = [(v, p) for v in range(1, 14) for p in ("corazones", "diamantes", "treboles", "picas")]
H = {c for c in baraja if c == (1, "corazones")}
E = {c for c in baraja if c[1] == "corazones"}
H2 = H | {c for c in baraja if c[1] == "picas"}


def P(X, dado=None):
    base = set(baraja) if dado is None else dado
    return F(len(X & base), len(base))


pruebas = {
    "H implica H*": H <= H2,
    "E confirma H": P(H, E) > P(H),
    "E desconfirma H*": P(H2, E) < P(H2),
}
for nombre, ok in pruebas.items():
    print(("OK    " if ok else "FALLA ") + nombre)
raise SystemExit(0 if all(pruebas.values()) else 1)
