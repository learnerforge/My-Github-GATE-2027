# Conditional probability, joint probability and Bayes' theorem
## 1. Conditional probability
For P(B)>0, P(A|B)=P(A∩B)/P(B). The condition B becomes the restricted sample space.

## 2. Product rule
P(A∩B)=P(A|B)P(B)=P(B|A)P(A). For a sequence, apply the chain rule.

## 3. Marginalization
If B1,…,Bk partition Ω, then P(A)=Σ_i P(A|B_i)P(B_i). This is the law of total probability.

## 4. Bayes' theorem
P(B_j|A)=P(A|B_j)P(B_j) / Σ_i P(A|B_i)P(B_i). Prior × likelihood, normalized by evidence.

## 5. Worked example
A disease prevalence is 1%. A test has sensitivity 90% and specificity 95%. Let D=positive disease, T+=positive test.
P(T+)=P(T+|D)P(D)+P(T+|Dᶜ)P(Dᶜ)=0.9(0.01)+0.05(0.99)=0.059.
P(D|T+)=0.009/0.059≈0.15254. A positive test gives about 15.25% posterior probability, not 90%.

## 6. Bayesian update
```mermaid
flowchart TD
 A[Prior probability] --> C[Multiply by likelihood]
 B[Observed evidence] --> C
 C --> D[Normalize across hypotheses]
 D --> E[Posterior probability]
```

## 7. Self-check
<details><summary>Q1. If P(A∩B)=0.12 and P(B)=0.3, find P(A|B).</summary>0.12/0.3=0.4.</details>
<details><summary>Q2. What is the denominator in Bayes' theorem?</summary>The total probability of the observed evidence, obtained by summing likelihood × prior over all hypotheses.</details>

## 8. Common traps
- In Bayes, do not confuse P(test positive | disease) with P(disease | test positive).
- The denominator must include every mutually exclusive and exhaustive hypothesis.
- Use a tree/table to keep conditional directions clear.