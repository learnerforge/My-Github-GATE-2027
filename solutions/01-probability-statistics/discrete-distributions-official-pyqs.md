# Worked solution — GATE DA 2025 Q61: binomial expectation

**Official source:** GATE 2025 DA master paper, Q61, printed page 32: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=32  
**Official final key:** https://gate2026.iitg.ac.in/doc/download/2025_Key/DA_Keys.pdf#page=2

## Step 1 — Translate the experiment

The bag has 10 black and 5 white balls, and each draw is made with replacement. Therefore the probability of black on every draw is
\[
p=\frac{10}{10+5}=\frac23.
\]
Replacement makes the draw outcomes independent and keeps p constant.

## Step 2 — Define indicator variables

For draw i, let
\[
I_i=\begin{cases}1,&\text{if draw i is black},\\0,&\text{otherwise.}\end{cases}
\]
Then each I_i is Bernoulli(2/3), and the total black count is
\[
S_{100}=\sum_{i=1}^{100}I_i.
\]
Thus S_100 follows Binomial(100,2/3).

## Step 3 — Apply linearity of expectation

\[
E[S_{100}]=\sum_{i=1}^{100}E[I_i]
=100\times\frac23=\frac{200}{3}=66.666666\ldots
\]
Linearity of expectation does not require independence, although independence is present here and is required for the binomial distribution statement.

## Step 4 — Round and check the official range

To one decimal place, the result is **66.7**. Independently, the expected number of white draws is 100×(1/3)=33.333…, and black plus white expectations sum to 100.

**Official final-key cross-check: VERIFIED.** The final answer key records Q61, Session 5, NAT, DA, 2 marks, accepted range **66.6 to 66.7**. The derived value 66.666… lies within that range.

## Edge-case and modelling checks

- If draws were without replacement, the total would be hypergeometric; the same binomial model would not apply.
- The expected count is not required to be an integer.
- The variance, although not asked, is 100×(2/3)×(1/3)=200/9≈22.222; standard deviation≈4.714.
- Do not multiply by the probability of a particular ordered sequence; the question asks for an expectation, so linearity is the shortest exact route.

---

# Original practice — not official PYQs

## Practice 1: Bernoulli indicator

A machine produces an acceptable item with probability 0.92. Let X=1 for acceptable and 0 otherwise.

\[
E[X]=0.92,\quad Var(X)=0.92(0.08)=0.0736.
\]
Check: X²=X for a 0/1 variable, so E[X²]=0.92 and variance=0.92−0.92²=0.0736.

## Practice 2: Exactly two successes

Let X~Binomial(5,0.2). Find P(X=2).

\[
P(X=2)=\binom52(0.2)^2(0.8)^3
=10(0.04)(0.512)=0.2048.
\]
Check by counting: there are 10 choices for which two of five trials succeed; each such pattern has probability 0.04×0.512=0.02048. Total 0.2048.

## Practice 3: At least one failure

Ten independent components each work with probability 0.9. Let F count failures. Then F~Binomial(10,0.1).
\[
P(F\ge1)=1-P(F=0)=1-(0.9)^{10}
\]
\[
=1-0.3486784401=0.6513215599.
\]
Check: direct sum \(\sum_{k=1}^{10}\binom{10}{k}0.1^k0.9^{10-k}\) equals the same complement.

## Practice 4: Binomial moments

If X~Binomial(20,0.35), then
\[
E[X]=np=20(0.35)=7,
\quad Var(X)=np(1-p)=20(0.35)(0.65)=4.55.
\]
The standard deviation is \(\sqrt{4.55}\approx2.1331\), not 4.55.

## Practice 5: Discrete uniform

X is equally likely to be any integer in {3,4,5,6,7}. There are m=5 consecutive values.
\[
E[X]=(3+7)/2=5,
\quad Var(X)=(5^2-1)/12=2.
\]
Check directly: squared deviations are 4,1,0,1,4; their average is 10/5=2.

## Answer summary

| Item | Answer |
|---|---:|
| Official 2025 Q61 | 66.7 (official range 66.6–66.7) |
| Original 1 | Mean 0.92; variance 0.0736 |
| Original 2 | 0.2048 |
| Original 3 | 0.6513215599 |
| Original 4 | Mean 7; variance 4.55 |
| Original 5 | Mean 5; variance 2 |
