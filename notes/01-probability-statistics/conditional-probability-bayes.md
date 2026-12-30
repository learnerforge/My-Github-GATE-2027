# Conditional, joint and marginal probability — GATE DA

**Plan slot:** Day 3 — 30 December 2026  
**Official syllabus:** Section 1, Probability and Statistics — marginal, conditional and joint probability.  
**Prerequisite:** Probability axioms, sample spaces and events.  
**Scope boundary:** Bayes' theorem is included as a direct application of conditional probability; independence is treated in the next plan slot.

## 1. Three probability views

For events A and B:

- **Joint probability** P(A ∩ B): probability that both events occur.
- **Marginal probability** P(A): probability of A without conditioning on another event. It is obtained by summing/integrating out the other variable.
- **Conditional probability** P(A | B): probability of A after learning that B occurred.

For P(B)>0,

\[
P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad
P(A\cap B)=P(A\mid B)P(B).
\]

The condition is the denominator. Reversing A and B is generally invalid.

## 2. Discrete joint distributions

For discrete random variables X,Y, the joint PMF is

\[
p_{X,Y}(x,y)=P(X=x,Y=y).
\]

It must satisfy p(x,y)≥0 and Σ_xΣ_y p(x,y)=1.

**Marginal PMFs** are obtained by summing out the other variable:

\[
p_X(x)=\sum_y p_{X,Y}(x,y),\qquad
p_Y(y)=\sum_x p_{X,Y}(x,y).
\]

**Conditional PMF**, when p_Y(y)>0:

\[
p_{X\mid Y}(x\mid y)=\frac{p_{X,Y}(x,y)}{p_Y(y)}.
\]

The conditional probabilities across all x for a fixed y sum to 1.

### Table method

For a joint-probability table, row totals and column totals are marginals. Divide a joint cell by the relevant marginal to obtain a conditional probability. Always identify which variable is being conditioned on.

## 3. Continuous joint distributions

A joint PDF f_{X,Y}(x,y) is non-negative and integrates to 1 over its support.

\[
f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy,\quad
f_Y(y)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dx.
\]

Where f_Y(y)>0,

\[
f_{X\mid Y}(x\mid y)=\frac{f_{X,Y}(x,y)}{f_Y(y)}.
\]

For a region R, P((X,Y)∈R)=∬_R f_{X,Y}(x,y) dx dy. A PDF value is a density, not a point probability; for a continuous variable P(X=x)=0.

## 4. Product rule and chain rule

The two-variable product rule follows by rearranging the conditional definition:

\[
P(A\cap B)=P(A\mid B)P(B)=P(B\mid A)P(A).
\]

For events A_1,…,A_n, repeated application gives

\[
P(A_1\cap\cdots\cap A_n)
=P(A_1)P(A_2\mid A_1)\cdots
P(A_n\mid A_1\cap\cdots\cap A_{n-1}).
\]

Use the chain rule for sequential experiments; do not multiply unconditional probabilities unless independence has been established.

## 5. Law of total probability

Let B_1,…,B_k be a partition of the sample space: pairwise disjoint, exhaustive, and P(B_i)>0 for the conditional terms. Since A is split into disjoint pieces A∩B_i,

\[
A=\bigcup_{i=1}^k(A\cap B_i),\qquad
P(A)=\sum_{i=1}^kP(A\mid B_i)P(B_i).
\]

This is marginalization over the partition. In a joint table, it is the sum of the joint cells over all possible values of the hidden variable.

## 6. Bayes' theorem

For a partition B_1,…,B_k and evidence A with P(A)>0,

\[
P(B_j\mid A)=
\frac{P(A\mid B_j)P(B_j)}
{\sum_{i=1}^kP(A\mid B_i)P(B_i)}.
\]

**Derivation:** apply the product rule to the numerator, P(B_j∩A)=P(A|B_j)P(B_j), then substitute the total-probability expression for P(A) in the denominator.

Interpretation: posterior = likelihood × prior / evidence. A likelihood P(A|B_j) is not the posterior P(B_j|A).

## 7. Worked examples

### Example 1 — joint table, marginals and conditionals

Suppose the joint PMF is:

