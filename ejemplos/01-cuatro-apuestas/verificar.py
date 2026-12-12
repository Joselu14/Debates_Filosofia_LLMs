#!/usr/bin/env python3
"""Verifica el ejemplo de las cuatro apuestas con aritmética entera exacta.

Uso:  python3 verificar.py
No necesita instalar nada. Cada línea dice OK o FALLA.
"""
from fractions import Fraction
from itertools import product

PREMIOS = [1, 2, 3, 4, 5]                      # mayor número = mejor premio
U1 = {1: 0, 2: 9, 3: 18, 4: 198, 5: 378}       # valor del premio si llueve
U2 = {1: 0, 2: 6, 3: 12, 4: 72, 5: 132}        # valor del premio si no llueve


def V(apuesta):
    a, b = apuesta                             # (premio si llueve, premio si no)
    return U1[a] + U2[b]


def comprobar(nombre, condicion):
    print(("OK    " if condicion else "FALLA ") + nombre)
    return condicion


apuestas = list(product(PREMIOS, PREMIOS))
bien = []

bien.append(comprobar("Las 25 apuestas tienen valores distintos (no hay empates)",
                      len({V(f) for f in apuestas}) == 25))

# Orden completo y transitivo: automático, porque se ordena con un puntaje.

bien.append(comprobar("Dominancia: mejorar un premio sin empeorar el otro siempre se prefiere",
                      all(V(f) > V(g) for f in apuestas for g in apuestas
                          if f != g and f[0] >= g[0] and f[1] >= g[1])))

bien.append(comprobar("Cosa segura: lo que ambas apuestas comparten no cambia la preferencia",
                      all((V((a, c)) > V((b, c))) == (V((a, d)) > V((b, d)))
                          and (V((c, a)) > V((c, b))) == (V((d, a)) > V((d, b)))
                          for a, b, c, d in product(PREMIOS, repeat=4))))

bien.append(comprobar("P4 de Savage: con cualquier par de premios prefiere apostar a la lluvia",
                      all(V((x, y)) > V((y, x)) for x in PREMIOS for y in PREMIOS if x > y)))

elecciones = [((1, 3), (2, 1)), ((2, 3), (3, 1)), ((4, 3), (3, 5)), ((5, 3), (4, 5))]
for n, (f, g) in enumerate(elecciones, 1):
    bien.append(comprobar(f"Elección {n}: {f} sobre {g}   ({V(f)} > {V(g)})", V(f) > V(g)))

# Cada mitad, por separado, es una persona corriente: puntos 0, 1, 2, 3, 4 y una
# sola probabilidad de lluvia (60 % con premios pequeños, 75 % con grandes).
PUNTOS = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4}


def esperado(apuesta, p):
    return p * PUNTOS[apuesta[0]] + (1 - p) * PUNTOS[apuesta[1]]


for nombre, premios, p in [("pequeños (1 a 3)", [1, 2, 3], Fraction(3, 5)),
                           ("grandes (3 a 5)", [3, 4, 5], Fraction(3, 4))]:
    mitad = list(product(premios, premios))
    bien.append(comprobar(f"Premios {nombre}: elige igual que quien da {int(p * 100)} % a la lluvia",
                          all((V(f) > V(g)) == (esperado(f, p) > esperado(g, p))
                              for f in mitad for g in mitad)))

# Si los puntos pueden depender del clima, cualquier probabilidad sirve.
for p in [Fraction(1, 10), Fraction(1, 2), Fraction(9, 10)]:
    bien.append(comprobar(
        f"Con puntos que dependen del clima, también sirve {int(p * 100)} % de lluvia",
        all(p * (U1[f[0]] / p) + (1 - p) * (U2[f[1]] / (1 - p)) == V(f) for f in apuestas)))

# El argumento de que ninguna probabilidad las explica está en README.md y es
# una prueba general. Como control adicional, se buscan números que sí las
# expliquen: p = k/100 y utilidades enteras crecientes entre 0 y 12.
from itertools import combinations

encontrado = False
for u in combinations(range(13), 5):
    util = dict(zip(PREMIOS, u))
    for k in range(101):
        if all(k * util[f[0]] + (100 - k) * util[f[1]]
               > k * util[g[0]] + (100 - k) * util[g[1]] for f, g in elecciones):
            encontrado = True
            break
    if encontrado:
        break
bien.append(comprobar("Búsqueda: ningún par (probabilidad, utilidad) de la rejilla da las 4 elecciones",
                      not encontrado))

print()
print("TODO CORRECTO" if all(bien) else "HAY FALLAS")
raise SystemExit(0 if all(bien) else 1)
