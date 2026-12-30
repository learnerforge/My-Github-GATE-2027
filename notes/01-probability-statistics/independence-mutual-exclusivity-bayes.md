# Independent events, mutual exclusivity and Bayes' theorem — GATE DA

**Plan slot:** Day 4 — 31 December 2026  
**Official syllabus:** Section 1, Probability and Statistics — independent and mutually exclusive events; marginal, conditional and joint probability; Bayes theorem.  
**Prerequisite:** [Conditional, joint and marginal probability](conditional-joint-marginal-probability.md).  
**Companion:** [Worked official PYQs and original practice](../../solutions/01-probability-statistics/independence-mutual-exclusivity-bayes-worked-solutions.md).

## 1. Two event relations that must not be confused

For events A and B:

- **Mutually exclusive (disjoint):** A ∩ B = ∅, hence P(A ∩ B) = 0.
- **Independent:** P(A ∩ B) = P(A)P(B). Equivalently, when P(B)>0, P(A|B)=P(A).

Mutual exclusivity says the events cannot occur together. Independence says learning that one occurred does not change the probability of the other.

If A and B are mutually exclusive and both have positive probability, they cannot be independent: 0 = P(A∩B) would have to equal P(A)P(B)>0. The only degenerate exception is when at least one event has probability zero.

### Diagnostic example

Roll a fair die. Let A={1,2} and B={3,4}. Then A∩B=∅, so they are mutually exclusive. But P(A)=P(B)=1/3 and P(A)P(B)=1/9 ≠ 0; they are not independent.

For a counterexample to mutual exclusivity, take A={1,2,3} and B={3,4,5}. They overlap at 3, so they are not mutually exclusive. Here P(A∩B)=1/6 while P(A)P(B)=1/4, so they are also not independent.

## 2. Independence tests

For P(A),P(B)>0, the following are equivalent:

\[
P(A\cap B)=P(A)P(B)
\]
\[
P(A\mid B)=P(A),\qquad P(B\mid A)=P(B).
\]

Complement identities follow:
\[
A\perp B \Rightarrow A^c\perp B,\quad A\perp B^c,\quad A^c\perp B^c.
\]
For example, P(A∩B^c)=P(A)-P(A∩B)=P(A)(1-P(B)).

**Do not infer independence from disjointness, zero correlation, or a symmetric-looking table.** Independence is a statement about the joint distribution. Pairwise independence of three events does not necessarily imply mutual (joint) independence.

## 3. Mutual independence of three events

A, B and C are mutually independent only if all seven required equalities hold:
\[
P(A\cap B)=P(A)P(B),\quad P(A\cap C)=P(A)P(C),\quad
P(B\cap C)=P(B)P(C),
\]
and
\[
P(A\cap B\cap C)=P(A)P(B)P(C).
\]
Checking only the three pairs establishes pairwise independence, not mutual independence.

## 4. Law of total probability

If B₁,…,Bₖ are pairwise disjoint, exhaustive, and form a partition of the sample space, then
\[
P(A)=\sum_{i=1}^{k}P(A\mid B_i)P(B_i).
\]
Each conditioning event used in an ordinary conditional probability must have positive probability. The partition condition prevents omitted or double-counted cases.

## 5. Bayes' theorem

For a partition B₁,…,Bₖ and evidence A with P(A)>0:
\[
P(B_j\mid A)=\frac{P(A\mid B_j)P(B_j)}
{\sum_{i=1}^{k}P(A\mid B_i)P(B_i)}.
\]

- Prior: P(Bⱼ), before observing A.
- Likelihood: P(A|Bⱼ), probability of the evidence under hypothesis Bⱼ.
- Evidence: P(A), the normalising denominator.
- Posterior: P(Bⱼ|A), updated probability after observing A.

A reliable workflow is: define hypotheses → check they form a partition → calculate prior × likelihood for every hypothesis → sum those joint terms → divide the target term by the evidence.

## 6. Bayesian-network conditional independence

A factorisation such as
\[
P(U,V,W,X,Y)=P(U)P(V)P(W\mid U,V)P(X\mid W)P(Y\mid W)
\]
encodes the graph U→W←V, W→X and W→Y. Given W, the factorisation separates X and Y from U and V; X and Y are conditionally independent given W. However, conditioning on the common effect W can make U and V dependent (collider explaining-away effect). Read the actual factorisation; do not assume all pairs are independent.

## 7. Edge cases and exam traps

1. If P(B)=0, P(A|B) is undefined under the elementary ratio definition.
2. If A and B are disjoint with positive probabilities, they are dependent.
3. Independence does not mean events have equal probabilities.
4. Bayes reverses conditioning; P(A|B) is generally not P(B|A).
5. The denominator in Bayes must include every hypothesis in the exhaustive partition.
6. A zero likelihood makes that hypothesis' posterior zero (provided total evidence probability is positive).
7. If P(A)=0, conditioning on A is undefined in the elementary discrete/event formulation.
8. For three or more events, pairwise independence is weaker than mutual independence.

## 8. Original quick checks — not PYQs

1. If P(A)=0.4, P(B)=0.5 and P(A∩B)=0.2, are A and B independent? Yes: 0.4×0.5=0.2.
2. If A and B are disjoint and P(A)=0.2, P(B)=0.3, are they independent? No: joint is 0, product is 0.06.
3. A disease prevalence is 0.02; sensitivity is 0.9 and false-positive rate is 0.05. Then P(D|+)=0.018/(0.018+0.049)=18/67≈0.268657.

## 9. Companion learning aids

- [Independence and Bayes decision diagrams](../../diagrams/independence-mutual-exclusivity-bayes.md)
- [Interactive self-assessment](../../interactive/independence-mutual-exclusivity-bayes-self-assessment.html)

The assessment includes a static answer-and-explanation fallback for browsers with JavaScript disabled.
