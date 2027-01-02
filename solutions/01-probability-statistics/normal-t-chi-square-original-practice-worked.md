# Day 9 — original practice worked solutions

All five items are **original practice, not official PYQs**. Questions are in [Day 9 notes](../../notes/01-probability-statistics/normal-t-chi-square-conditional-pdf.md).

## 1. Standard normal central probability

P(−1.5<Z<1.5)=Φ(1.5)−Φ(−1.5). By symmetry Φ(−z)=1−Φ(z), so this is 2Φ(1.5)−1. With Φ(1.5)≈0.9332, the answer is **0.8664**. Check: the interval is symmetric and contains more than half, but less than all, of the standard normal mass.

## 2. Lower t quantile

For T~t₈, symmetry gives t₀.₀₂₅,₈=−t₀.₉₇₅,₈=**−2.306**. The lower quantile must be negative; do not substitute a normal critical value for finite degrees of freedom.

## 3. Chi-square moments and tail

For Q~χ²₆, E[Q]=6 and Var(Q)=12. For an even degree of freedom 6, the survival function is

P(Q>x)=e^(−x/2)[1+x/2+(x/2)²/2!].

At x=12: P(Q>12)=e^(−6)(1+6+18)=**25e^(−6)≈0.06197**. The tail is positive because chi-square support is unbounded above.

## 4. Squared difference

Independent X,Y~N(0,1) imply X−Y~N(0,2). Thus (X−Y)/√2~N(0,1), and (X−Y)²/2 is the square of one standard normal: **χ²₁**. The degrees of freedom are one, not two.

## 5. Conditional density and marginal

X~U(0,1), Y|X=x~U(0,x). Therefore fY|X(y|x)=1/x for 0<y<x<1 and fX,Y(x,y)=1/x on this triangular support. For fixed y, x ranges from y to 1:

fY(y)=∫ᵧ¹(1/x)dx=−ln y, 0<y<1; zero otherwise.

Then P(Y<1/2)=∫₀^(1/2)−ln(y)dy. An antiderivative is −y ln y+y and lim(y→0+)y ln y=0, giving **(1+ln 2)/2≈0.84657**.

Normalisation check: ∫₀¹−ln(y)dy=1. Support check: x must exceed y; integrating from zero would include impossible pairs.

## Review prompts

Re-derive the t statistic and its n−1 degrees of freedom; prove the chi-square sum-of-squares construction; sketch the triangular conditional support before integrating.