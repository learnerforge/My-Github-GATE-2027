# Descriptive statistics, covariance and correlation — GATE DA

**Daily-plan topic:** Day 6 — 2 January 2027
**Official syllabus:** GATE 2027 DA, Section 1 (Probability and Statistics): mean, median, mode and standard deviation; correlation and covariance.
**Purpose:** concise definitions first, followed by formulas, assumptions, derivations and worked examples. This is study material, not an official GATE question paper.

## 1. Data, observations and summaries

A dataset is a collection of observations. For a univariate sample write it as
\[
x_1,x_2,\ldots,x_n.
\]
A *statistic* is a numerical function of observed data. A *parameter* describes a population (for example, population mean \(\mu\)); a sample statistic (for example, \(\bar x\)) estimates it.

### Arithmetic mean
\[
\bar x=\frac1n\sum_{i=1}^n x_i.
\]
For distinct values \(a_j\) with frequencies \(f_j\), where \(n=\sum_j f_j\),
\[
\bar x=\frac{\sum_j f_ja_j}{\sum_j f_j}.
\]
The mean uses every observation and is sensitive to extreme values.

### Median
Sort the observations. For odd \(n\), the median is the middle observation; for even \(n\), it is the average of the two central observations. The median is robust to extreme values and minimises the sum of absolute deviations \(\sum_i|x_i-m|\).

### Mode
The mode is a value with the greatest frequency. A dataset may have one mode, multiple modes, or no uniquely informative mode. For categorical data, mode is meaningful even when a numerical mean is not.

### Range and standard deviation
\[
\operatorname{range}=x_{\max}-x_{\min}.
\]
Standard deviation is the square root of variance and is expressed in the original measurement units.

## 2. Population and sample variance

For a finite population of size \(N\), with population mean \(\mu\):
\[
\sigma^2=\frac1N\sum_{i=1}^N(x_i-\mu)^2.
\]
For a sample, the usual unbiased estimator of population variance is
\[
s^2=\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2,\qquad n\ge2.
\]
The denominator \(n-1\) is Bessel's correction. Under independent, identically distributed observations with finite variance, \(E[s^2]=\sigma^2\). The version with denominator \(n\) describes the empirical second central moment, but is generally biased as an estimator of population variance.

### Computational identity
Expand the square:
\[
\sum_i(x_i-\bar x)^2
=\sum_i(x_i^2-2x_i\bar x+\bar x^2)
=\sum_i x_i^2-n\bar x^2,
\]
because \(\sum_i x_i=n\bar x\). Hence
\[
s^2=\frac{\sum_i x_i^2-n\bar x^2}{n-1}.
\]
Use this identity for quick arithmetic, while retaining the correct denominator for the intended definition.

## 3. Covariance

For random variables \(X,Y\) with finite second moments,
\[
\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]
=E[XY]-E[X]E[Y].
\]
Interpretation:
- positive covariance: deviations tend to have the same sign;
- negative covariance: deviations tend to have opposite signs;
- zero covariance: no linear co-variation, but not necessarily independence.

For paired observations \((x_i,y_i)\), define
\[
s_{xy}=\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)(y_i-\bar y).
\]
The population covariance uses the population expectation or denominator \(N\) for a complete finite population. Keep the denominator convention consistent when building a covariance matrix.

### Covariance identities
\[
\operatorname{Cov}(X,Y)=\operatorname{Cov}(Y,X),\quad
\operatorname{Cov}(X,X)=\operatorname{Var}(X).
\]
For constants \(a,b,c,d\):
\[
\operatorname{Cov}(aX+b,cY+d)=ac\operatorname{Cov}(X,Y).
\]
Also,
\[
\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)
+2\operatorname{Cov}(X,Y).
\]
If \(X,Y\) are independent and have finite second moments, their covariance is zero. The converse is not generally true.

## 4. Correlation

If \(\sigma_X>0\) and \(\sigma_Y>0\), Pearson population correlation is
\[
\rho_{XY}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}.
\]
The sample version is
\[
r_{xy}=\frac{s_{xy}}{s_xs_y}.
\]
By Cauchy–Schwarz, \(-1\le\rho\le1\). Correlation is dimensionless and measures linear association. It is unchanged by shifting either variable and by multiplying both by positive constants; multiplying exactly one variable by a negative constant reverses its sign.

