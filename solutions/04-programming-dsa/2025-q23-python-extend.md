# GATE DA 2025 — Q23 — Python list extend
**Source:** Official GATE 2025 DA paper, Q23, page 15: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
Given A=[1,2,3] and B=[4,5,6], the operation A.extend(B) appends each element of B to A, producing [1,2,3,4,5,6].
A.append(B) instead appends B as one nested list, producing [1,2,3,[4,5,6]].
**Answer:** A — A.extend(B).
Verification: behaviour follows Python list API; final-key comparison pending.