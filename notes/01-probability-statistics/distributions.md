# Probability distributions: discrete and continuous
## 1. Discrete distributions
Bernoulli(p): X∈{0,1}; P(X=1)=p; E[X]=p; Var(X)=p(1−p).
Binomial(n,p): count of successes in n independent Bernoulli trials; P(X=k)=C(n,k)p^k(1−p)^(n−k); mean np; variance np(1−p).
Poisson(λ): count in a fixed interval under a constant-rate independent-event model; P(X=k)=e^(−λ)λ^k/k!; mean=variance=λ.
Discrete uniform over {1,…,n}: each value has probability 1/n.

## 2. Continuous distributions
A PDF f(x) is nonnegative and integrates to 1; P(a≤X≤b)=∫_a^b f(x)dx. For continuous X, P(X=x)=0.
Uniform(a,b): f(x)=1/(b−a) on [a,b]; mean=(a+b)/2; variance=(b−a)^2/12.
Exponential(λ): f(x)=λe^(−λx), x≥0; mean=1/λ; variance=1/λ²; memoryless property.
Normal(μ,σ²): bell-shaped; standardization Z=(X−μ)/σ gives N(0,1).
t distribution: arises in mean inference with estimated variance under normality; heavier tails than standard normal.
Chi-square(k): sum of squares of k independent standard normal variables; support x≥0.

## 3. CDF and conditional PDF
F_X(x)=P(X≤x). For continuous X, F_X(x)=∫_{−∞}^x f_X(t)dt and f_X(x)=F'_X(x) where differentiable.
Conditional density: f_{X|Y}(x|y)=f_{X,Y}(x,y)/f_Y(y), when f_Y(y)>0.

## 4. Distribution selection map
```mermaid
flowchart TD
 A[Model the random quantity] --> B{Count or measure?}
 B -->|Count| C{Fixed n independent trials?}
 C -->|Yes| D[Binomial]
 C -->|Rare events per interval| E[Poisson]
 B -->|Measure| F{Constant density on interval?}
 F -->|Yes| G[Uniform]
 F -->|Waiting time with memoryless property| H[Exponential]
 F -->|Continuous symmetric noise / CLT model| I[Normal]
```

## 5. Self-check
<details><summary>Bernoulli p=0.2: variance?</summary>0.2×0.8=0.16.</details>
<details><summary>Binomial n=10,p=0.3: mean and variance?</summary>Mean 3; variance 2.1.</details>
<details><summary>For X~N(μ,σ²), what is the standard score?</summary>Z=(X−μ)/σ.</details>

## 6. Common traps
- Poisson parameter λ is both mean and variance.
- Normal standardization divides by σ, not variance σ².
- A PDF value is not itself a point probability.
