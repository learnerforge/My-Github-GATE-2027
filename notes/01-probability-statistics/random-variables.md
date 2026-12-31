# Random variables, PMFs, expectation and variance — GATE DA

**Daily-plan topic:** Day 5 — 1 January 2027
**Official syllabus:** Probability and Statistics — random variables, discrete random variables and probability mass functions. Expectation and variance are core calculations used throughout the listed probability topics.

## 1. Random variable and support

A random variable (RV) is a measurable function (X:\Omega\to\mathbb R) that assigns a real number to every outcome of an experiment. The **support** is the set of values that can occur with positive probability (for a discrete RV).

- A **discrete RV** takes values in a finite or countably infinite set.
- A **continuous RV** is described by a density; a single point has probability zero.
- A **mixed RV** can have both point masses and a continuous part.

The distribution of (X) specifies probabilities of events involving (X). Do not confuse the random variable (the mapping) with a realised value (x).

## 2. Probability mass function (PMF)

For a discrete RV,
\[
p_X(x)=P(X=x).
\]
A valid PMF satisfies:
\[
p_X(x)\geq 0,\qquad \sum_{x\in S_X}p_X(x)=1.
\]
For any set (A\subseteq S_X),
\[
P(X\in A)=\sum_{x\in A}p_X(x).
\]

**Finding an unknown constant.** If (p_X(x)=c g(x)) on a finite support, use
\[
c\sum_{x\in S_X}g(x)=1.
\]
Check non-negativity after solving for (c).

### Worked example 1 — normalising a PMF

Suppose (P(X=x)=c(x+1)), for (x=0,1,2). Then
\[
c(1+2+3)=1\Rightarrow c=\frac16.
\]
Thus the probabilities are (1/6,1/3,1/2). They are non-negative and sum to one.

## 3. Cumulative distribution function

For any RV,
\[
F_X(x)=P(X\leq x).
\]
Properties: (F_X) is non-decreasing, right-continuous, and has limits 0 and 1 at negative and positive infinity. For a discrete RV, the jump at (x) is
\[
P(X=x)=F_X(x)-F_X(x^-).
\]
For (a<b), (P(a<X\leq b)=F_X(b)-F_X(a)). Endpoint conventions matter when there is a point mass.

## 4. Expectation

For a discrete RV with finite expected absolute value,
\[
E[X]=\sum_x x p_X(x).
\]
More generally, the **law of the unconscious statistician (LOTUS)** gives
\[
E[g(X)]=\sum_x g(x)p_X(x),
\]
so one need not first derive the PMF of (g(X)).

For a continuous RV with density (f_X), replace the sum by
\[
E[g(X)]=\int_{-\infty}^{\infty}g(x)f_X(x)\,dx,
\]
when the integral exists.

### Linearity of expectation

\[
E[aX+bY+c]=aE[X]+bE[Y]+c.
\]
This identity does **not** require independence. It requires the relevant expectations to exist.

### Worked example 2 — expectation and a function

Let (X\in\{0,1,2\}) with probabilities (0.2,0.5,0.3). Then
\[
E[X]=0(0.2)+1(0.5)+2(0.3)=1.1.
\]
Also
\[
E[X^2]=0+1(0.5)+4(0.3)=1.7.
\]
For (g(X)=2X+1), LOTUS gives (E[g(X)]=2(1.1)+1=3.2).

## 5. Variance and standard deviation

Variance measures the mean squared deviation from the mean:
\[
\operatorname{Var}(X)=E[(X-\mu)^2],\qquad \mu=E[X].
\]
Expanding the square,
\[
\begin{aligned}
\operatorname{Var}(X)
&=E[X^2-2\mu X+\mu^2]\\
&=E[X^2]-2\mu E[X]+\mu^2\\
&=E[X^2]-\mu^2.
\end{aligned}
\]
Therefore
\[
\boxed{\operatorname{Var}(X)=E[X^2]-(E[X])^2},\qquad
\sigma_X=\sqrt{\operatorname{Var}(X)}.
\]
Variance is non-negative and has squared units; standard deviation has the original units.

For the example above,
\[
\operatorname{Var}(X)=1.7-(1.1)^2=0.49,\quad \sigma_X=0.7.
\]

### Affine transformation

\[
E[aX+b]=aE[X]+b,\qquad
\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X).
\]
A constant shift changes the mean but not variance. Multiplication by (a) scales variance by (a^2), not (a).

## 6. Covariance and variance of sums

