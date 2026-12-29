# GATE DA 2025 — Q25 — Orthonormal bases of R^n

## Metadata
- Year/session: GATE DA 2025, Session 5
- Question: Q25, 1 mark, MSQ
- Official final key: B; D
- Paper: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf (PDF page 15)
- Answer key: https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf

## Problem (concise restatement)
Which statements about orthonormal vectors and bases in `R^n` are correct?

- (A) `R^n` has a unique set of orthonormal basis vectors.
- (B) `R^n` does not have a unique set of orthonormal basis vectors.
- (C) Linearly independent vectors in `R^n` are orthonormal.
- (D) Orthonormal vectors in `R^n` are linearly independent.

## Solution
Recall the definitions. Vectors `v_1, ..., v_k in R^n` are **orthonormal** if
`v_i^T v_j = 0` for `i != j` (orthogonal) and `v_i^T v_i = 1` for all `i` (unit length). An **orthonormal basis** of `R^n` is an orthonormal set of exactly `n` vectors.

**Option (A): "R^n has a unique set of orthonormal basis vectors" — FALSE.**
There are many orthonormal bases. For `n = 2`:

- the standard basis `{(1,0)^T, (0,1)^T}`;
- the reversed basis `{(0,1)^T, (1,0)^T}`;
- the negated basis `{(-1,0)^T, (0,-1)^T}`;
- the rotated basis `{(cos θ, sin θ)^T, (-sin θ, cos θ)^T}` for any angle `θ`;
- the Hadamard-type basis `{(1,1)^T/sqrt(2), (1,-1)^T/sqrt(2)}`.

All satisfy `Q^T Q = I`, so none is preferred. The standard basis is merely the most convenient, not the only one.

**Option (B): "R^n does not have a unique set of orthonormal basis vectors" — TRUE.**
This is the logical negation of (A) and is witnessed by the explicit distinct orthonormal bases listed above. More generally, for every orthogonal matrix `Q` (`Q^T Q = I`), the columns of `Q` form an orthonormal basis, and there are infinitely many such `Q` (e.g. all rotations and reflections). In fact, applying the same test to `n = 1` already gives two orthonormal bases, `{1}` and `{-1}`.

**Option (C): "Linearly independent vectors in R^n are orthonormal" — FALSE.**
Linear independence says only that `c_1 v_1 + ... + c_k v_k = 0` forces all `c_i = 0`; it says nothing about lengths or angles. Counterexample in `R^2`: `v_1 = (1,0)^T`, `v_2 = (1,1)^T`. These are linearly independent (`det [[1,1],[0,1]] = 1 != 0`), but `v_1^T v_2 = 1 != 0` (not orthogonal) and `v_2^T v_2 = 2 != 1` (not unit). So they are independent but not orthonormal. (Equivalently, every orthonormal set is linearly independent, but the converse fails; see (D).)

**Option (D): "Orthonormal vectors in R^n are linearly independent" — TRUE.**
Suppose `v_1, ..., v_k` are orthonormal and `c_1 v_1 + ... + c_k v_k = 0`. Take the inner product of both sides with `v_j`:

`0 = v_j^T (sum_i c_i v_i) = sum_i c_i (v_j^T v_i) = c_j * 1 = c_j`,

because `v_j^T v_i = 0` for `i != j` and `v_j^T v_j = 1`. This holds for every `j`, so all `c_j = 0`; the vectors are linearly independent. (If the vectors are `n` orthonormal vectors in `R^n`, they automatically form an orthonormal basis.)

### Truth table for the options
| Option | Verdict | Justification |
|---|---|---|
| A | False | Multiple orthonormal bases exist, e.g. standard and rotated/negated versions. |
| B | **True** | Direct negation of A with explicit examples; infinitely many orthogonal `Q` give bases. |
| C | False | `(1,0)`, `(1,1)` in `R^2` are independent but neither orthogonal nor unit. |
| D | **True** | Inner product with `v_j` isolates `c_j = 0`; standard proof. |

The key is **B; D**.

## Verification
- **(A) vs (B):** they are logical complements, so exactly one must be true; the list of bases settles that (B) is the true one.
- **(D) sanity check by counting:** in `R^n`, the maximum size of an orthonormal set is `n` (by Bessel's inequality / extension to an orthonormal basis). This is possible precisely because orthonormal sets are linearly independent; if they were not, an orthonormal set could be larger than `n` in `R^n`, which is impossible.
- **(C) explicit determinant/angle check:** for `(1,0)` and `(1,1)`, `det = 1 != 0` proves independence; dot product `1` and squared norm `2` prove not orthonormal. This counterexample is minimal and sufficient to refute a "for all" statement.
- **(D) matrix check:** if `V` has orthonormal columns, then `V^T V = I_k`, so `rank(V) = k`; a matrix with full column rank has linearly independent columns. Same conclusion.

## Exam takeaway
Orthonormal is strictly stronger than linearly independent: orthonormal implies independent, but independent does not imply orthonormal (you can always Gram-Schmidt an independent set into an orthonormal one). Also, "unique basis" is almost always false: bases are never unique, and orthonormal bases are even less so (negate any basis vector, or rotate the standard basis). When an MSQ pairs a statement with its exact negation (A and B here), exactly one of the pair is true; use that to check your reasoning.
