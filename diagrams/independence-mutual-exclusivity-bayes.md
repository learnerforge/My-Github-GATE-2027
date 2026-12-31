# Independence, mutual exclusivity and Bayes — visual guide

## Distinguish disjointness from independence

```mermaid
flowchart TD
    A[Given events A and B] --> B{Is P(A intersection B) zero?}
    B -->|Yes| C[Mutually exclusive]
    B -->|No| D[Not mutually exclusive]
    C --> E{Are both P(A) and P(B) positive?}
    E -->|Yes| F[Not independent]
    E -->|No| G[Degenerate zero-probability case]
    D --> H{Does joint equal P(A) times P(B)?}
    H -->|Yes| I[Independent]
    H -->|No| J[Dependent]
```

## Bayes update workflow

```mermaid
flowchart TD
    A[Define hypotheses B1 to Bk] --> B{Disjoint and exhaustive partition?}
    B -->|No| C[Repair the hypothesis model]
    B -->|Yes| D[Record prior P(Bi)]
    D --> E[Compute likelihood P(Evidence given Bi)]
    E --> F[Multiply prior by likelihood]
    F --> G[Sum all joint weights to get P(Evidence)]
    G --> H{Evidence probability positive?}
    H -->|No| I[Posterior undefined]
    H -->|Yes| J[Divide target weight by evidence]
    J --> K[Posterior P(Bj given Evidence)]
    K --> L[Check all posterior probabilities sum to 1]
```

## Conditional-independence graph

```mermaid
flowchart LR
    U --> W
    V --> W
    W --> X
    W --> Y
    classDef collider fill:#fff3cd,stroke:#805b00,color:#222
    class W collider
```

In the factorisation P(U)P(V)P(W|U,V)P(X|W)P(Y|W), W is a common effect (collider) of U and V. Conditioning on W can induce dependence between U and V. X and Y are conditionally independent given W under the stated factorisation.

## Accessible text summary

- Mutually exclusive means the intersection probability is zero.
- Independent means the intersection probability equals the product of marginal probabilities.
- Positive-probability disjoint events cannot be independent.
- Bayes' theorem multiplies each hypothesis prior by its evidence likelihood and normalises by the sum of all such products.
- A Bayes denominator of zero makes the posterior undefined.
- Pairwise independence of three events does not guarantee mutual independence.

The flowcharts are supplementary; the text summary and worked solutions convey the same decisions without requiring Mermaid rendering.
