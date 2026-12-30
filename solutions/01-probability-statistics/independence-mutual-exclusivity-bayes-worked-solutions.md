# Independence, mutual exclusivity and Bayes — worked solutions

**Provenance rule:** Official questions are identified by exact year/session/question number and linked to the organising institute's master paper. The question statements are not reproduced. Newly authored exercises are labelled original practice and are not PYQs.

## Part A — Official GATE DA PYQs

### 1. GATE 2024 DA, Session 1, Q24 — conditional independence (1-mark MCQ)

**Official paper:** [IISc master paper, page 15](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DA24S1.pdf#page=15)  
**Official final key:** [IISc final answer key, page 1](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf#page=1) — option C.

The joint factorisation supplied in the official question is
\[
P(U,V,W,X,Y)=P(U)P(V)P(W\mid U,V)P(X\mid W)P(Y\mid W).
\]

**Step 1 — read the conditional factors.** Given W, the factors involving X and Y are P(X|W) and P(Y|W), with no U or V dependence in either factor.

**Step 2 — check X and Y given W.** Summing out U,V gives
\[
P(X,Y\mid W)=P(X\mid W)P(Y\mid W),
\]
so X ⟂ Y | W.

**Step 3 — check X and U given W.** The conditional factor for X depends only on W, so X ⟂ U | W. Similarly Y ⟂ V | W.

**Step 4 — inspect U and V given W.** Their posterior joint is proportional to
\[
P(U)P(V)P(W\mid U,V).
\]
The likelihood P(W|U,V) generally couples U and V. It does not factor into a function of U times a function of V. Thus U and V are not guaranteed conditionally independent given W.

**Answer:** the false statement is **C**, “U and V are conditionally independent given W”. This agrees with the official final key. The inference is also the collider/common-effect phenomenon: conditioning on W can induce dependence between its causes U and V.

**Edge-case note:** the factorisation establishes conditional independences implied by the model; it does not establish unconditional independence of every pair, nor does it guarantee a nonzero posterior for zero-probability conditioning values.

### 2. GATE 2025 DA, Session 5, Q31 — Bayes' theorem (1-mark NAT)

**Official paper:** [IIT Roorkee master paper, page 17](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=17)  
**Official final key:** [IIT Roorkee final answer key, page 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2) — 0.25 to 0.25.

Three boxes are selected with priors P(B₁)=1/2, P(B₂)=1/6, P(B₃)=1/3. Their white-ball likelihoods are respectively 1/3, 2/3 and 1/2.

**Step 1 — form prior × likelihood terms.**
\[
P(B_1\cap W)=\frac12\frac13=\frac16,
\quad P(B_2\cap W)=\frac16\frac23=\frac19,
\quad P(B_3\cap W)=\frac13\frac12=\frac16.
\]

**Step 2 — total probability of white.**
\[
P(W)=\frac16+\frac19+\frac16=\frac49.
\]

**Step 3 — reverse the conditioning.**
\[
P(B_2\mid W)=\frac{P(B_2\cap W)}{P(W)}
=\frac{1/9}{4/9}=\boxed{0.25}.
\]

**Independent check:** the three posterior probabilities are 3/8, 1/4 and 3/8; they sum to 1. The target value matches the official NAT range exactly.

### 3. GATE 2025 DA, Session 5, Q35 — Naive Bayes posterior and classification error (1-mark NAT)

**Official paper:** [IIT Roorkee master paper, page 18](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=18)  
**Official final key:** [IIT Roorkee final answer key, page 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2) — 0.39 to 0.41.

Given priors P(y₁)=1/3 and P(y₂)=2/3, and likelihoods P(x|y₁)=3/4 and P(x|y₂)=1/4:

**Step 1 — unnormalised posterior weights.**
\[
w_1=P(x\mid y_1)P(y_1)=\frac34\frac13=\frac14,
\]
\[
w_2=P(x\mid y_2)P(y_2)=\frac14\frac23=\frac16.
\]

**Step 2 — evidence.**
\[
P(x)=w_1+w_2=\frac14+\frac16=\frac5{12}.
\]

**Step 3 — posterior class probabilities.**
\[
P(y_1\mid x)=\frac{1/4}{5/12}=\frac35=0.6,
\quad P(y_2\mid x)=\frac{1/6}{5/12}=\frac25=0.4.
\]

**Step 4 — minimum conditional misclassification probability.** The Bayes classifier chooses the class with the larger posterior, y₁. Conditional on this x, its error probability is the posterior probability of the other class:
\[
P(\text{error}\mid x)=1-\max(0.6,0.4)=\boxed{0.40}.
\]

**Independent check:** posterior probabilities sum to 1; 0.40 lies inside the official range 0.39–0.41. This is a single-feature-vector posterior error, not an average error over all possible x.

## Part B — Original practice (not PYQs)

### 4. Independence versus mutual exclusivity

Let P(A)=0.3, P(B)=0.4 and P(A∩B)=0.12.

Independence test:
\[
P(A)P(B)=0.3(0.4)=0.12=P(A\cap B).
\]
Therefore A and B are independent. They are not mutually exclusive because their intersection has positive probability 0.12.

### 5. Disjoint events with positive probabilities

Let P(C)=0.2, P(D)=0.5 and C∩D=∅.

Then P(C∩D)=0, whereas P(C)P(D)=0.1. Hence they are mutually exclusive but not independent. This demonstrates why “cannot occur together” is not the same as “one does not affect the probability of the other”.

### 6. Three-hypothesis Bayes update

A factory has machines M₁,M₂,M₃ with production shares 0.5, 0.3, 0.2. Their defect rates are 0.01, 0.02, 0.05. Find P(M₃|defect).

\[
P(D)=0.5(0.01)+0.3(0.02)+0.2(0.05)
=0.005+0.006+0.010=0.021.
\]
\[
P(M_3\mid D)=\frac{0.2(0.05)}{0.021}
=\frac{0.010}{0.021}=\frac{10}{21}
\approx0.476190.
\]
Check: posterior contributions are 5/21, 2/7 and 10/21; they sum to 1.

### 7. Pairwise versus mutual independence

Let X,Y be independent fair bits and define Z=X XOR Y. Each pair among X,Y,Z is independent: every pair has four equally likely outcomes. But
\[
P(X=0,Y=0,Z=0)=\frac14
\]
while
\[
P(X=0)P(Y=0)P(Z=0)=\frac18.
\]
Therefore the three variables are pairwise independent but not mutually independent.

### 8. Zero-probability conditioning edge case

If P(B)=0, the ratio P(A∩B)/P(B) is 0/0 and ordinary event conditioning is undefined. Do not assign an arbitrary value or apply Bayes' theorem with a zero evidence denominator.

## Verification register

| Question | Official metadata | Independently derived result | Final-key cross-check |
|---|---|---:|---|
| GATE 2024 DA S1 Q24 | MCQ, 1 mark | C | Verified: C |
| GATE 2025 DA S5 Q31 | NAT, 1 mark | 0.25 | Verified: 0.25–0.25 |
| GATE 2025 DA S5 Q35 | NAT, 1 mark | 0.40 | Verified: 0.39–0.41 |

No key cross-check remains pending for these three mappings. No other question is claimed as a PYQ in this file.
