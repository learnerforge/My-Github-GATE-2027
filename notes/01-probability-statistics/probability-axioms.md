# Probability axioms, sample spaces and events
## 1. Language
An experiment has a sample space Ω containing all possible outcomes. An event A is a subset of Ω. The complement Aᶜ contains outcomes not in A.

## 2. Kolmogorov axioms
1. Non-negativity: P(A) ≥ 0.
2. Normalization: P(Ω)=1.
3. Countable additivity: for pairwise disjoint events A_i, P(∪A_i)=ΣP(A_i).
Consequences: P(∅)=0; P(Aᶜ)=1−P(A); if A⊆B then P(A)≤P(B).

## 3. Addition rule
P(A∪B)=P(A)+P(B)−P(A∩B). If A and B are mutually exclusive, intersection is empty and probabilities add.

## 4. Independence versus mutual exclusivity
Independent: P(A∩B)=P(A)P(B), equivalently P(A|B)=P(A) when P(B)>0.
Mutually exclusive: A∩B=∅. If both events have positive probability, they cannot be independent.

## 5. Worked example
Fair die: A={2,4,6}, B={4,5,6}. P(A)=1/2, P(B)=1/2, P(A∩B)=1/3. Thus P(A∪B)=1/2+1/2−1/3=2/3.

## 6. Set relationships
```mermaid
flowchart TD
 A[Sample space Ω] --> B[Events are subsets of Ω]
 B --> C[Union: A or B]
 B --> D[Intersection: A and B]
 B --> E[Complement: not A]
 C --> F[Addition rule subtracts overlap]
```

## 7. Self-check
<details><summary>If P(A)=0.4, what is P(Aᶜ)?</summary>0.6 by complement rule.</details>
<details><summary>If A and B are disjoint, what is P(A∩B)?</summary>0.</details>
<details><summary>Can two disjoint events each with positive probability be independent?</summary>No: P(A∩B)=0 but P(A)P(B)>0.</details>

## 8. Common traps
- “A or B” is inclusive unless stated otherwise.
- Independence is a probability relationship, not the same as disjointness.
- Conditional probability requires a positive-probability conditioning event.