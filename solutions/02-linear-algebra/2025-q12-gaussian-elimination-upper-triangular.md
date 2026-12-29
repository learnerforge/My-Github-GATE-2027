# GATE DA 2025 — Q12 — Cost of Gaussian elimination on an upper triangular matrix

## Metadata
- Year/session: GATE DA 2025, Session 5
- Question: Q12, 1 mark, MCQ
- Official final key: B
- Paper: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf (PDF page 10)
- Answer key: https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf

## Problem (concise restatement)
An arbitrary `n x n` upper triangular matrix is given. The question asks for the asymptotic order (in `n`) of the number of additions and multiplications used by Gaussian elimination applied to this matrix. The options are `O(n)`, `O(n^2)`, `O(n^3)` and `O(n^4)`.

## Solution
**Step 1 — What Gaussian elimination does.**
Gaussian elimination has two phases:

1. **Forward elimination:** for each column `k = 1, ..., n-1`, use the pivot `a_kk` to eliminate the entries below it in rows `i = k+1, ..., n`, via
   `row_i <- row_i - (a_ik / a_kk) * row_k`.
2. **Back substitution:** solve the resulting upper triangular system `Ux = b` from the bottom row upward:
   `x_i = (b_i - sum_{j=i+1}^{n} u_ij x_j) / u_ii`, for `i = n, n-1, ..., 1`.

**Step 2 — Forward elimination on an upper triangular matrix.**
For an upper triangular matrix, `a_ik = 0` for every `i > k`. That is exactly the block that the forward phase would eliminate. Hence:

- there are no nonzero entries below the diagonal to eliminate;
- no row operations are needed (the elimination step is already complete);
- the only "multiplication" that would occur in a naive loop is `0 * (something)`, which is not counted as a required arithmetic operation.

So the forward elimination phase contributes `O(n^2)` or less (in fact zero nonzero operations if the zeros are exploited, or `O(n^3)` zero-operations only if one deliberately runs a dense algorithm that multiplies by known zeros). Algorithmically, the matrix is already in row echelon form.

**Step 3 — Count the back substitution work.**
For row `i`, computing `sum_{j=i+1}^{n} u_ij x_j` uses

- `n - i` multiplications and `n - i - 1` additions, plus one subtraction from `b_i`;
- one division by `u_ii` (divisions are not the quantity asked about; multiplications and additions dominate).

Summing over `i = n, n-1, ..., 1`:

- multiplications: `sum_{i=1}^{n} (n-i) = n(n-1)/2`;
- additions/subtractions: `sum_{i=1}^{n} (n-i) = n(n-1)/2` (each row accumulates `n-i` terms and subtracts from `b_i`, i.e. `n-i` additions in the usual counting).

Total additions + multiplications: `n(n-1) = O(n^2)`.

**Step 4 — Match the option.**
`O(n^2)` is option **(B)**.

### Why the tempting alternatives fail
- **`O(n)` (A):** too small. Back substitution itself already touches about `n^2/2` off-diagonal entries of `U`; reading the matrix alone is `O(n^2)`.
- **`O(n^3)` (C):** that is the cost of Gaussian elimination on a **general (dense)** `n x n` matrix, where forward elimination genuinely creates `Theta(n^3)` nonzero operations. The hypothesis "upper triangular" removes the entire forward elimination cost. Choosing this option means ignoring the structure of the input.
- **`O(n^4)` (D):** no standard elimination algorithm costs quartic time; this is a distractor.

## Verification
Take `n = 3` and a generic upper triangular matrix with nonzero entries above the diagonal. Forward elimination needs no row operation because the three sub-diagonal entries are already zero. Back substitution performs:

- row 3: `x_3 = b_3 / u_33` — 0 multiplications, 0 additions;
- row 2: `x_2 = (b_2 - u_23 x_3) / u_22` — 1 multiplication, 1 addition;
- row 1: `x_1 = (b_1 - u_12 x_2 - u_13 x_3) / u_11` — 2 multiplications, 2 additions.

Total: 3 multiplications and 3 additions, which equals `n(n-1)/2 = 3` in each category. The formula `n(n-1)` scales as `Theta(n^2)`, confirming `O(n^2)` and the key B.

## Exam takeaway
The cost of Gaussian elimination is governed by the *fill-in* it creates and by the phase in which nonzero work happens. A triangular matrix is already eliminated, so only back substitution remains, giving `Theta(n^2)`. Reserve `O(n^3)` strictly for a general dense matrix (or for a factorization such as LU of a dense matrix). The same logic explains why solving a triangular system is `O(n^2)` while solving a general system is `O(n^3)`.
