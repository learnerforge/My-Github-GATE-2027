# GATE DA 2025 — Q21 — Exponential distribution
**Source:** Official GATE 2025 DA paper, Q21, page 14: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
**Topic:** Exponential distribution; parameter from survival probability.

Question summary: X is exponential with mean 1/λ and P(X≥2)=0.25. Find λ.

## Solution
For X~Exponential(λ), the survival function is P(X≥x)=e^(−λx), x≥0.
At x=2: e^(−2λ)=0.25=1/4.
Take natural logarithms: −2λ=ln(1/4)=−ln 4.
Therefore λ=(ln 4)/2=ln 2.

**Answer:** ln 2 (option A).

## Check
λ>0, so the survival probability decreases with x. Substituting λ=ln 2 gives e^(−2ln2)=e^(ln(1/4))=1/4.

**Verification status:** Independently derived from the question statement; compare against the official final answer key before marking key-verified.