\[
\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]
=E[XY]-E[X]E[Y].
\]
Expanding the square of a sum yields
\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)
+2\operatorname{Cov}(X,Y).
\]
For independent (X,Y), covariance is zero, hence variances add. Zero covariance alone does not generally imply independence.

For (S=\sum_{i=1}^n X_i),
\[
\operatorname{Var}(S)=\sum_i\operatorname{Var}(X_i)
+2\sum_{i<j}\operatorname{Cov}(X_i,X_j).
\]
If the variables are pairwise uncorrelated, the covariance terms vanish. Independence is a sufficient, stronger condition.

## 7. Conditional expectation and variance

For discrete (Y),
\[
E[X\mid Y=y]=\sum_x xP(X=x\mid Y=y).
\]
The conditional expectation (E[X\mid Y]) is itself a random variable. Two high-value identities are:
\[
E[X]=E[E[X\mid Y]]
\]
and
\[
\operatorname{Var}(X)=E[\operatorname{Var}(X\mid Y)]
+\operatorname{Var}(E[X\mid Y]).
\]
The second is the **law of total variance**: average within-group variance plus variance between conditional means.

### Worked example 3 — total variance

Let (Y) select one of two groups with equal probability. Given (Y=0), let (X) have mean 1 and variance 4; given (Y=1), let (X) have mean 3 and variance 4.
\[
E[X]=\tfrac12(1)+\tfrac12(3)=2.
\]
\[
E[\operatorname{Var}(X\mid Y)]=4,
\quad \operatorname{Var}(E[X\mid Y])
=\tfrac12(1-2)^2+\tfrac12(3-2)^2=1.
\]
Thus (\operatorname{Var}(X)=4+1=5).

## 8. A short PMF-to-moments workflow

1. List the support and probabilities.
2. Check (p(x)\geq0) and (\sum p(x)=1).
3. Compute (E[X]=\sum xp(x)).
4. Compute (E[X^2]=\sum x^2p(x)).
5. Use (\operatorname{Var}(X)=E[X^2]-E[X]^2).
6. Apply affine, covariance or conditional identities only after checking their assumptions.

## 9. Original practice — not official PYQs

These questions were authored for revision and are **not** previous-year GATE questions.

1. (P(X=x)=c(2x+1)), (x=0,1,2). Find (c), (E[X]) and (\operatorname{Var}(X)).
2. A fair die is rolled once and (X) is the face value. Find (E[X]), (E[X^2]) and (\operatorname{Var}(X)).
3. If (E[X]=3) and (\operatorname{Var}(X)=5), find the mean and variance of (W=-2X+7).
4. (E[X]=2), (E[Y]=4), (\operatorname{Var}(X)=3), (\operatorname{Var}(Y)=6), and (\operatorname{Cov}(X,Y)=-1). Find (\operatorname{Var}(X+Y)).
5. Given (E[X\mid Y=0]=1), (E[X\mid Y=1]=5), and (P(Y=0)=P(Y=1)=1/2), find (E[X]).

**Answers:** 1. (c=1/9), (E[X]=13/9), (\operatorname{Var}(X)=38/81). 2. (E[X]=7/2), (E[X^2]=91/6), variance (35/12). 3. Mean 1, variance 20. 4. 7. 5. 3.

## 10. GATE traps and revision checklist

- (E[X^2]\neq(E[X])^2) in general.
- (\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)).
- Linearity of expectation needs no independence; factorising (E[XY]) does.
- (E[X\mid Y]) depends on (Y); it is not generally a constant.
- A conditional variance is averaged before adding the variance of conditional means.
- A PMF sums to 1; a PDF integrates to 1. A density value is not a point probability.

Before marking this topic complete, solve the original practice without notes, attempt the linked official PYQs, and record the actual attempt and score in the progress tracker.


## Companion resources

- [Worked original practice solutions (not PYQs)](../../solutions/01-probability-statistics/random-variables-original-practice-worked.md)
- [Official PYQ map and answer-key provenance](../../questions/01-probability-statistics/random-variables-expectation-variance-pyq-map.md)
- [Worked official PYQ solutions](../../solutions/01-probability-statistics/random-variables-expectation-variance-official-pyqs.md)
- [Mermaid diagrams with text fallbacks](../../diagrams/random-variables-expectation-variance.md)
- [Interactive self-assessment with static answer explanations](../../interactive/random-variables-expectation-variance-self-assessment.html)
- [Spaced revision log](../../syllabus-and-status/RANDOM-VARIABLES-REVISION-LOG.md)