- \(\rho=1\): exact positive linear relation (nonzero variances).
- \(\rho=-1\): exact negative linear relation.
- \(\rho=0\): uncorrelated, not necessarily independent.

**Assumptions and cautions:** Pearson correlation is sensitive to outliers; it does not establish causation. If either variable has zero variance, correlation is undefined (division by zero).

## 5. Covariance matrix

For a random vector \(X=(X_1,\ldots,X_d)^T\), its covariance matrix is
\[
\Sigma=E[(X-\mu)(X-\mu)^T],\qquad
\Sigma_{ij}=\operatorname{Cov}(X_i,X_j).
\]
It is symmetric and positive semidefinite:
\[
a^T\Sigma a=\operatorname{Var}(a^TX)\ge0.
\]
Thus all eigenvalues are real and non-negative. For a unit vector \(u\), the variance of the projection \(u^TX\) is
\[
\operatorname{Var}(u^TX)=u^T\Sigma u.
\]
The Rayleigh quotient theorem gives
\[
\max_{u^Tu=1}u^T\Sigma u=\lambda_{\max}(\Sigma),
\]
attained by a unit eigenvector corresponding to the largest eigenvalue. This is the core maximum-variance fact used in principal component analysis.

For a centred data matrix whose rows are observations, sample covariance is often \(X_c^TX_c/(n-1)\); some problems define covariance with divisor \(n\). Read the stated convention: a divisor mismatch scales every eigenvalue and projected variance.

## 6. Worked examples

### Example 1 — mean, median, mode and variance
Data: \(2,2,4,6,6\).
\[
\bar x=\frac{20}{5}=4,\qquad \text{median}=4.
\]
The values 2 and 6 each occur twice, so the data are bimodal. Population-style empirical variance is
\[
\frac{(2-4)^2+(2-4)^2+(4-4)^2+(6-4)^2+(6-4)^2}{5}
=\frac{16}{5}=3.2.
\]
The unbiased sample variance is \(16/4=4\).

### Example 2 — covariance and correlation
Take paired data \((1,2),(2,4),(3,6)\). Then \(\bar x=2,\bar y=4\). The cross-deviation sum is
\[
(-1)(-2)+0+1\cdot2=4.
\]
Thus \(s_{xy}=4/2=2\), \(s_x^2=1\), \(s_y^2=4\), and
\[
r=\frac{2}{1\cdot2}=1.
\]
The points lie exactly on the positive line \(y=2x\).

### Example 3 — maximum projected variance
Let
\[
\Sigma=\begin{pmatrix}9&0\\0&4\end{pmatrix}.
\]
For unit \(u=(u_1,u_2)^T\),
\[
u^T\Sigma u=9u_1^2+4u_2^2\le9(u_1^2+u_2^2)=9.
\]
Maximum variance is 9, attained at \(u=(1,0)^T\) or its negative.

### Example 4 — covariance under linear transformation
If \(\operatorname{Var}(X)=4\), \(\operatorname{Var}(Y)=9\), and \(\operatorname{Cov}(X,Y)=1\), then
\[
\operatorname{Var}(2X-3Y)=4(4)+9(9)-12(1)=85.
\]
The covariance term is essential; omitting it is a common error.

## 7. Original practice — not official PYQs

1. For data \(1,3,3,5\), calculate mean, median, mode and both empirical (denominator \(n\)) and unbiased sample variance.
2. Given \(\operatorname{Var}(X)=5\), \(\operatorname{Var}(Y)=2\), \(\operatorname{Cov}(X,Y)=-1\), find \(\operatorname{Var}(X+2Y)\).
3. If \(\Sigma=\begin{pmatrix}6&0\\0&2\end{pmatrix}\), find the maximum variance of a unit projection and a maximizing direction.
4. Explain why zero covariance does not imply independence, using independent-sign symmetry or a suitable counterexample.
5. If \(Y=7-3X\) and \(\operatorname{Var}(X)>0\), determine the correlation between \(X\) and \(Y\).

**Answers:** 1) mean 3, median 3, mode 3; empirical variance 2, sample variance \(8/3\). 2) \(5+8-4=9\). 3) 6, direction \((1,0)^T\). 4) For example, let X be uniform on {-1,0,1} and Y=X²: Cov(X,Y)=E[X³]-E[X]E[X²]=0, but Y is determined by X, so they are dependent. 5) −1.

