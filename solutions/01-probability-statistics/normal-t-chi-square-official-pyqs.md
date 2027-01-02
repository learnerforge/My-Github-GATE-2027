# Day 9 — official GATE DA PYQ worked solution

## GATE 2026 DA, Session 8, Q53

- Type: MSQ; marks: 2.
- Topic: standard-normal squares, chi-square degrees of freedom and residual sum of squares.
- [Official IIT Guwahati master paper, Q53, page 35](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=35).
- [Official IIT Guwahati final key, page 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2).

The question gives independent X₁,…,Xₙ~N(0,1) and X̄=(1/n)ΣXᵢ.

### A. ΣXᵢ²~χ²ₙ

By definition, the sum of squares of n independent standard normal variables has chi-square distribution with n degrees of freedom. **A is correct.**

### B. Σ(Xᵢ−X̄)²~χ²ₙ₋₁

Let P=I−11ᵀ/n, the symmetric idempotent projection onto the subspace orthogonal to 1. Its rank is n−1. The residual sum is XᵀPX. For an isotropic standard multivariate normal vector, a projection quadratic form has chi-square distribution with degrees of freedom equal to the projection rank. Hence it is χ²ₙ₋₁. **B is correct.**

### C. X₁²+Xₙ² is exponential with mean 2

For n≥2, X₁ and Xₙ are independent standard normals. Their squared sum is χ²₂, whose density is (1/2)e^(−q/2), q>0. This is exponential with rate 1/2 and mean 2. **C is correct.**

### D. (√n X̄)²~χ²₂

Since X̄~N(0,1/n), √n X̄~N(0,1). Its square is χ²₁, not χ²₂. **D is incorrect.**

## Answer and verification

Correct options: **A, B and C**. The official IIT Guwahati final key lists Q53, Session 8, MSQ, DA, 2 marks: **A; B; C**. The option-by-option mathematical derivation independently matches the final key.

**Official answer-key cross-check: COMPLETE. No pending key cross-check for this mapped question.**