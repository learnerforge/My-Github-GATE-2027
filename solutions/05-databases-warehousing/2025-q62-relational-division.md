# GATE DA 2025 — Q62 — Relational division
**Source:** Official GATE 2025 DA paper, Q62, page 32: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
**Topic:** Natural join, projection and relational division.

After joining Loan and Borrower, the relation contains (branch_name, customer_name) pairs. Dividing by the projection of all branch names returns customers who have a loan in every branch represented in Loan.
The four branches are Banjara Hills, Kondapur, SR Nagar and Balanagar. Karteek has loans in L11 (Banjara Hills), L14 (Kondapur), L22 (SR Nagar) and L23 (Balanagar). No other customer appears in all four branches.

**Answer:** 1 tuple (Karteek).

**Verification status:** Independently checked against the tabular data in the official paper; compare with official final key before marking key-verified.