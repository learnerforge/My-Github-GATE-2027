# Discrete distributions: Bernoulli, binomial and discrete uniform

**GATE DA Section 1 — Probability and Statistics**  
**Study sequence:** Day 7 in the repository plan.  
**Scope:** Bernoulli, binomial and discrete uniform distributions. Poisson is covered in the later distribution block; it is included here only for contrast.

## 1. Random experiment and support

A discrete random variable takes values in a finite or countably infinite support. Its probability mass function (PMF) is
\[
p_X(x)=P(X=x),\quad p_X(x)\ge 0,\quad \sum_{x\in\mathcal X}p_X(x)=1.
\]
For any set A, \(P(X\in A)=\sum_{x\in A}p_X(x)\). The CDF is \(F_X(x)=P(X\le x)\), a nondecreasing, right-continuous step function.

**Boundary checks:** probabilities outside the support are zero; probabilities over disjoint values add; the CDF jumps at support points by exactly the corresponding PMF mass.

## 2. Bernoulli distribution

A Bernoulli trial has exactly two outcomes, conventionally success (1) and failure (0), with success probability p and failure probability q=1-p.

\[
P(X=x)=p^x(1-p)^{1-x},\quad x\in\{0,1\}.
\]
\[
E[X]=p,\qquad E[X^2]=p,\qquad \operatorname{Var}(X)=p-p^2=p(1-p).
\]

Derivation of the variance:
\[
E[X^2]-(E[X])^2=p-p^2=p(1-p).
\]

- Parameter: \(0\le p\le1\).
- At p=0 or p=1 the variable is degenerate and variance is zero.
- The indicator of any event A is Bernoulli with p=P(A).
- Complementing the coding (success ↔ failure) changes X to 1-X, whose mean is 1-p and whose variance is unchanged.

**Example.** If a component fails with probability 0.08, the failure indicator has mean 0.08 and variance \(0.08(0.92)=0.0736\).

## 3. Binomial distribution

Let \(X\) count successes in n independent, identically distributed Bernoulli(p) trials. Then
\[
X\sim\operatorname{Bin}(n,p),\quad X\in\{0,1,\ldots,n\},
\]
\[
P(X=k)=\binom nk p^k(1-p)^{n-k}.
\]

**Why the combination term appears:** a particular ordered pattern with k successes and n-k failures has probability \(p^k(1-p)^{n-k}\). There are \(\binom nk\) distinct positions for the k successes, and these disjoint patterns exhaust the event X=k.

**Normalisation:** by the binomial theorem,
\[
\sum_{k=0}^n\binom nkp^k(1-p)^{n-k}=(p+1-p)^n=1.
\]

### 3.1 Mean and variance by indicators

Write \(X=I_1+\cdots+I_n\), where each \(I_i\sim\operatorname{Bernoulli}(p)\) and the indicators are independent.

\[
E[X]=\sum_iE[I_i]=np.
\]
\[
\operatorname{Var}(X)=\sum_i\operatorname{Var}(I_i)
+2\sum_{i<j}\operatorname{Cov}(I_i,I_j)
=np(1-p),
\]
because independence makes every cross-covariance zero.

Also:
- Mode is \(\lfloor(n+1)p\rfloor\), with two modes when (n+1)p is an integer strictly between 0 and n+1.
- \(P(X=0)=(1-p)^n\), \(P(X=n)=p^n\).
- \(P(X\ge1)=1-(1-p)^n\).
- \(P(X\le r)=\sum_{k=0}^r\binom nkp^k(1-p)^{n-k}\).
- For \(p=0\) or 1, the distribution is degenerate.

### 3.2 When the binomial model is valid

Check all four conditions:
1. A fixed number n of trials is specified.
2. Each trial has two outcomes under the chosen success definition.
3. Success probability p is constant across trials.
4. Trials are independent.

Sampling **without replacement** from a finite population generally gives a hypergeometric model, not a binomial model. A changing success probability also breaks the standard binomial assumption.

### 3.3 Worked example

A fair coin is tossed 8 times. Let X be the number of heads. Then \(X\sim\operatorname{Bin}(8,0.5)\).

