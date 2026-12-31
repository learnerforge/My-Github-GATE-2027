# Worked original practice — random variables, PMFs, expectation and variance

**Status:** Original practice authored for this repository; these are not official GATE questions.

## Problem 1 — normalising a PMF and computing moments

Let (P(X=x)=c(2x+1)) for (x\in\{0,1,2\}). Find (c), (E[X]), and (\operatorname{Var}(X)).

**Step 1: Enforce total probability.**

\[
c[(2\cdot0+1)+(2\cdot1+1)+(2\cdot2+1)]
=c(1+3+5)=1.
\]
Hence (c=1/9). The probabilities are (1/9,3/9,5/9), all non-negative and summing to one.

**Step 2: Compute the mean.**

\[
E[X]=0\cdot\frac19+1\cdot\frac39+2\cdot\frac59
=\frac{13}{9}.
\]

**Step 3: Compute the second moment and variance.**

\[
E[X^2]=0+1\cdot\frac39+4\cdot\frac59=\frac{23}{9}.
\]
\[
\operatorname{Var}(X)=\frac{23}{9}-\left(\frac{13}{9}\right)^2
=\frac{207-169}{81}=\boxed{\frac{38}{81}}.
\]

**Checks:** variance is positive; the mean lies between the minimum and maximum support values 0 and 2.

## Problem 2 — moments of a fair die

A fair six-sided die is rolled once. Let (X) be the face value.

Each face has probability (1/6).

\[
E[X]=\frac{1+2+3+4+5+6}{6}=\frac{21}{6}=\boxed{\frac72}.
\]

\[
E[X^2]=\frac{1^2+2^2+3^2+4^2+5^2+6^2}{6}
=\frac{91}{6}.
\]

\[
\operatorname{Var}(X)=\frac{91}{6}-\left(\frac72\right)^2
=\frac{182-147}{12}=\boxed{\frac{35}{12}}.
\]

**Independent check:** the discrete-uniform variance formula gives ((n^2-1)/12=(36-1)/12=35/12).

## Problem 3 — affine transformation

Given (E[X]=3) and (\operatorname{Var}(X)=5), find the mean and variance of (W=-2X+7).

Linearity gives
\[
E[W]=-2E[X]+7=-6+7=\boxed{1}.
\]
A constant shift does not affect variance and scaling by (-2) multiplies variance by ((-2)^2):
\[
\operatorname{Var}(W)=(-2)^2\operatorname{Var}(X)
=4\cdot5=\boxed{20}.
\]

**Edge case:** the negative scale reverses the ordering of values but cannot make variance negative.

## Problem 4 — variance of a sum with covariance

Given (\operatorname{Var}(X)=3), (\operatorname{Var}(Y)=6), and (\operatorname{Cov}(X,Y)=-1), find (\operatorname{Var}(X+Y)).

Expand the centred square:
\[
\operatorname{Var}(X+Y)
=\operatorname{Var}(X)+\operatorname{Var}(Y)
+2\operatorname{Cov}(X,Y).
\]
Substitute:
\[
3+6+2(-1)=\boxed{7}.
\]

**Why independence is not assumed:** covariance is supplied directly. If independence were given, covariance would be zero, but zero covariance alone would not generally prove independence.

## Problem 5 — law of total expectation

Suppose (P(Y=0)=P(Y=1)=1/2), (E[X\mid Y=0]=1), and (E[X\mid Y=1]=5). Find (E[X]).

Apply the tower property:
\[
E[X]=E[E[X\mid Y]]
=\sum_y E[X\mid Y=y]P(Y=y).
\]
Therefore
\[
E[X]=1\cdot\frac12+5\cdot\frac12=\boxed{3}.
\]

**Boundary condition:** the conditional means must be defined on the conditioning events with positive probability; here both events have probability (1/2).

## Consolidated answer check

| Problem | Result |
|---|---:|
| 1 | (c=1/9, E[X]=13/9, \operatorname{Var}(X)=38/81) |
| 2 | (E[X]=7/2, E[X^2]=91/6, \operatorname{Var}(X)=35/12) |
| 3 | (E[W]=1, \operatorname{Var}(W)=20) |
| 4 | (\operatorname{Var}(X+Y)=7) |
| 5 | (E[X]=3) |

