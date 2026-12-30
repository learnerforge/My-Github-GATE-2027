# Conditional, joint and marginal probability — official GATE DA PYQ solutions

**Audit date:** 30 December 2026  
**Scope:** Two official DA questions verified directly against the organising institutes' master papers and final answer keys. This file gives original reasoning, not reproduced question statements. Consult the linked official paper for the exact wording and figures.

## 1. GATE 2024 DA — Session 1, Q64

- **Type:** NAT
- **Marks:** 2
- **Official paper:** [IISc Bengaluru master DA paper, printed page 41](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DA24S1.pdf#page=41)
- **Official final key:** [GATE 2024 DA final answer key, page 2](https://gate2026.iitg.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=2)
- **Accepted value:** 0.125

**Topic mapping:** A Bayesian-network joint assignment probability. The problem supplies a network and conditional probability tables, then asks for the probability of a particular joint assignment.

**Method:** Apply the Bayesian-network factorization. For a directed acyclic graph with parent set Pa(X_i),

\[
P(x_1,\ldots,x_n)=\prod_{i=1}^n P(x_i\mid Pa(X_i)).
\]

Read the parent configuration for each node from the specified assignment, select the corresponding CPT entry, and multiply all selected factors. Do not multiply marginal probabilities unless the graph and factorization justify it.

**Verification:** The official master paper locates the question as Q64. The official final key records Session 1, NAT, 2 marks, and 0.125. The derivation above describes the applicable factorization; the official CPT values and exact assignment are in the linked paper.

## 2. GATE 2026 DA — Session 8, Q57

- **Type:** NAT
- **Marks:** 2
- **Official paper:** [IIT Guwahati master DA paper, printed page 37](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=37)
- **Official final key:** [GATE 2026 DA final answer key, page 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2)
- **Accepted range:** 0.76–0.78

**Topic mapping:** Total probability and Bayes' theorem for a diagnostic test.

Let D be the event that the person has the disease and + the event that the test is positive. The given rates are

\[
P(D)=0.30,\quad P(D^c)=0.70,
\]
\[
P(+\mid D)=0.80,\quad P(+\mid D^c)=0.10.
\]

First compute the marginal probability of a positive result using the law of total probability:

\[
P(+)=P(+\mid D)P(D)+P(+\mid D^c)P(D^c)
\]
\[
=0.80(0.30)+0.10(0.70)=0.24+0.07=0.31.
\]

Then apply Bayes' theorem:

\[
P(D\mid +)=\frac{P(+\mid D)P(D)}{P(+)}
=\frac{0.24}{0.31}=\frac{24}{31}
\approx0.7741935.
\]

Rounded to two decimal places, the value is 0.77, which lies in the official accepted range 0.76–0.78.

**Verification:** The official master paper locates this as Q57. The official final key lists Session 8, NAT, 2 marks and accepted range 0.76–0.78.

## 3. Exam takeaways

1. A Bayesian-network joint probability is a product of local conditional probabilities, one factor per node.
2. For a diagnostic-test question, compute the evidence probability before the posterior.
3. Sensitivity P(+|D) is not the posterior P(D|+).
4. Use the official final key for accepted NAT range; do not invent precision beyond that range.

## Provenance

- GATE 2024 paper: IISc Bengaluru official master paper, https://gate2024.iisc.ac.in/wp-content/uploads/2024/DA24S1.pdf
- GATE 2024 final key: official GATE archive, https://gate2026.iitg.ac.in/doc/download/2024/DAFinalAnswerKey.pdf
- GATE 2026 paper: IIT Guwahati official master paper, https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf
- GATE 2026 final key: IIT Guwahati official final answer key, https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf
- GATE 2027 scope: IIT Madras official DA syllabus, Section 1, https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf

No third-party question bank was used to establish the PYQ identifiers or metadata.
