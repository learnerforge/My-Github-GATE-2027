# GATE DA 2025 — Q28 — Spectrum of the rank-one update I + xx^T

## Metadata
- Year/session: GATE DA 2025, Session 5
- Question: Q28, 1 mark, MSQ
- Official final key: A; B
- Paper: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf (PDF page 16)
- Answer key: https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf

## Problem (concise restatement)
Let `A = I_n + x x^T`, where `I_n` is the `n x n` identity and `x in R^n` satisfies `x^T x = 1` (so `x` is a unit vector). Which statements are correct?

- (A) The rank of `A` is `n`.
- (B) `A` is invertible.
- (C) `0` is an eigenvalue of `A`.
- (D) `A^{-1}` has a negative eigenvalue.

## Solution
**Step 1 — Structure of `A`.**
`A` is symmetric because `A^T = I + (x x^T)^T = I + x x^T = A`. It is the identity plus a rank-one matrix `x x^T`. Since `||x||^2 = x^T x = 1`:

`A x = x + x (x^T x) = x + x = 2x`.

So `x` is an eigenvector with eigenvalue `2`.

**Step 2 — Action on the orthogonal complement of `x`.**
Let `x^perp = {y in R^n : x^T y = 0}`. This is an `(n-1)`-dimensional subspace and `R^n = span{x} ⊕ x^perp`. For any `y in x^perp`:

`A y = y + x (x^T y) = y + 0 = y`.

So every vector in `x^perp` is an eigenvector with eigenvalue `1`, of multiplicity `n - 1`.

**Step 3 — Spectrum and rank.**
The eigenvalues of `A` are therefore

- `λ = 2`, with multiplicity `1`;
- `λ = 1`, with multiplicity `n - 1`.

Since `A` is symmetric, it is orthogonally diagonalizable: `A = Q diag(2, 1, ..., 1) Q^T` for an orthogonal `Q` whose first column is `x`. In particular:

- `det(A) = 2 * 1^{n-1} = 2 != 0`, so `A` is invertible;
- `rank(A) = n` (all `n` eigenvalues are nonzero);
- `0` is not an eigenvalue.

**Step 4 — The inverse.**
Since the eigenvalues are `2, 1, ..., 1`, the eigenvalues of `A^{-1}` are `1/2, 1, ..., 1`, all strictly positive. Explicitly, the Sherman-Morrison formula (or direct multiplication) gives

`A^{-1} = I - (1/2) x x^T`,

because

`(I + x x^T)(I - (1/2) x x^T) = I + x x^T - (1/2) x x^T - (1/2) x (x^T x) x^T = I + (1/2) x x^T - (1/2) x x^T = I`,

using `x^T x = 1`.

### Option-by-option evaluation
| Option | Verdict | Justification |
|---|---|---|
| A | **True** | Eigenvalues are `2` (once) and `1` (`n-1` times), none zero, so `rank(A) = n`. |
| B | **True** | `det(A) = 2 != 0`, or equivalently explicit inverse `I - (1/2)xx^T` exists. |
| C | False | `0` is not an eigenvalue; `A` is invertible so `Ax = 0` only for `x = 0`. |
| D | False | Eigenvalues of `A^{-1}` are `1/2` and `1`, all positive; no negative eigenvalue. |

The key is **A; B**.

## Verification
**Direct check via determinant lemma.** For any `u, v` with `1 + v^T u != 0`,

`det(I + u v^T) = 1 + v^T u`.
With `u = v = x` and `x^T x = 1`: `det(A) = 1 + 1 = 2 != 0`. Hence `A` is invertible and has full rank `n` (options A and B). This independently confirms the spectrum-based calculation.

**Small-case check (`n = 1`).** `x = ±1`, `A = 1 + 1 = 2`; eigenvalues `{2}`, rank 1, determinant 2, inverse `1/2` positive. A, B true; C, D false. Matches.

**Trace check (`n = 2`, `x = (1,0)^T`).** `A = [[1,0],[0,1]] + [[1,0],[0,0]] = [[2,0],[0,1]]`. Eigenvalues 2 and 1, trace 3 = `n + x^T x = 2 + 1 = 3`; rank 2; `A^{-1} = [[1/2,0],[0,1]]`, eigenvalues `1/2` and `1` (no negative). Matches the general result.

## Exam takeaway
For `A = I + x x^T` with unit `x`, split `R^n` into `span{x}` and `x^perp`: the update doubles the eigenvalue along `x` and leaves everything orthogonal to `x` unchanged. This "spectrum update" picture instantly gives eigenvalues `2` and `1` (multiplicity `n-1`), hence full rank, invertibility, positive definiteness and a positive-definite inverse. A matrix of the form `I + x x^T` can never be singular with `x^T x = 1`; singular rank-one updates require `I - x x^T` with `x^T x = 1`.