| | Y=0 | Y=1 | Marginal P(X=x) |
|---|---:|---:|---:|
| X=0 | 0.20 | 0.30 | 0.50 |
| X=1 | 0.10 | 0.40 | 0.50 |
| Marginal P(Y=y) | 0.30 | 0.70 | 1.00 |

Then P(X=1,Y=1)=0.40; P(X=1)=0.50; and

\[
P(X=1\mid Y=1)=0.40/0.70=4/7.
\]

Check: the joint cells sum to 1, and each conditional column sums to 1 after division by its column marginal.

### Example 2 — total probability and Bayes

A condition occurs in 30% of a population. A test is positive for 80% of affected people and for 10% of unaffected people. Let D denote disease and + denote positive.

\[
P(+)=0.8(0.3)+0.1(0.7)=0.31.
\]

\[
P(D\mid +)=\frac{0.8(0.3)}{0.31}
=\frac{0.24}{0.31}=\frac{24}{31}\approx0.7742.
\]

The positive predictive probability is about 77.42%, not the sensitivity 80%.

### Example 3 — continuous marginalization

Let f_{X,Y}(x,y)=2 on 0<y<x<1 and 0 otherwise. Check normalization:

\[
\int_0^1\int_0^x 2\,dy\,dx=\int_0^1 2x\,dx=1.
\]

For 0<x<1, f_X(x)=∫_0^x 2dy=2x. For 0<y<1, f_Y(y)=∫_y^1 2dx=2(1-y). Thus the marginals differ even though the same joint density generates both.

### Example 4 — conditional density

For the same joint density, when 0<y<1:

\[
f_{X\mid Y}(x\mid y)=\frac{2}{2(1-y)}
=\frac{1}{1-y},\quad y<x<1.
\]

Its integral over y<x<1 is 1. The support restriction is essential.

## 8. GATE method and common errors

1. Translate “both” to joint, “given” to conditional, and “overall” to marginal.
2. In a table, compute marginals before conditionals.
3. In a tree, multiply along a path and add mutually exclusive paths.
4. For Bayes, write the evidence denominator explicitly using total probability.
5. Check that a PMF sums to 1 or a PDF integrates to 1.
6. Continuous point probabilities are zero; integrate over intervals/regions.
7. Never assume independence from a table or wording unless stated or proved.
8. Check that every conditional denominator is positive.

## 9. Concept map

\`\`\`mermaid
flowchart TD
 J[Joint distribution] --> M[Marginalize: sum or integrate]
 J --> C[Condition: divide by marginal]
 M --> T[Total probability]
 C --> B[Bayes theorem]
 T --> B
 B --> P[Posterior probability]
\`\`\`

## 10. Original practice — not official PYQs

These five questions are newly authored for practice and are **not** copied from GATE papers.

1. A joint PMF has p(0,0)=0.1, p(0,1)=0.2, p(1,0)=0.3, p(1,1)=0.4. Find P(X=1), P(Y=1), and P(X=1|Y=1).
2. If P(A|B)=0.6 and P(B)=0.25, find P(A∩B).
3. A factory uses lines L1 and L2 for 60% and 40% of output. Defect rates are 2% and 5%. Find overall defect probability.
4. Using question 3, find P(L2|defective).
5. For f(x,y)=c on 0<y<x<1 and zero elsewhere, find c and f_X(x).

**Answers:** 1) 0.7, 0.6, 2/3. 2) 0.15. 3) 0.032. 4) 0.02/0.032=0.625. 5) c=2, f_X(x)=2x for 0<x<1.

## 11. Revision checklist

- [ ] Define joint, marginal and conditional probability.
- [ ] Derive the product rule and chain rule.
- [ ] Obtain both marginals from a joint PMF/PDF.
- [ ] Normalize a conditional PMF/PDF.
- [ ] State the partition assumptions for total probability.
- [ ] Derive and apply Bayes' theorem.
- [ ] Solve the five original questions without notes and record actual performance.

## Sources and scope

- Official GATE 2027 DA syllabus, IIT Madras, Section 1: https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf
- Official syllabus landing page: https://gate2027.iitm.ac.in/exam_papers_and_syllabus
- Daily plan: \`syllabus-and-status/DAILY-PLAN.md\`, Day 3 (30 Dec 2026).
- Explanations and practice are original learning material. Official PYQs are separately identified in the chapter-wise question index.
