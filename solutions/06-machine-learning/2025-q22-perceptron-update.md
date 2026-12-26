# GATE DA 2025 — Q22 — Linear classifier update
**Source:** Official GATE 2025 DA paper, Q22, page 14: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
**Topic:** Perceptron-style update and score monotonicity for a misclassified positive sample.

Question summary: For y_n=+1 and old score f_old=w_oldᵀx_n+b_old<0, update w_new=w_old+x_n and b_new=b_old+1. Compare scores.

## Solution
f_new=(w_old+x_n)ᵀx_n+(b_old+1)
=w_oldᵀx_n+b_old+x_nᵀx_n+1
=f_old+||x_n||²+1.
Since ||x_n||²≥0, the increment is strictly positive.
Thus f_new>f_old.

**Answer:** Option A.

**Verification status:** Independently derived; compare with official final key before marking key-verified.