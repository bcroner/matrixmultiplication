# SPDX-License-Identifier: AGPL-3.0-or-later
"""python3 -m unittest test_matmul"""
import random, unittest
import check_original as orig, matmul

class Seven(unittest.TestCase):
    def test_every_size_1_to_70(self):
        rnd = random.Random(1)
        for n in range(1, 71):
            A = [[rnd.randint(-50, 50) for _ in range(n)] for _ in range(n)]
            B = [[rnd.randint(-50, 50) for _ in range(n)] for _ in range(n)]
            self.assertEqual(matmul.multiply(A, B, cutoff=1), matmul.schoolbook(A, B), n)
    def test_entries_that_do_not_commute(self):
        # 2x2 matrices whose entries are 3x3 integer matrices: any reordering of a product would show.
        rnd = random.Random(2); r = lambda: [[rnd.randint(-9, 9) for _ in range(3)] for _ in range(3)]
        class Blk:
            def __init__(s, m): s.m = m
            def __add__(s, o): return Blk(matmul.add(s.m, o.m))
            def __sub__(s, o): return Blk(matmul.sub(s.m, o.m))
            def __mul__(s, o): return Blk(matmul.schoolbook(s.m, o.m))
            def __eq__(s, o): return s.m == o.m
            def __radd__(s, o): return s if o == 0 else NotImplemented
        for _ in range(50):
            A = [[Blk(r()) for _ in range(2)] for _ in range(2)]; B = [[Blk(r()) for _ in range(2)] for _ in range(2)]
            mul = lambda X, Y: [[X[0][0] * Y[0][0]]]
            got = matmul.seven(A, B, mul)
            want = [[A[i][0] * B[0][j] + A[i][1] * B[1][j] for j in range(2)] for i in range(2)]
            self.assertEqual(got, want)
    def test_seven_products_per_step(self):
        calls = []
        def mul(X, Y): calls.append(1); return matmul.schoolbook(X, Y)
        matmul.seven([[1, 2], [3, 4]], [[5, 6], [7, 8]], mul); self.assertEqual(len(calls), 7)
    def test_fewer_multiplications(self):
        for n, want in ((2, 7), (4, 49), (64, 7 ** 6)):
            A = [[1] * n for _ in range(n)]; k = matmul.Counter(); matmul.multiply(A, A, k, cutoff=1)
            self.assertEqual(k.scalar, want)

class Original(unittest.TestCase):
    def test_which_lines_hold(self):
        got = {name: left == right for name, left, right in orig.LINES}
        self.assertEqual(got, {"S1+S2 = C11+C21": True, "S3+S4 = C12+C22": True, "S5 = C11+C22": False,
                               "S6 = C12+C21": False, "C11 = M5+M6": True, "C21 = S1+S2-C11": True})

if __name__ == "__main__":
    unittest.main()
