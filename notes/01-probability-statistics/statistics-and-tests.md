# Descriptive statistics, CLT, confidence intervals and tests
## 1. Descriptive statistics
Mean = arithmetic average; median = middle ordered value; mode = most frequent value.
Population variance = (1/N)Σ(x_i−μ)²; sample variance commonly uses (1/(n−1))Σ(x_i−x̄)².
Covariance measures joint linear variation. Correlation ρ=Cov(X,Y)/(σ_Xσ_Y), when both standard deviations are positive; −1≤ρ≤1.

## 2. Central Limit Theorem
For i.i.d. variables with finite mean μ and variance σ², the standardized sample mean approaches N(0,1) as sample size grows: (X̄−μ)/(σ/√n) approximately standard normal for sufficiently large n under applicable conditions.

## 3. Confidence intervals
A confidence procedure has a long-run coverage level. A 95% confidence method captures the fixed parameter in 95% of repeated samples; it is not a 95% posterior probability for this realised interval.

## 4. Hypothesis testing workflow
```mermaid
flowchart TD
 A[State H0 and H1] --> B[Choose significance level α]
 B --> C[Choose test statistic and assumptions]
 C --> D[Compute statistic / p-value]
 D --> E{p-value ≤ α?}
 E -->|Yes| F[Reject H0]
 E -->|No| G[Fail to reject H0]
 F --> H[Interpret in context]
 G --> H
```

## 5. Test families
- z-test: commonly used for means/proportions when population variance is known or large-sample conditions justify approximation.
- t-test: mean inference with estimated variance under normal-model assumptions; degrees of freedom matter.
- Chi-square tests: goodness-of-fit or independence for categorical counts; check expected cell-count conditions.

## 6. Errors and power
Type I error: reject a true null (probability controlled by α). Type II error: fail to reject a false null (probability β). Power=1−β.

## 7. Self-check
<details><summary>What does α=0.05 control?</summary>The long-run Type I error rate under the test's assumptions.</details>
<details><summary>Does failure to reject H0 prove H0 true?</summary>No. It means evidence was insufficient at the chosen threshold.</details>

## 8. Common traps
- Correlation does not imply causation.
- Statistical significance is not the same as practical significance.
- Select the test based on parameter, sample design, distributional assumptions and data type.