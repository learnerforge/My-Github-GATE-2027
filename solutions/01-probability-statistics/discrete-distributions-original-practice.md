# Original practice — Bernoulli, binomial and discrete uniform (not official PYQs)

These are newly authored practice items. They are not represented as previous-year questions.

## 1. Bernoulli indicator

A machine produces an acceptable item with probability 0.92. Let X=1 for acceptable and 0 otherwise.

\[
E[X]=0.92,\quad Var(X)=0.92(0.08)=0.0736.
\]
Check: X²=X for a 0/1 variable, so E[X²]=0.92 and variance=0.92−0.92²=0.0736.

## 2. Exactly two successes

Let X~Binomial(5,0.2). Find P(X=2).

\[
P(X=2)=\binom52(0.2)^2(0.8)^3
=10(0.04)(0.512)=0.2048.
\]
Check by counting: there are 10 choices for which two of five trials succeed; each such pattern has probability 0.04×0.512=0.02048. Total 0.2048.

## 3. At least one failure

Ten independent components each work with probability 0.9. Let F count failures. Then F~Binomial(10,0.1).
\[
P(F\ge1)=1-P(F=0)=1-(0.9)^{10}
\]
\[
=1-0.3486784401=0.6513215599.
\]
Check: direct sum \(\sum_{k=1}^{10}\binom{10}{k}0.1^k0.9^{10-k}\) equals the same complement.

## 4. Binomial moments

If X~Binomial(20,0.35), then
\[
E[X]=np=20(0.35)=7,
\quad Var(X)=np(1-p)=20(0.35)(0.65)=4.55.
\]
The standard deviation is \(\sqrt{4.55}\approx2.1331\), not 4.55.

## 5. Discrete uniform

X is equally likely to be any integer in {3,4,5,6,7}. There are m=5 consecutive values.
\[
E[X]=(3+7)/2=5,
\quad Var(X)=(5^2-1)/12=2.
\]
Check directly: squared deviations are 4,1,0,1,4; their average is 10/5=2.

## Answer summary

| Item | Answer |
|---|---:|
| 1 | Mean 0.92; variance 0.0736 |
| 2 | 0.2048 |
| 3 | 0.6513215599 |
| 4 | Mean 7; variance 4.55; SD ≈ 2.1331 |
| 5 | Mean 5; variance 2 |
