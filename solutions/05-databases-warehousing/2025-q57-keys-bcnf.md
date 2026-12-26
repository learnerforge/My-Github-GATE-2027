# GATE DA 2025 — Q57 — Candidate keys and BCNF
**Source:** Official GATE 2025 DA paper, Q57, page 31: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
**Topic:** Attribute closure, candidate keys and BCNF.

Relation R(A,B,C,D,E,F,G), dependencies A→BCEF, E→DG, BC→A.
Closure A⁺: A gives B,C,E,F; E gives D,G. Hence A⁺=ABCDEFG and A is a candidate key.
Closure (BC)⁺: BC→A, then A→BCEF, and E→DG. Hence (BC)⁺=ABCDEFG. Neither B nor C alone is a superkey, so BC is a candidate key.
E⁺=EDG, not all attributes, so E is not a superkey. Since E→DG is a nontrivial dependency with a determinant that is not a superkey, the relation violates BCNF.

**Correct statements:** B and D.

**Verification status:** Independently derived; compare with official final key before marking key-verified.