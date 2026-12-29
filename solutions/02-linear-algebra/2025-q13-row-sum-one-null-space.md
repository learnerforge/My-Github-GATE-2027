# GATE DA 2025 — Q13 — Singularity of A^3 - 2A^2 + A when every row sum is 1

## Metadata
- Year/session: GATE DA 2025, Session 5
- Question: Q13, 1 mark, MCQ
- Official final key: C
- Paper: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf (PDF page 10)
- Answer key: https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf

## Problem (concise restatement)
Let `A` be a real `n x n` matrix in which every row sums to `1`. Define `B = A^3 - 2A^2 + A` and consider the homogeneous system `Bx = 0` for `x in R^n`. Decide whether it has no solution, exactly two solutions, infinitely many solutions, or a unique solution.

## Solution
**Step 1 — Translate "each row sums to 1" into a matrix equation.**
Let `e = (1, 1, ..., 1)^T` be the all-ones vector. The `i`-th entry of `Ae` is the sum of row `i` of `A`, which is `1`. Hence

`A e = e`.

So `e` is an eigenvector of `A` with eigenvalue `1`, and `e != 0`.

**Step 2 — Factor `B`.**
Write `B` as a polynomial in `A`:

`B = A^3 - 2A^2 + A = A(A^2 - 2A + I) = A(A - I)^2`.

The scalar polynomial is `p(t) = t^3 - 2t^2 + t = t(t-1)^2`.

**Step 3 — Apply `B` to the all-ones vector.**
Because `Ae = e`, we also have `A^k e = A^{k-1} e = ... = e` for every `k >= 0`. Therefore

`B e = (A^3 - 2A^2 + A) e = e - 2e + e = 0`.

Equivalently, using the factorization: `(A - I)e = e - e = 0`, so `A(A-I)^2 e = 0`.

**Step 4 — Conclude the solution set is infinite.**
The vector `e` is nonzero and satisfies `B e = 0`, so `e` lies in the null space `N(B)`. The null space therefore has dimension at least `1`. For any scalar `t in R`, `B(t e) = t B e = 0`, so every vector `t e` is a solution; these are infinitely many distinct vectors. Hence the system has **infinitely many solutions**, which is option **(C)**.

### Option-by-option check (MCQ)
| Option | Statement | Verdict | Reason |
|---|---|---|---|
| A | `Bx = 0` has no solution | False | `x = 0` always solves a homogeneous system. |
| B | `Bx = 0` has exactly two solutions | False | A homogeneous linear system over `R` has either only the zero solution (1 solution) or infinitely many; a line `{t e}` alone already gives infinitely many. |
| C | `Bx = 0` has infinitely many solutions | **True** | `e != 0` is in the null space (Step 3), so nullity >= 1 and the solution set is an infinite subspace. |
| D | `Bx = 0` has a unique solution | False | Unique solution would mean `N(B) = {0}`, i.e. `B` invertible; but `B e = 0` with `e != 0`, so `B` is singular. |

The key is **C**.

## Verification
Use an independent check via eigenvalues and the determinant. Since `Ae = e`, `A` has `1` as an eigenvalue. If `Av = λv`, then `Bv = p(λ)v` with `p(λ) = λ(λ-1)^2`; in particular for the eigenvalue `λ = 1` we get `p(1) = 0`. Thus `0` is an eigenvalue of `B`, so `det(B) = 0`, `B` is not invertible, and `N(B)` is nonzero.

Concrete example: take `A = I_n`. Every row of `A` sums to `1`, and `A^3 - 2A^2 + A = I - 2I + I = 0`, so `B = 0` and every `x in R^n` is a solution. For a non-diagonal example with `n = 2`, take `A = [[0, 1], [1, 0]]` (each row sums to 1). Then `A^2 = I`, so `B = A - 2I + A = 2A - 2I = [[-2, 2], [2, -2]]`, whose null space is spanned by `(1,1)^T = e`, giving infinitely many solutions `t(1,1)^T`. Both examples agree with the key C. (The key holds for every `A` with row sums 1; the particular `B` can differ: zero in the first example, rank 1 in the second, but always singular.)

## Exam takeaway
"Each row sums to 1" is a hidden eigenvector statement: `A e = e`. To test singularity of a polynomial in `A`, evaluate the polynomial at the known eigenvalue (`p(1) = 0` here). Whenever you can exhibit a nonzero vector in the null space of a homogeneous system, the answer is "infinitely many solutions", never "unique", "exactly two" or "none". Remember also that `x = 0` is always a solution, which rules out "no solution" immediately.