## 8. GATE traps and quick checks

- State whether variance uses divisor \(n\) or \(n-1\).
- A covariance matrix's diagonal contains variances; off-diagonal entries are covariances.
- A covariance matrix is positive semidefinite, not necessarily positive definite.
- Largest eigenvalue is the maximum projected variance only for a unit direction and the same covariance scaling convention.
- Correlation is undefined if either standard deviation is zero.
- Independence implies zero covariance only when the relevant moments exist; zero covariance alone does not imply independence.
- Standardising variables to unit variance converts covariance entries to correlations.

## 9. Concept flow

```mermaid
flowchart TD
 A[Observed data] --> B[Mean / median / mode]
 A --> C[Spread]
 C --> D[Variance and standard deviation]
 A --> E[Paired observations]
 E --> F[Covariance]
 F --> G[Correlation: scale-free linear association]
 E --> H[Multivariate data]
 H --> I[Covariance matrix]
 I --> J[Eigenvalues and eigenvectors]
 J --> K[Maximum-variance direction]
```

## 10. Source provenance

- Scope authority: IIT Madras, GATE 2027 official DA syllabus, Section 1: https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf
- Official syllabus landing page (notes revised syllabus notice): https://gate2027.iitm.ac.in/exam_papers_and_syllabus
- Official-paper mapping and answer-key provenance for this topic are recorded in the companion file under `questions/01-probability-statistics/descriptive-statistics-covariance-correlation-pyq-map.md`.
- Original practice questions above are authored for study and are not official PYQs.

## 11. Retained syllabus coverage — CLT, confidence intervals and hypothesis tests

The existing sections on inference are retained because they belong to later Day 10 work in the daily plan.

### Central Limit Theorem (CLT)
For i.i.d. random variables with finite mean \(\mu\) and finite variance \(\sigma^2>0\), the standardized sample mean converges in distribution to the standard normal as \(n\to\infty\):
\[
\frac{\bar X-\mu}{\sigma/\sqrt n}\xrightarrow{d}N(0,1).
\]
For a sufficiently large sample, this motivates a normal approximation. The required sample size depends on the population distribution and the desired accuracy; there is no universal threshold. Independence (or suitable weak-dependence conditions) and finite variance are important assumptions.

### Confidence intervals
A confidence-interval procedure with confidence level 95% has 95% long-run coverage under its assumptions. The fixed parameter is not random in the frequentist interpretation; after observing one sample, it is not correct to say that the realised interval has a 95% posterior probability of containing the parameter.

For a normal population with known standard deviation:
\[
\bar X\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}.
\]
When the population is normal and \(\sigma\) is unknown, use the t interval:
\[
\bar X\pm t_{n-1,1-\alpha/2}\frac{s}{\sqrt n}.
\]
Check whether the problem supplies a known population standard deviation, whether the normal model is justified, and which degrees of freedom apply.

### Hypothesis-testing workflow
1. State null hypothesis \(H_0\) and alternative \(H_1\).
2. Choose significance level \(\alpha\) before examining the result.
3. Select a test statistic and verify its assumptions.
4. Compute the statistic and p-value (or compare with a critical region).
5. Reject \(H_0\) if the p-value is at most \(\alpha\); otherwise fail to reject \(H_0\).
6. Interpret the result in the problem context.

A p-value is the probability, assuming \(H_0\) and the model, of a result at least as extreme as the observed result. It is not the probability that \(H_0\) is true.

### Test families
- **z-test:** often used for a mean with known population variance, or for justified large-sample approximations.
- **t-test:** mean inference with estimated variance under the relevant normal-model/design assumptions; degrees of freedom matter.
- **Chi-square tests:** goodness-of-fit or independence for categorical counts; inspect expected cell-count conditions and independence of observations.

### Errors and power
- Type I error: reject a true null; its probability is controlled by \(\alpha\) under the test assumptions.
- Type II error: fail to reject a false null; probability \(\beta\).
- Power: \(1-\beta\), the probability of rejecting a false null under a specified alternative.

**Common traps:** failing to reject \(H_0\) does not prove it true; statistical significance is not practical significance; select a test using the parameter, sampling design, data type and distributional assumptions.
