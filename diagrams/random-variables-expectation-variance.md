# Random variables, PMFs, expectation and variance — concept diagrams

These diagrams support the Day 5 notes. Each has a plain-text equivalent so the reasoning remains available in Markdown viewers that do not render Mermaid.

## 1. PMF to expectation and variance

```mermaid
flowchart TD
    A[Define discrete random variable X] --> B[List support S_X]
    B --> C[Assign p_X(x) for each x]
    C --> D{All p_X(x) >= 0 and sum p_X(x) = 1?}
    D -- No --> E[Correct support or normalising constant]
    E --> C
    D -- Yes --> F[Compute E[X] = sum x p_X(x)]
    F --> G[Compute E[X^2] = sum x^2 p_X(x)]
    G --> H[Var(X) = E[X^2] - E[X]^2]
    H --> I[Check variance >= 0]
```

**Text fallback:** list the support, assign non-negative probabilities, verify that they sum to one, calculate the first and second moments, and subtract the square of the mean from the second moment. A negative variance indicates an arithmetic or modelling error.

## 2. Conditional expectation and total variance

```mermaid
flowchart TD
    A[Partition outcomes by Y] --> B[For each y, find E[X | Y=y]]
    A --> C[For each y, find Var(X | Y=y)]
    B --> D[Weight conditional means by P(Y=y)]
    D --> E[E[X] = E[E[X | Y]]]
    C --> F[Weight conditional variances]
    D --> G[Find variance of conditional means]
    F --> H[Var(X) = E[Var(X | Y)] + Var(E[X | Y])]
    G --> H
```

**Text fallback:** the unconditional mean is the probability-weighted average of conditional means. Total variance is the average within-group variance plus the variance between group means.

## 3. Which variance identity applies?

```mermaid
flowchart TD
    A[Need Var(aX+b) or Var(X+Y)?] --> B{Affine transform aX+b?}
    B -- Yes --> C[Var(aX+b) = a^2 Var(X)]
    B -- No --> D{Sum X+Y?}
    D -- Yes --> E[Var(X+Y) = Var(X)+Var(Y)+2Cov(X,Y)]
    E --> F{Are X and Y independent?}
    F -- Yes --> G[Cov(X,Y)=0; variances add]
    F -- No --> H[Retain covariance term]
    D -- No --> I[Return to definition E[(X-E[X])^2]]
```

**Text fallback:** for an affine transformation, square the scale factor and ignore the constant shift. For a sum, include twice the covariance. Independence is sufficient to remove the covariance term; uncorrelatedness alone does not generally imply independence.

## Assumption and edge-case checklist

- Expectation identities require the relevant expectations to exist (integrability).
- A PMF is summed over its complete support; a PDF is integrated.
- A continuous density value is not a point probability.
- \\(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\\); the sign of (a) does not make variance negative.
- (E[X+Y]=E[X]+E[Y]) does not require independence.
- (E[XY]=E[X]E[Y]) does require independence (or another sufficient condition).
- Conditional formulas must use the probabilities of the conditioning groups.
