# Conditional, joint and marginal probability — visual guide

## Select the target quantity

```mermaid
flowchart TD
    A[Read the probability question] --> B{What is requested?}
    B -->|Both events/variables together| C[Joint probability or joint PMF/PDF]
    B -->|One variable/event only| D[Marginal probability or marginal PMF/PDF]
    B -->|Given that another event/value is known| E[Conditional probability or conditional PMF/PDF]
    C --> F[Check joint total or integral equals 1]
    D --> G[Sum/integrate out the other variable]
    E --> H[Divide joint by conditioning marginal]
    H --> I{Denominator positive?}
    I -->|No| J[Ordinary conditional expression undefined]
    I -->|Yes| K[Normalise conditional distribution]
    F --> L[Check support and range]
    G --> L
    K --> L
```

## Two-branch total probability and Bayes reversal

```mermaid
flowchart TD
    P[Population] --> T[Condition T: P(T)]
    P --> NT[Condition not T: P(not T)]
    T --> S1[Observed S: P(S given T)]
    T --> NS1[Not S: P(not S given T)]
    NT --> S2[Observed S: P(S given not T)]
    NT --> NS2[Not S: P(not S given not T)]
    S1 --> J1[Joint branch P(T and S)]
    S2 --> J2[Joint branch P(not T and S)]
    J1 --> SUM[Add branches: P(S)]
    J2 --> SUM
    SUM --> POST[Bayes: P(T given S) = P(T and S) / P(S)]
```

**Reading rule:** multiply down each branch to obtain a joint probability; add mutually exclusive branches to obtain a marginal; divide the relevant joint branch by the observed marginal to reverse the condition.

## Continuous support reminder

For a joint density supported on 0<y<x<1, the valid integration limits are:

- Marginal of X: integrate y from 0 to x.
- Marginal of Y: integrate x from y to 1.
- Conditional density of Y given X=x: support is 0<y<x.

This is a triangular support, not the full unit square.
