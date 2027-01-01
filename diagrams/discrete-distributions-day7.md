# Bernoulli, binomial and discrete uniform — visual explanations

## 1. Identify the discrete model

```mermaid
flowchart TD
 A[Define the random variable] --> B{What does it count?}
 B -->|One binary outcome| C[Bernoulli p]
 B -->|Successes across fixed trials| D{Fixed n, constant p, independent?}
 D -->|Yes| E[Binomial n,p]
 D -->|No| F[Do not use standard binomial]
 B -->|Equally likely integer value| G[Discrete uniform]
 E --> H[Mean np; variance np(1-p)]
 C --> I[Mean p; variance p(1-p)]
 G --> J[For m consecutive values: mean midpoint; variance (m²-1)/12]
```

**Plain-text fallback:** one binary trial maps to Bernoulli. A count of successes maps to binomial only when the number of trials is fixed, the success probability is constant, and trials are independent. Equally likely integer outcomes map to a discrete uniform model.

## 2. Why the binomial PMF has a combination factor

```mermaid
flowchart TD
 A[Choose exactly k successes among n trials] --> B[One fixed pattern]
 B --> C[Pattern probability p^k (1-p)^(n-k)]
 A --> D[Number of distinct patterns]
 D --> E[Binomial coefficient n choose k]
 C --> F[Multiply disjoint equal-probability patterns]
 E --> F
 F --> G[P(X=k) = C(n,k) p^k (1-p)^(n-k)]
 G --> H[Sum over k=0,...,n]
 H --> I[(p + 1-p)^n = 1]
```

**Plain-text fallback:** each particular pattern with k successes has probability p^k(1-p)^(n-k). There are n-choose-k such patterns. They are mutually exclusive, so multiply the pattern probability by the number of patterns. Summing across all k gives 1 by the binomial theorem.

## 3. Expectation and variance by indicator variables

```mermaid
flowchart TD
 A[Define I_i = 1 if trial i succeeds, else 0] --> B[Each I_i is Bernoulli p]
 B --> C[X = I_1 + ... + I_n]
 C --> D[Linearity: E[X] = sum E[I_i] = np]
 C --> E[Variance of sum]
 E --> F[Sum of individual variances]
 E --> G[Add twice every pair covariance]
 G --> H[Independence makes each covariance zero]
 F --> I[Var(X) = np(1-p)]
 H --> I
```

**Plain-text fallback:** represent the count as a sum of Bernoulli indicators. Linearity gives mean np. Variance of a sum includes each individual variance and twice the pairwise covariances. Under independent trials the covariance terms vanish, leaving np(1-p).

## Quick formula reference

| Distribution | PMF | Mean | Variance |
|---|---|---:|---:|
| Bernoulli(p) | p^x(1-p)^(1-x), x=0,1 | p | p(1-p) |
| Binomial(n,p) | C(n,k)p^k(1-p)^(n-k) | np | np(1-p) |
| Discrete uniform on 1,…,m | 1/m | (m+1)/2 | (m²-1)/12 |

## Accessibility notes

- Every diagram is followed by a text-only explanation containing the same decision logic.
- Tables provide a non-graphical formula comparison.
- No colour is required to interpret the diagrams.
