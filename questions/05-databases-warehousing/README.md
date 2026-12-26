# Database Management and Warehousing — PYQ mapping
| Year | Q | Topic | Locator | Status |
|---|---:|---|---|---|
| 2025 | 57 | Candidate keys and BCNF from functional dependencies | Paper p.31 | Paper reference checked; key verification pending |
| 2025 | 62 | Relational algebra division after natural join | Paper p.32 | Paper reference checked; key verification pending |

Official source: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf

## Original practice — not PYQs
1. For R(A,B,C) with A→B and B→C, identify a candidate key if A is the only attribute not functionally determined by another.
2. Write SQL to count employees per department.
3. What does a foreign-key constraint enforce?

Answers: 1) A. 2) SELECT department_id, COUNT(*) FROM employees GROUP BY department_id; 3) Referential integrity: non-null foreign-key values must match referenced key values (subject to constraint semantics).