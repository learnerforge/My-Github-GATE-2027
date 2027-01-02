# Normal, standard normal, Student's t, chi-square and conditional PDFs

**Study-plan unit:** Day 9 — 5 January 2027. **Syllabus:** GATE 2027 DA Section 1.

## 1. Normal and standard normal

For X ~ N(μ, σ²), σ>0,

\[
f_X(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right).
\]

Mean is μ; variance is σ²; standard deviation is σ. Standardise with Z=(X−μ)/σ, so Z~N(0,1). If Φ is the standard-normal CDF,

\[
P(a<X\le b)=\Phi((b-\mu)/\sigma)-\Phi((a-\mu)/\sigma).
\]

Symmetry: Φ(−z)=1−Φ(z), P(Z>z)=Φ(−z), and P(|Z|≤z)=2Φ(z)−1 for z≥0.

**Example:** X~N(70,10²). Then P(X>85)=P(Z>1.5)=1−Φ(1.5)≈0.0668. Do not confuse variance 100 with SD 10.

For jointly normal variables, linear combinations are normal. For independent normal variables, Var(ΣaᵢXᵢ)=Σaᵢ²σᵢ². With dependence, include 2ab Cov(X,Y) for aX+bY.

## 2. Student's t

If Z~N(0,1), U~χ²ν independently, then T=Z/√(U/ν)~tν. The t density is symmetric, has heavier tails than N(0,1) for finite ν, and converges to N(0,1) as ν grows.

For an independent normal sample with unknown population variance,

\[
T=\frac{\bar X-\mu}{S/\sqrt n}\sim t_{n-1},\qquad
S^2=\frac{1}{n-1}\sum_i(X_i-\bar X)^2.
\]

This exact result assumes a random sample from a normal population. Symmetry gives tα,ν=−t1−α,ν. Example: if t0.975,8=2.306, then t0.025,8=−2.306.

## 3. Chi-square

If Z₁,…,Zν are independent standard normal variables, Q=ΣZᵢ²~χ²ν. Its support is q>0 and

\[
f_Q(q)=\frac{q^{\nu/2-1}e^{-q/2}}{2^{\nu/2}\Gamma(\nu/2)},\quad
E[Q]=\nu,\quad Var(Q)=2\nu.
\]

Independent chi-square variables add their degrees of freedom. Z²~χ²₁. Two independent standard-normal squares sum to χ²₂, which is exponential with rate 1/2 and mean 2.

For a normal sample, (n−1)S²/σ²~χ²n−1. The residual sum Σ(Xᵢ−X̄)² for iid standard normals is χ²n−1, not χ²n: estimating the mean consumes one degree of freedom.

## 4. Conditional PDF

For a continuous pair (X,Y), where fX(x)>0,

\[
f_{Y|X}(y|x)=\frac{f_{X,Y}(x,y)}{f_X(x)},\qquad
f_X(x)=\int_{-\infty}^{\infty}f_{X,Y}(x,y)\,dy.
\]

The conditional density integrates to one over its conditional support. The joint density is fX,Y=fY|X fX.

**Example:** X~Uniform(0,1), Y|X=x~Uniform(0,x). Then fY|X(y|x)=1/x for 0<y<x<1, and fX,Y=1/x on that triangle. Thus

\[
f_Y(y)=\int_y^1\frac1x\,dx=-\ln y,\quad0<y<1.
\]

Check: ∫₀¹−ln(y)dy=1. The lower integration limit is x=y because y<x is required by the conditional support.

## 5. Distribution selection

| Mathematical structure | Distribution |
|---|---|
| (X−μ)/σ | Standard normal |
| Standard normal divided by independent chi-square scale | Student's t |
| Sum of ν independent squared standard normals | Chi-square ν |
| Joint density divided by conditioning marginal | Conditional PDF |

## 6. Original practice — NOT official PYQs

1. For Z~N(0,1), express and evaluate P(−1.5<Z<1.5).
2. For T~t₈, find the lower 2.5% quantile given t₀.₉₇₅,₈=2.306.
3. For Q~χ²₆, find mean, variance and P(Q>12).
4. For independent X,Y~N(0,1), identify the distribution of (X−Y)²/2.
5. For X~U(0,1), Y|X=x~U(0,x), derive fY and P(Y<1/2).

## 7. GATE traps

- Standardise with SD, not variance.
- One standard-normal square gives one degree of freedom.
- Residual sum of squares after estimating one mean has n−1 degrees of freedom.
- The exact t and sample chi-square results require a normal-population assumption.
- Conditional support may depend on x; draw it before integrating.
- A conditional PDF is only defined where the conditioning marginal is positive, up to almost-everywhere convention.

Official syllabus provenance: [IIT Madras GATE 2027 test papers and syllabus](https://gate2027.iitm.ac.in/exam_papers_and_syllabus). Official PYQ mapping and worked solutions are separate. All practice items here are original.
