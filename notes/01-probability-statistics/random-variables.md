# Random variables, PMF, expectation and variance
## 1. Random variable
A random variable X maps each outcome in Ω to a real number. Its distribution describes probabilities assigned to values or ranges.

## 2. Discrete PMF
p_X(x)=P(X=x), with p_X(x)≥0 and Σ_x p_X(x)=1.
CDF: F_X(x)=P(X≤x). For discrete X, the jump at x equals P(X=x).

## 3. Expectation
E[X]=Σ_x x p_X(x). For a function g, E[g(X)]=Σ_x g(x)p_X(x). Linearity: E[aX+bY+c]=aE[X]+bE[Y]+c, without requiring independence.

## 4. Variance
Var(X)=E[(X−μ)^2]=E[X²]−(E[X])². Var(aX+b)=a²Var(X).
Cov(X,Y)=E[(X−E[X])(Y−E[Y])]=E[XY]−E[X]E[Y].

## 5. Conditional expectation
E[X|Y] is a random variable/function of Y. Law of total expectation: E[X]=E[E[X|Y]].
Law of total variance: Var(X)=E[Var(X|Y)]+Var(E[X|Y]).

## 6. Worked example
Let X take 0,1,2 with probabilities 0.2,0.5,0.3. E[X]=0(0.2)+1(0.5)+2(0.3)=1.1.
E[X²]=0+0.5+1.2=1.7. Var(X)=1.7−1.1²=0.49.

## 7. CDF intuition
```mermaid
flowchart LR
 A[PMF / PDF] --> B[Accumulate probability up to x]
 B --> C[CDF F(x)=P(X≤x)]
 C --> D[Interval probability from CDF differences]
```

## 8. Self-check
<details><summary>For the example above, find P(X≥1).</summary>0.5+0.3=0.8.</details>
<details><summary>If Var(X)=3, find Var(2X+5).</summary>4×3=12.</details>

## 9. Common traps
- E[X²] is not generally equal to E[X]².
- Variance is always nonnegative.
- Linearity of expectation does not need independence; product factorization generally does.