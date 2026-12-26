# GATE DA 2025 — Q60 — PCA maximum variance
**Source:** Official GATE 2025 DA paper, Q60, page 32: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
**Topic:** PCA; Rayleigh quotient and largest covariance eigenvalue.

Question summary: The covariance eigenvalues are λ_i=100^(2−i), i=1,…,100. u is a unit vector in the maximum-variance direction. Evaluate the average squared projection.

## Solution
For a centred dataset, the variance along a unit direction u is uᵀΣu. If u is the eigenvector associated with the largest eigenvalue λ_max, then uᵀΣu=λ_max.
The eigenvalues are 100, 1, 0.01, …, so the largest is λ_1=100.
Therefore the requested variance is 100.

**Answer:** 100.

**Verification status:** Independently derived from the covariance/eigenvector definition; compare with official final key before marking key-verified.