# Conditional, joint and marginal probability — GATE DA notes

**Syllabus:** Section 1 — Probability and Statistics  
**Plan:** Day 3, 30 December 2026  
**Scope:** joint distributions, marginalisation, conditional probability, conditional PMF/PDF, product/chain rules and total probability. Bayes' theorem is used where it naturally reverses conditioning; its broader treatment follows on Day 4.

## 1. Start with the event structure

For events A and B:

- **Joint probability**: P(A ∩ B), the probability that both occur.
- **Marginal probability**: P(A) or P(B), obtained without conditioning on the other event.
- **Conditional probability**: P(A | B), the probability of A within the cases where B has occurred.

The defining equation is

P(A | B) = P(A ∩ B) / P(B), provided P(B) > 0.

Rearranging gives the multiplication rule:

P(A ∩ B) = P(A | B) P(B) = P(B | A) P(A).

Do not reverse the condition: P(A | B) and P(B | A) generally differ.

## 2. Two-event tables and marginalisation

A joint probability table stores the probability in each cell. Row and column sums are marginals. The sum of every cell must be 1.

For a discrete pair (X,Y):

p_X(x) = Σ_y p_{X,Y}(x,y), and p_Y(y) = Σ_x p_{X,Y}(x,y).

For a continuous pair with joint density f_{X,Y}:

f_X(x) = ∫_{−∞}^{∞} f_{X,Y}(x,y) dy,
f_Y(y) = ∫_{−∞}^{∞} f_{X,Y}(x,y) dx.

The integration limits must follow the joint support. Do not integrate over a rectangular region if the density is defined on a triangle or another restricted region.

## 3. Conditional distributions

### Discrete case

p_{X|Y}(x|y) = p_{X,Y}(x,y) / p_Y(y), when p_Y(y) > 0.

For each fixed y with positive marginal probability, sum over all x and check that the conditional PMF equals 1.

### Continuous case

f_{X|Y}(x|y) = f_{X,Y}(x,y) / f_Y(y), where f_Y(y) > 0.

For each admissible y, integrate over x and check that the conditional density equals 1. A conditional density is a density, not a point probability: for a continuous variable, P(X=x | Y=y)=0 in the usual non-degenerate case.

## 4. Total probability and conditioning partitions

If B_1,...,B_n are mutually exclusive and exhaustive, then

P(A) = Σ_i P(A | B_i) P(B_i).

For two cases B and B^c:

P(A) = P(A | B)P(B) + P(A | B^c)P(B^c).

This is the denominator construction behind Bayes' theorem:

P(B | A) = P(A | B)P(B) / P(A),

provided P(A)>0. Use the full total-probability denominator; omitting a false-positive or alternative case is a common error.

## 5. Chain rule

For events A_1,...,A_n with the required conditioning probabilities defined:

P(A_1 ∩ ... ∩ A_n)
= P(A_1)P(A_2|A_1)P(A_3|A_1∩A_2)... .

For three events, one valid ordering is

P(A∩B∩C) = P(A)P(B|A)P(C|A∩B).

The order can be changed, but every conditional term must be updated consistently.

## 6. Support, zero denominators and common traps

1. P(A|B) is undefined when P(B)=0. Do not divide by zero or assign an ordinary event conditional probability without further modelling.
2. A conditional density formula requires a positive marginal density at the conditioning value (or a suitable regular conditional distribution framework).
3. P(A|B) is not generally P(A∩B); multiply by P(B) to recover the joint probability.
4. Marginalisation means summing/integrating over the variable removed.
5. A joint table must be non-negative and sum to 1; a joint PDF must be non-negative and integrate to 1.
6. For a continuous pair, values on support boundaries may have probability zero; write the support and integration limits carefully.
7. Conditional probability is not automatically independence. Independence requires P(A|B)=P(A) when P(B)>0, equivalently P(A∩B)=P(A)P(B).

## 7. GATE solution workflow

1. Identify the target: joint, marginal or conditional.
2. Write the joint quantity or partition before substituting numbers.
3. If conditional, identify the denominator event/variable and verify it is positive.
4. If marginal, sum or integrate out the other variable over the correct support.
5. If a test/classification problem, list all mutually exclusive population classes and use total probability in the denominator.
6. Check that the result lies in [0,1], and verify normalisation of any conditional PMF/PDF.
7. Compare the final numerical value with the official final-key range, not an unofficial solution.

## 8. Original practice and worked solutions

The five original questions and full derivations are in [conditional-joint-marginal-worked-solutions.md](../../solutions/01-probability-statistics/conditional-joint-marginal-worked-solutions.md). They are original practice, not PYQs.

## 9. Source and scope boundary

The official GATE 2027 DA syllabus is the authority for topic scope. The complete preparation plan retains all seven DA sections and General Aptitude; this focused note covers only the Day 3 Probability and Statistics subtopic. See [official GATE 2027 syllabus page](https://gate2027.iitm.ac.in/exam_papers_and_syllabus) and [daily plan](../../syllabus-and-status/DAILY-PLAN.md).
