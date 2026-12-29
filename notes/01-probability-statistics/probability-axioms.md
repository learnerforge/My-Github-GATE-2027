# Probability axioms, sample spaces and events — GATE DA

**Plan slot:** Day 2 — 29 December 2026  
**Official syllabus:** Section 1, Probability and Statistics — probability axioms, sample space and events.  
**Scope:** Probability models and event algebra. Conditional probability and Bayes' theorem remain separate topics.

## 1. Random experiment and sample space

A **random experiment** is a repeatable process whose outcome is not known with certainty before it is performed. An **outcome** is one possible result, denoted by \(\omega\). The **sample space** \(\Omega\) is the set of all possible outcomes. An **event** is a subset \(A\subseteq\Omega\); it occurs when the realised outcome belongs to A. A singleton \(\{\omega\}\) is an elementary event. The certain and impossible events are \(\Omega\) and \(\varnothing\).

A model must be exhaustive and use mutually exclusive elementary outcomes. For two ordered coin tosses, \(\Omega=\{HH,HT,TH,TT\}\); HT and TH are distinct outcomes.

## 2. Event algebra

| Operation | Set meaning | Interpretation |
|---|---|---|
| \(A\cup B\) | In A or B or both | At least one occurs |
| \(A\cap B\) | In both | Both occur |
| \(A^c=\Omega\setminus A\) | Not in A | A does not occur |
| \(A\setminus B=A\cap B^c\) | A but not B | A occurs, B does not |
| \(A\triangle B\) | Exactly one of A, B | Exclusive OR |

De Morgan's laws:
\[
(A\cup B)^c=A^c\cap B^c,\qquad
(A\cap B)^c=A^c\cup B^c.
\]
Events are **disjoint / mutually exclusive** when \(A\cap B=\varnothing\). This is a set relationship, not a statement that probabilities multiply.

## 3. Kolmogorov axioms

A probability measure P satisfies:

1. **Non-negativity:** \(P(A)\geq0\).
2. **Normalization:** \(P(\Omega)=1\).
3. **Countable additivity:** for pairwise disjoint \(A_1,A_2,\ldots\),
\[
P\left(\bigcup_{i=1}^{\infty}A_i\right)=\sum_{i=1}^{\infty}P(A_i).
\]

These axioms do not require equally likely outcomes.

### Derived rules and short derivations

**Empty event:** \(\Omega\) and \(\varnothing\) are disjoint, so
\[
1=P(\Omega\cup\varnothing)=P(\Omega)+P(\varnothing)
\Rightarrow P(\varnothing)=0.
\]

**Complement:** \(A\cup A^c=\Omega\) and the two events are disjoint:
\[
1=P(A)+P(A^c)\Rightarrow\boxed{P(A^c)=1-P(A)}.
\]

**Monotonicity:** if \(A\subseteq B\), then \(B=A\cup(B\setminus A)\) disjointly. Thus \(P(B)=P(A)+P(B\setminus A)\geq P(A)\).

**Difference:** \(A=(A\setminus B)\cup(A\cap B)\) disjointly, hence
\[
P(A\setminus B)=P(A)-P(A\cap B).
\]

**Addition / inclusion–exclusion:** split the union into disjoint pieces \(A\setminus B\), \(B\setminus A\), \(A\cap B\). Adding P(A) and P(B) counts the intersection twice, so
\[
\boxed{P(A\cup B)=P(A)+P(B)-P(A\cap B)}.
\]
For disjoint A and B, the intersection has probability zero and the probabilities add.

## 4. Equally likely finite sample spaces

If \(|\Omega|=N\) and all N elementary outcomes have probability \(1/N\), then
\[
\boxed{P(A)=\frac{|A|}{|\Omega|}}.
\]
Equal likelihood is an assumption; listing outcomes does not establish it. In a non-uniform finite model, sum the elementary probabilities: \(P(A)=\sum_{\omega\in A}P(\{\omega\})\).

## 5. Worked examples

**Example 1 — two fair tosses.** Let \(\Omega=\{HH,HT,TH,TT\}\). Let A = at least one head, B = two tails. Then A = {HH,HT,TH}, B = {TT}; therefore \(P(A)=3/4\), \(P(B)=1/4\), \(P(A\cap B)=0\), and \(P(A\cup B)=1\).

**Example 2 — overlap.** Roll a fair die. A = {2,4,6}, B = {4,5,6}. Then \(P(A)=3/6\), \(P(B)=3/6\), \(P(A\cap B)=2/6\). Hence \(P(A\cup B)=3/6+3/6-2/6=2/3\).

**Example 3 — complement counting.** Roll a fair die twice. The probability of no 6 is \((5/6)^2=25/36\), using independent rolls. Thus
\[
P(\text{at least one 6})=1-25/36=\boxed{11/36}.
\]
The independence assumption is essential to the product.

**Example 4 — non-uniform outcomes.** A spinner has red, blue and green probabilities 0.2, 0.5 and 0.3. Then \(P(\text{not blue})=0.2+0.3=0.5\), not 2/3.

## 6. Exam method and traps

1. Define the sample space and event before counting.
2. Check whether outcomes are ordered and equally likely.
3. Translate “at least one” into a complement when simpler.
4. Subtract the overlap once in an inclusive-OR question.
5. “A or B” normally includes the case where both occur.
6. Disjointness is not independence. If both events have positive probability, they cannot be disjoint and independent.
7. Check that every computed probability lies in [0,1].

## 7. Concept map

```mermaid
flowchart TD
 E[Random experiment] --> O[Sample space Ω]
 O --> A[Events are subsets of Ω]
 A --> U[Union: A or B]
 A --> I[Intersection: A and B]
 A --> C[Complement: not A]
 U --> X[Inclusion-exclusion]
 C --> R[Complement rule]
 O --> P[Probability measure]
 P --> K[Kolmogorov axioms]
 K --> D[Derived rules]
```

## 8. Original practice — not official PYQs

The following questions are newly authored; they are **not** copied from GATE papers.

1. A fair die is rolled. A={1,2,3,4}, B={3,4,5}. Find P(A union B).
2. If P(A)=0.62, find P(A complement).
3. P(A)=0.4, P(B)=0.35 and P(A intersection B)=0.15. Find P(A union B).
4. A biased coin has P(H)=0.7. For one toss, A=head and B=tail. Find P(A union B) and state whether they are disjoint.
5. A fair die is rolled twice. Find the probability neither result is 1.

**Answers:** 1) 5/6. 2) 0.38. 3) 0.60. 4) 1; yes. 5) 25/36.

## 9. Revision checklist

- [ ] Distinguish outcome, sample space and event.
- [ ] Write union, intersection, complement and difference.
- [ ] State the three Kolmogorov axioms.
- [ ] Derive complement and addition rules.
- [ ] State the equal-likelihood assumption before using favourable/total counting.
- [ ] Solve five problems without notes and record actual performance.

## Sources and scope

- Official GATE 2027 DA syllabus PDF (IIT Madras): https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf — Section 1.
- Official syllabus landing page: https://gate2027.iitm.ac.in/exam_papers_and_syllabus
- Daily-plan slot: `syllabus-and-status/DAILY-PLAN.md`, Day 2 (29 Dec 2026).
- Explanations and practice are original learning material, not official GATE publications.