\[
P(X=3)=\binom83(0.5)^3(0.5)^5
=56/256=0.21875.
\]
\[
E[X]=8(0.5)=4,\quad \operatorname{Var}(X)=8(0.5)(0.5)=2.
\]
Independent check: the eight head indicators each have variance 1/4, so their sum has variance 8/4=2.

## 4. Discrete uniform distribution

If X is equally likely to take one of m consecutive integer values \(a,a+1,\ldots,a+m-1\), then
\[
P(X=x)=1/m.
\]
For the support \(\{1,\ldots,m\}\):
\[
E[X]=(m+1)/2,\qquad \operatorname{Var}(X)=(m^2-1)/12.
\]
A shift by a changes the mean by a but does not change variance. More generally, for consecutive integers a through b, mean=(a+b)/2 and variance=\(((b-a+1)^2-1)/12\).

**Derivation idea:** use \(E[X]=m^{-1}\sum_{k=1}^m k\) and \(E[X^2]=m^{-1}\sum_{k=1}^m k^2\), then subtract the squared mean.

**Example.** A fair six-sided die has mean 3.5 and variance \((36-1)/12=35/12\).

## 5. Distribution comparison

| Model | Random quantity | Support | Mean | Variance |
|---|---|---|---|---|
| Bernoulli(p) | One binary trial | {0,1} | p | p(1-p) |
| Binomial(n,p) | Success count in n i.i.d. Bernoulli trials | 0,…,n | np | np(1-p) |
| Discrete uniform on 1,…,m | Equally likely integer outcome | 1,…,m | (m+1)/2 | (m²-1)/12 |
| Poisson(λ) | Event count in an interval under rate assumptions | 0,1,… | λ | λ |

A binomial distribution can be approximated by Poisson(λ=np) when n is large, p is small and np remains moderate; this is an approximation, not an identity.

## 6. Efficient exam procedure

1. Identify whether the variable records a single success, a count of successes, or an equally likely integer.
2. Write the support before substituting values.
3. Check the model assumptions, especially independence and replacement.
4. For a binomial probability, identify n, p and k; distinguish exactly, at most and at least.
5. Use complements for \(P(X\ge1)\) and sometimes for upper tails.
6. Compute mean and variance directly from the model; do not confuse standard deviation with variance.
7. Check that a probability lies in [0,1] and that a count lies between 0 and n.

## 7. Original worked practice (not official PYQs)

1. **Bernoulli:** A server request succeeds with probability 0.97. For its success indicator, mean=0.97 and variance=0.97×0.03=0.0291.
2. **Binomial point probability:** If X~Bin(5,0.2), then P(X=2)=10(0.2)^2(0.8)^3=0.2048.
3. **Binomial tail by complement:** For X~Bin(10,0.1), P(X≥1)=1-P(X=0)=1-0.9^10≈0.651322.
4. **Mean and variance:** If X~Bin(20,0.35), E[X]=7 and Var(X)=20×0.35×0.65=4.55; standard deviation≈2.133.
5. **Discrete uniform:** For X uniform on {3,4,5,6,7}, E[X]=(3+7)/2=5 and Var(X)=(5²-1)/12=2.

## 8. Common errors and edge cases

- \(\binom nk\) counts placements of successes; it is not optional in a binomial PMF.
- \(P(X\le k)\) includes k, while \(P(X<k)\) stops at k-1.
- “At least one” is often easiest as 1 minus “none”.
- Independence is essential for the standard binomial model and for adding indicator variances without covariance terms.
- With replacement, draws from a fixed bag have constant p and are independent; without replacement they are dependent.
- At p=0 or 1, only one outcome count is possible.
- For a discrete uniform distribution on m consecutive integers, variance is (m²-1)/12, not m²/12.
- Variance is measured in squared units; standard deviation is its square root.

## 9. Self-review checklist

- [ ] I can derive the Bernoulli mean and variance.
- [ ] I can justify the binomial coefficient and normalisation.
- [ ] I can test the four binomial assumptions.
- [ ] I can solve exact, cumulative and complement probabilities.
- [ ] I can derive the discrete-uniform mean and variance.
- [ ] I can distinguish a binomial count from sampling without replacement.
