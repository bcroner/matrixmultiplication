#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Check every line of the original six-product method, exactly, for any entries.

Each product (sum of A entries) x (sum of B entries) is written as a 4 x 4 table of coefficients:
row = which A entry (11, 12, 21, 22), column = which B entry. Two expressions are the same
for every possible matrix exactly when their tables are equal.
"""
from fractions import Fraction as F

def prod(a, b): return [[F(x * y) for y in b] for x in a]
def add(*X): return [[sum(t[i][j] for t in X) for j in range(4)] for i in range(4)]
def scale(c, X): return [[c * x for x in r] for r in X]
def sub(X, Y): return add(X, scale(-1, Y))

E = lambda i: [1 if k == i else 0 for k in range(4)]   # 0 = 11, 1 = 12, 2 = 21, 3 = 22
C11 = add(prod(E(0), E(0)), prod(E(1), E(2))); C12 = add(prod(E(0), E(1)), prod(E(1), E(3)))
C21 = add(prod(E(2), E(0)), prod(E(3), E(2))); C22 = add(prod(E(2), E(1)), prod(E(3), E(3)))

M1 = prod([1, 0, 1, 0], [1, -1, 0, 0]); M2 = prod([0, 1, 0, 1], [0, 0, 1, -1])
M3 = prod([1, 0, 1, 0], [1, 1, 0, 0]);  M4 = prod([0, 1, 0, 1], [0, 0, 1, 1])
M5 = prod(E(0), E(0)); M6 = prod(E(1), E(2))
h = F(1, 2)
S1 = scale(h, add(M1, M3)); S2 = scale(h, add(M2, M4)); S3 = scale(h, sub(M3, M1)); S4 = scale(h, sub(M4, M2))
S5 = scale(h, add(M1, M2, M3, M4)); S6 = scale(h, add(M1, scale(-1, M2), M3, scale(-1, M4)))

LINES = [("S1+S2 = C11+C21", add(S1, S2), add(C11, C21)), ("S3+S4 = C12+C22", add(S3, S4), add(C12, C22)),
         ("S5 = C11+C22", S5, add(C11, C22)), ("S6 = C12+C21", S6, add(C12, C21)),
         ("C11 = M5+M6", add(M5, M6), C11), ("C21 = S1+S2-C11", sub(add(S1, S2), add(M5, M6)), C21)]

if __name__ == "__main__":
    for name, left, right in LINES:
        print(f"{'true ' if left == right else 'FALSE'}  {name}")
    print("S5 is really C11+C21:", S5 == add(C11, C21))
    print("S7 = C11+C12+C21+C22 is not made from any of M1 to M6, so S8 to SB, C12 and C22 cannot be computed.")
