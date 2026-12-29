# Conditional, joint and marginal probability — worked solutions

**Question provenance rule:** Official PYQs below are identified by year and question number and linked to the organising institute's master paper. No question statement is reproduced. Original practice is labelled separately.

## Part A — Official GATE DA PYQs

### 1. GATE 2024 DA, Session 1, Q58 — reverse conditioning

- Official master paper: [IISc Bengaluru, DA24S1.pdf, p. 38](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DA24S1.pdf#page=38)
- Official final key: [DA Final Answer Key, p. 2](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DAFinalAnswerKey.pdf#page=2)
- Key metadata: Session 1, DA, NAT, 2 marks; accepted value 0.25.
- Topic mapping: total probability and Bayes' theorem.

Let T and S be the events named in the paper. The given information is P(T^c)=0.6, P(S|T)=0.3 and P(S|T^c)=0.6. The requested quantity is P(T|S).

**Step 1 — find the missing prior.**

P(T)=1−P(T^c)=1−0.6=0.4.

**Step 2 — compute the joint probability for the target branch.**

P(T∩S)=P(S|T)P(T)=0.3×0.4=0.12.

**Step 3 — compute the total probability of S using the partition {T,T^c}.**

P(S)=P(S|T)P(T)+P(S|T^c)P(T^c)

=0.3×0.4+0.6×0.6

=0.12+0.36=0.48.

**Step 4 — reverse the condition.**

P(T|S)=P(T∩S)/P(S)=0.12/0.48=0.25.

**Independent check:** the two joint branches contributing to S are 0.12 and 0.36; they sum to 0.48. The target branch is one quarter of that total.

**Official cross-check:** 0.25 lies exactly in the final-key range 0.25–0.25. Verified against the official final key.

**Trap:** P(S|T)=0.3 is not the requested P(T|S). Reversing the condition requires the base rates and the total-probability denominator.

### 2. GATE 2026 DA, Session 8, Q57 — diagnostic-test posterior probability

- Official master paper: [IIT Guwahati, DA.pdf, p. 37](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=37)
- Official final key: [DA answer key, p. 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2)
- Key metadata: Session 8, DA, NAT, 2 marks; accepted range 0.76–0.78.
- Topic mapping: joint probability, total probability and Bayes' theorem.

Let D denote disease and + denote a positive test.

Given:
P(+|D)=0.80,
P(−|D)=0.20,
P(+|D^c)=0.10,
P(−|D^c)=0.90,
P(D)=0.30.

**Step 1 — obtain the complement prior.**

P(D^c)=1−0.30=0.70.

**Step 2 — calculate the joint probability of disease and a positive test.**

P(D∩+)=P(+|D)P(D)=0.80×0.30=0.24.

**Step 3 — calculate the false-positive joint branch.**

P(D^c∩+)=P(+|D^c)P(D^c)=0.10×0.70=0.07.

**Step 4 — obtain the total probability of a positive result.**

P(+)=0.24+0.07=0.31.

**Step 5 — calculate the posterior probability.**

P(D|+)=0.24/0.31=24/31
=0.7741935483870968...

Rounded to two decimal places: **0.77**.

**Independent check:** posterior odds are 0.24:0.07, so the disease branch is larger than the false-positive branch; 0.774 is consistent with that ratio and lies in [0,1].

**Official cross-check:** 0.77 is within the final-key accepted range 0.76–0.78. Verified against the official final key.

**Trap:** sensitivity 0.80 is P(+|D), not P(D|+). The false-positive branch must be included in P(+).

## Part B — Original practice (not PYQs)

### Practice 1 — derive marginals and conditionals from a joint table

An original joint PMF is given:

| X \\ Y | 0 | 1 | Row marginal |
|---|---:|---:|---:|
| 0 | 0.10 | 0.20 | 0.30 |
| 1 | 0.30 | 0.40 | 0.70 |
| Column marginal | 0.40 | 0.60 | 1.00 |

Find P(X=1), P(Y=1), P(X=1,Y=1), P(X=1|Y=1) and P(Y=1|X=1).

**Solution.**

- P(X=1)=0.30+0.40=0.70 (sum across the X=1 row).
- P(Y=1)=0.20+0.40=0.60 (sum down the Y=1 column).
- P(X=1,Y=1)=0.40 (the relevant joint cell).
- P(X=1|Y=1)=0.40/0.60=2/3.
- P(Y=1|X=1)=0.40/0.70=4/7.

The conditionals differ, as expected. The four joint cells are non-negative and sum to 1.

### Practice 2 — inclusion-exclusion and independence

Suppose P(A)=0.5, P(B)=0.4 and P(A∩B)=0.2. Find P(A∪B), P(A|B), P(B|A), and determine whether A and B are independent or mutually exclusive.

**Solution.**

P(A∪B)=P(A)+P(B)−P(A∩B)=0.5+0.4−0.2=0.7.

P(A|B)=0.2/0.4=0.5; P(B|A)=0.2/0.5=0.4.

Independence check: P(A)P(B)=0.5×0.4=0.2=P(A∩B), so A and B are independent.

They are not mutually exclusive because P(A∩B)=0.2>0. Independence does not mean disjointness.

### Practice 3 — conditional PDF on triangular support

Let f_{X,Y}(x,y)=2 for 0<y<x<1 and 0 otherwise. Find f_X(x), f_Y(y), f_{Y|X}(y|x), and P(Y<X/2 | X=x) for 0<x<1.

**Solution.**

First check normalisation:

∫_0^1 ∫_0^x 2 dy dx = ∫_0^1 2x dx = 1.

Marginal of X:

f_X(x)=∫_0^x 2 dy=2x, 0<x<1.

Marginal of Y:

f_Y(y)=∫_y^1 2 dx=2(1−y), 0<y<1.

Conditional density:

f_{Y|X}(y|x)=2/(2x)=1/x, for 0<y<x and 0<x<1.

Normalisation check: ∫_0^x (1/x)dy=1.

Finally:

P(Y<X/2|X=x)=∫_0^{x/2}(1/x)dy=1/2.

The support restriction y<x is essential; using limits 0 to 1 for the conditional integral would be incorrect.

### Practice 4 — total probability with a three-way partition

A factory uses machines M1, M2 and M3 for 20%, 30% and 50% of production. Their defect probabilities are 1%, 2% and 4%, respectively. Find the overall defect probability and the probability that a defective item came from M3.

**Solution.**

The machine events form a mutually exclusive and exhaustive partition.

P(D)=0.20(0.01)+0.30(0.02)+0.50(0.04)

=0.002+0.006+0.020=0.028.

The M3-and-defective joint probability is 0.50×0.04=0.020.

P(M3|D)=0.020/0.028=20/28=5/7≈0.7142857.

Check: the three defective joint branches sum to 0.028. The posterior is between 0 and 1.

### Practice 5 — chain rule with sequential events

Three events A, B and C satisfy P(A)=0.6, P(B|A)=0.5 and P(C|A∩B)=0.2. Find P(A∩B∩C). State why multiplying P(A)P(B)P(C) is not justified by the supplied information.

**Solution.**

Apply the chain rule in the given order:

P(A∩B∩C)=P(A)P(B|A)P(C|A∩B)

=0.6×0.5×0.2=0.06.

The product P(A)P(B)P(C) would require independence (or other equivalent conditions); no unconditional P(B), P(C), or independence assumption is supplied.

## Audit and pending checks

- Both official PYQs above were checked against the organising institute's master paper and final answer key.
- No key cross-check is pending for these two questions.
- No 2025 question is claimed in this package; additional 2025 candidates remain outside this audit until their exact paper location and final-key metadata are checked.
- Original practice questions are authored here and are not official PYQs.
