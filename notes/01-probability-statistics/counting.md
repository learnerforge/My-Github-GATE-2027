# Counting: permutations and combinations
## 1. Core idea
Counting determines how many outcomes satisfy a construction rule. Multiplication counts sequential choices; addition counts disjoint alternatives.

## 2. Fundamental rules
- Product rule: if step 1 has m choices and each leads to n choices at step 2, total ordered outcomes = mn.
- Sum rule: for mutually exclusive alternatives with m and n possibilities, total = m+n.
- Factorial: n! = n(n−1)…2·1; by convention 0! = 1.

## 3. Permutations
An ordered selection of r distinct objects from n: P(n,r)=n!/(n−r)!. Order matters.
With repetition allowed for r positions and n choices per position: n^r.
Arrangements of n objects with repeated groups n1,n2,…: n!/(n1! n2! …).

## 4. Combinations
An unordered selection of r objects from n: C(n,r)=n!/[r!(n−r)!]. Order does not matter.
Identity: C(n,r)=C(n,n−r); Pascal identity C(n,r)=C(n−1,r)+C(n−1,r−1).

## 5. Worked examples
Example A: Arrange 3 of 5 distinct books: P(5,3)=5×4×3=60.
Example B: Select 3 of 5 books: C(5,3)=5!/(3!2!)=10.
Example C: Number of 4-digit strings from digits 0–9 with repetition: 10^4=10000. If the first digit cannot be zero: 9×10^3=9000.

## 6. Decision flow
```mermaid
flowchart TD
 A[Counting problem] --> B{Does order matter?}
 B -->|Yes| C{Repetition allowed?}
 C -->|Yes| D[n^r]
 C -->|No| E[n!/(n-r)!]
 B -->|No| F{Repetition allowed?}
 F -->|No| G[ nCr ]
 F -->|Yes| H[Multiset / stars and bars model]
```

## 7. Common traps
- Selection is usually a combination; ranking/arrangement is a permutation.
- Check whether leading zero is allowed.
- “At least one” is often easier by complement.
- Identical objects require division by repeated factorials.

## 8. Self-check
<details><summary>Q1. Select 2 people from 6. How many groups?</summary>15, because C(6,2)=6×5/2.</details>
<details><summary>Q2. Arrange 2 distinct people in 6 ordered seats?</summary>30, because P(6,2)=6×5.</details>
<details><summary>Q3. Four-character strings from 3 symbols, repetition allowed?</summary>3^4=81.</details>

## 9. Revision card
Permutation: order matters. Combination: order does not. Product rule: sequential choices. Sum rule: disjoint alternatives.