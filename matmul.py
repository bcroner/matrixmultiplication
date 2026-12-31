#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Matrix multiplication with 7 block products instead of 8, applied recursively: O(n^log2(7)), about n^2.807.

  python3 matmul.py            multiply two random matrices and check against the schoolbook method
  python3 matmul.py 100        the same at size 100

Exact integer arithmetic, no packages needed. No division, so it works in any ring, including when
the entries are themselves matrices (the products are never reordered).
"""
import random, sys

CUTOFF = 32   # below this size the schoolbook method is faster in practice

class Counter:
    def __init__(self): self.scalar = 0

def schoolbook(A, B, k=None):
    n, m, p = len(A), len(B), len(B[0])
    if k: k.scalar += n * m * p
    return [[sum(A[i][t] * B[t][j] for t in range(m)) for j in range(p)] for i in range(n)]

def add(X, Y): return [[a + b for a, b in zip(r, s)] for r, s in zip(X, Y)]
def sub(X, Y): return [[a - b for a, b in zip(r, s)] for r, s in zip(X, Y)]

def split(X):
    h = len(X) // 2
    return [r[:h] for r in X[:h]], [r[h:] for r in X[:h]], [r[:h] for r in X[h:]], [r[h:] for r in X[h:]]

def join(C11, C12, C21, C22):
    return [a + b for a, b in zip(C11, C12)] + [a + b for a, b in zip(C21, C22)]

def seven(A, B, mul):
    """One step on 2x2 blocks: 7 products, 15 additions (Winograd's form of Strassen's method)."""
    A11, A12, A21, A22 = split(A); B11, B12, B21, B22 = split(B)
    S1 = add(A21, A22); S2 = sub(S1, A11); S3 = sub(A11, A21); S4 = sub(A12, S2)
    T1 = sub(B12, B11); T2 = sub(B22, T1); T3 = sub(B22, B12); T4 = sub(T2, B21)
    M5 = mul(A11, B11)          # kept from the original README
    M6 = mul(A12, B21)          # kept from the original README
    P3 = mul(S4, B22); P4 = mul(A22, T4); P5 = mul(S1, T1); P6 = mul(S2, T2); P7 = mul(S3, T3)
    C11 = add(M5, M6)           # kept from the original README
    U2 = add(M5, P6); U3 = add(U2, P7); U4 = add(U2, P5)
    return join(C11, add(U4, P3), sub(U3, P4), add(U3, P5))

def multiply(A, B, k=None, cutoff=CUTOFF):
    """A times B for square matrices of any size (padded with zeros to a power of two)."""
    n = len(A); size = 1
    while size < n: size *= 2
    pad = lambda X: [r + [0] * (size - n) for r in X] + [[0] * size for _ in range(size - n)]
    def rec(X, Y):
        if len(X) <= cutoff: return schoolbook(X, Y, k)
        return seven(X, Y, rec)
    return [r[:n] for r in rec(pad(A), pad(B))[:n]]

def main(a):
    n = int(a[0]) if a else 64
    A = [[random.randint(-99, 99) for _ in range(n)] for _ in range(n)]
    B = [[random.randint(-99, 99) for _ in range(n)] for _ in range(n)]
    k7, k8 = Counter(), Counter()
    same = multiply(A, B, k7, cutoff=1) == schoolbook(A, B, k8)
    print(f"size {n}: results {'match' if same else 'DIFFER'}; scalar multiplications {k7.scalar:,} against {k8.scalar:,} for the schoolbook method")
    return 0 if same else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
