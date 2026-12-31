<h1 align="center">
Matrix Multiplication in O(n<sup>log<sub>2</sub>7</sup>)
</h1>

Multiply two 2 x 2 block matrices with **7** block products instead of 8, then apply the same step inside each block. The work grows as n<sup>log<sub>2</sub>7</sup>, about n<sup>2.807</sup>, instead of n<sup>3</sup>.

|||
| :---: | :---: |
|`C11 = A11xB11 + A12xB21`|`C12 = A11xB12 + A12xB22`|
|`C21 = A21xB11 + A22xB21`|`C22 = A21xB12 + A22xB22`|

## The method

Sums of A blocks and of B blocks (no multiplying):

`S1 = A21+A22`  
`S2 = S1-A11`  
`S3 = A11-A21`  
`S4 = A12-S2`

`T1 = B12-B11`  
`T2 = B22-T1`  
`T3 = B22-B12`  
`T4 = T2-B21`

The seven products:

`M5 = A11xB11`  
`M6 = A12xB21`  
`P3 = S4xB22`  
`P4 = A22xT4`  
`P5 = S1xT1`  
`P6 = S2xT2`  
`P7 = S3xT3`

The result:

`C11 = M5+M6`  
`U2 = M5+P6`  
`U3 = U2+P7`  
`C12 = U2+P5+P3`  
`C21 = U3-P4`  
`C22 = U3+P5`

`M5`, `M6` and `C11 = M5+M6` are the same as in the first version of this method. The rest is Winograd's form of Strassen's 1969 method: 7 products and 15 additions. There is no dividing, and the left factor of every product stays on the left, so it works when the blocks are matrices.

| Size n | Scalar multiplications, this method | Schoolbook method |
|---:|---:|---:|
| 2 | 7 | 8 |
| 64 | 117,649 | 262,144 |
| 1,024 | 282,475,249 | 1,073,741,824 |

In real programs the step stops at blocks of about 32, where ordinary multiplication is faster.

## Run

Python 3, no packages needed.

```
python3 matmul.py 100            # multiply and check against the schoolbook method
python3 check_original.py        # check every line of the first version
python3 -m unittest test_matmul  # all sizes 1 to 70, and blocks that do not commute
```

## The first version, and what it taught

The first version of this page claimed six products, which would give n<sup>log<sub>2</sub>6</sup>, about n<sup>2.585</sup>. It used:

`M1 = (A11+A21)x(B11-B12)`, `M2 = (A12+A22)x(B21-B22)`, `M3 = (A11+A21)x(B11+B12)`, `M4 = (A12+A22)x(B21+B22)`, `M5 = A11xB11`, `M6 = A12xB21`

`check_original.py` checks each claimed line exactly:

| Line | |
|---|---|
| `S1+S2 = C11+C21` | true |
| `S3+S4 = C12+C22` | true |
| `S5 = C11+C22` | **false**: S5 = (M1+M2+M3+M4)/2 is C11+C21 |
| `S6 = C12+C21` | **false** |
| `S7 = C11+C12+C21+C22` | never made from the products |
| `C11 = M5+M6` | true |
| `C21 = S1+S2-C11` | true |

So the six products give C11, C21 and the sum C12+C22, but not C12 and C22 apart.

**Why one more product cannot rescue it.** Every product in the set that contains B12 or B22 has A11 tied to A21, or A12 tied to A22. C12 needs A11xB12 and A12xB22 without A21 or A22. Taking away any combination of the six always leaves a remainder with two independent pieces, one in A11/A21 x B11/B12 and one in A12/A22 x B21/B22, and a single product can cover only one.

**Why no set of six can work.** Winograd proved in 1971 that a 2 x 2 matrix product needs at least 7 multiplications when the entries may be matrices, which is what the recursion needs.

**Lessons**

1. Check each identity exactly before building on it. Here two lines looked right and were not.
2. The pairs M1, M3 and M2, M4 do not save anything: (M1+M3)/2 and (M3-M1)/2 are just the two products (A11+A21)xB11 and (A11+A21)xB12, at the same count.
3. A claim below 7 for 2 x 2 blocks should be checked against the proof that 7 is the minimum before anything else.

## References

1. Strassen, V. (1969). "Gaussian elimination is not optimal." *Numerische Mathematik* 13, 354-356.
2. Winograd, S. (1971). "On multiplication of 2 x 2 matrices." *Linear Algebra and its Applications* 4, 381-388.
