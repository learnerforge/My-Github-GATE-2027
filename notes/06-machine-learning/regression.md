# Regression and classification: linear, ridge and logistic regression

**Official scope mapped:** Supervised learning — regression and classification problems, simple linear regression, multiple linear regression, ridge regression, logistic regression.

**Prerequisites:** expectation and variance, partial derivatives and the chain rule, matrix multiplication, transpose and inverse, eigenvalues for positive-definite matrices, and the idea of an optimization objective. The linear-algebra background is in [linear algebra notes](../02-linear-algebra/README.md); the calculus background is in [calculus notes](../03-calculus-optimization/README.md).

## 1. Regression versus classification

Supervised learning is given a training set $D=\{(x_i,y_i)\}_{i=1}^n$ and must learn a function $f$ that predicts $y$ from a new input $x$.

| Aspect | Regression | Classification |
|---|---|---|
| Target $y$ | Real-valued (continuous) | Discrete class label |
| Typical output | A number $\hat y\in\mathbb R$ | A class $\hat y\in\{1,\dots,K\}$ and/or class probabilities |
| Loss | Squared error, absolute error | 0-1 loss, log loss, hinge loss |
| Example models | Simple/multiple linear regression, ridge | Logistic regression, k-NN, naive Bayes, LDA, SVM, decision trees |
| Evaluation | MSE, RMSE, MAE, $R^2$ | Accuracy, precision, recall, F1 |

**Linear regression** predicts $y$ as a linear function of the features. **Logistic regression** is a *classification* method: it predicts a class probability using a linear score inside the sigmoid, so its decision boundary is linear in the features. The name "regression" is historical.

## 2. Simple linear regression

### 2.1 Model and assumptions

With one feature $x$ and one target $y$,

\[
y_i=\beta_0+\beta_1x_i+\varepsilon_i,\qquad i=1,\dots,n.
\]

The fitted line is $\hat y_i=\hat\beta_0+\hat\beta_1x_i$. Standard assumptions:

1. **Linearity:** $E[y\mid x]=\beta_0+\beta_1x$.
2. **Zero-mean errors:** $E[\varepsilon_i]=0$.
3. **Uncorrelated, homoscedastic errors:** $\operatorname{Var}(\varepsilon_i)=\sigma^2$ and $\operatorname{Cov}(\varepsilon_i,\varepsilon_j)=0$ for $i\ne j$.
4. **Non-degenerate feature:** not all $x_i$ are equal, so $S_{xx}>0$.
5. For confidence intervals and tests, additionally $\varepsilon_i$ are independent normal errors.

Condition 2 plus condition 3 is enough for unbiasedness and for the Gauss-Markov optimality of least squares; normality is needed only for small-sample inference.

### 2.2 Least-squares objective and normal equations

\[
S(\beta_0,\beta_1)=\sum_{i=1}^n\left(y_i-\beta_0-\beta_1x_i\right)^2.
\]

Differentiate and set the derivatives to zero:

\[
\frac{\partial S}{\partial\beta_0}=-2\sum_i(y_i-\beta_0-\beta_1x_i)=0
\;\Longrightarrow\;
n\beta_0+\beta_1\sum_i x_i=\sum_i y_i,
\]

\[
\frac{\partial S}{\partial\beta_1}=-2\sum_i x_i(y_i-\beta_0-\beta_1x_i)=0
\;\Longrightarrow\;
\beta_0\sum_i x_i+\beta_1\sum_i x_i^2=\sum_i x_i y_i.
\]

Solving the two normal equations gives

\[
\boxed{\hat\beta_1=\frac{\sum_i(x_i-\bar x)(y_i-\bar y)}{\sum_i(x_i-\bar x)^2}
=\frac{S_{xy}}{S_{xx}}},\qquad
\boxed{\hat\beta_0=\bar y-\hat\beta_1\bar x},
\]

where $S_{xy}=\sum_i x_iy_i-n\bar x\bar y$ and $S_{xx}=\sum_i x_i^2-n\bar x^2$. The least-squares line always passes through the point $(\bar x,\bar y)$.

### 2.3 Regression through the origin

If the model is $y=wx+\varepsilon$ with no intercept, the single normal equation is

\[
\boxed{\hat w=\frac{\sum_i x_i y_i}{\sum_i x_i^2}}.
\]

This is **not** the same as dropping the intercept from the two-parameter model; it is a different model with a different assumption. The denominator is $\sum x_i^2$, not $S_{xx}$.

### 2.4 Fit and $R^2$

Define

\[
SST=\sum_i(y_i-\bar y)^2,\qquad SSR=\sum_i(\hat y_i-\bar y)^2,\qquad SSE=\sum_i(y_i-\hat y_i)^2.
\]

For a model with an intercept fitted by least squares, $SST=SSR+SSE$ and

\[
\boxed{R^2=1-\frac{SSE}{SST}=\frac{SSR}{SST}},\qquad 0\le R^2\le 1.
\]

$R^2$ is the fraction of sample variance explained by the model. It is not a test of causality, and for a no-intercept model the usual $SST=SSR+SSE$ decomposition may fail, so $R^2$ must be interpreted or defined with care. Adjusted $R^2$ penalizes extra predictors. With $p$ parameters including the intercept,

\[
R^2_{\text{adj}}=1-\frac{SSE/(n-p)}{SST/(n-1)}.
\]

**Boundary cases:** if $S_{xx}=0$ the slope is not identified; the least-squares line is horizontal at $\bar y$. If $S_{xy}=0$, then $\hat\beta_1=0$ and the best line is $\bar y$.

### 2.5 Worked example: fitting a simple regression line

Data: $x=(1,2,3,4,5)$, $y=(2,4,5,4,5)$. Then $n=5$, $\bar x=3$, $\bar y=4$.

\[
S_{xx}=(-2)^2+(-1)^2+0^2+1^2+2^2=10,
\]

\[
S_{xy}=(-2)(-2)+(-1)(0)+(0)(1)+(1)(0)+(2)(1)=4+0+0+0+2=6.
\]

Hence

\[
\hat\beta_1=\frac{6}{10}=0.6,\qquad \hat\beta_0=4-0.6(3)=2.2.
\]

The fitted line is $\hat y=2.2+0.6x$. Predictions at $x=1,\dots,5$ are $2.8,3.4,4.0,4.6,5.2$. Residuals are $(-0.8,0.6,1.0,-0.6,-0.2)$ and

\[
SSE=0.64+0.36+1.00+0.36+0.04=2.4.
\]

Also $SST=(-2)^2+0^2+1^2+0^2+1^2=6$, so $R^2=1-2.4/6=0.6$. The predicted value at $x=6$ is $2.2+3.6=5.8$; extrapolation beyond the observed $x$-range is not automatically valid.

### 2.6 GATE-style example: least squares through the origin

This is the structure of official GATE DA 2025 Q34. Data: $(-1,1),(2,-5),(3,5)$; fit $y=wx$ by least squares. Then

\[
\sum_i x_iy_i=(-1)(1)+(2)(-5)+(3)(5)=-1-10+15=4,
\]

\[
\sum_i x_i^2=(-1)^2+2^2+3^2=1+4+9=14,
\]

\[
\hat w=\frac{4}{14}=\frac{2}{7}\approx 0.2857.
\]

The official key accepts the range $0.285$ to $0.287$; rounded to three decimal places the answer is $0.286$. See the verified mapping in [the chapter PYQ index](../../questions/06-machine-learning/README.md).

## 3. Multiple linear regression

### 3.1 Matrix form and normal equations

Stack the $n$ observations as rows of $X\in\mathbb R^{n\times p}$ and the targets as $y\in\mathbb R^n$. Each row is $x_i^T=(1,x_{i1},\dots,x_{i,p-1})$ when an intercept is included, so $p$ is the number of parameters. The model is

\[
y=X\beta+\varepsilon,\qquad E[\varepsilon]=0,\qquad \operatorname{Cov}(\varepsilon)=\sigma^2 I_n.
\]

The least-squares objective is

\[
S(\beta)=\|y-X\beta\|_2^2=(y-X\beta)^T(y-X\beta).
\]

Differentiating with respect to the vector $\beta$:

\[
\nabla_\beta S=-2X^T(y-X\beta)=0
\;\Longrightarrow\;
\boxed{X^TX\hat\beta=X^Ty}.
\]

These are the **normal equations**. If $\operatorname{rank}(X)=p$ (full column rank, no perfect multicollinearity apart from the intercept column), then $X^TX$ is positive definite and invertible, and

\[
\boxed{\hat\beta=(X^TX)^{-1}X^Ty}.
\]

The second derivative is $2X^TX\succeq 0$, so the objective is convex and the stationary point is a global minimum. If $X$ is rank-deficient, $X^TX$ is singular; there are infinitely many least-squares solutions and one selects a minimum-norm solution via the pseudoinverse or adds a ridge penalty.

### 3.2 Fitted values, hat matrix, and residual variance

\[
\hat y=X\hat\beta=X(X^TX)^{-1}X^Ty=Hy,
\]

where $H=X(X^TX)^{-1}X^T$ is the **hat matrix** (projection onto the column space of $X$). It satisfies

\[
H^T=H,\qquad H^2=H,\qquad \operatorname{tr}(H)=\operatorname{rank}(X)=p.
\]

The residual vector is $e=y-\hat y=(I-H)y$, and

\[
SSE=e^Te=y^T(I-H)y,\qquad E[SSE]=(n-p)\sigma^2.
\]

An unbiased estimator of $\sigma^2$ is therefore $\hat\sigma^2=SSE/(n-p)$ when $n>p$. Also,

\[
\operatorname{Cov}(\hat\beta)=\sigma^2(X^TX)^{-1}.
\]

Under the Gauss-Markov assumptions, $\hat\beta$ is the best linear unbiased estimator (BLUE). The coefficient of determination is again $R^2=1-SSE/SST$, where $SST=\sum_i(y_i-\bar y)^2$ for the intercept model. Adding a predictor cannot decrease $SSE$ (and cannot decrease $R^2$), which is why adjusted $R^2$ or cross-validation is used.

### 3.3 Worked example: two predictors with an intercept

Data on $(x_1,x_2,y)$: $(0,0,1),(1,0,3),(0,1,4),(1,1,7)$. The design matrix and response are

\[
X=\begin{pmatrix}1&0&0\\1&1&0\\1&0&1\\1&1&1\end{pmatrix},\qquad y=\begin{pmatrix}1\\3\\4\\7\end{pmatrix}.
\]

Compute

\[
X^TX=\begin{pmatrix}4&2&2\\2&2&1\\2&1&2\end{pmatrix},\qquad X^Ty=\begin{pmatrix}15\\10\\11\end{pmatrix}.
\]

The normal equations are

\[
\begin{aligned}
4\beta_0+2\beta_1+2\beta_2&=15,\\
2\beta_0+2\beta_1+\beta_2&=10,\\
2\beta_0+\beta_1+2\beta_2&=11.
\end{aligned}
\]

Divide the first equation by 2: $2\beta_0+\beta_1+\beta_2=7.5$. Subtract it from the second equation to get $\beta_1=2.5$; subtract it from the third to get $\beta_2=3.5$; then $2\beta_0=7.5-2.5-3.5=1.5$, so $\beta_0=0.75$. Thus $\hat\beta=(0.75,2.5,3.5)^T$.

Fitted values: $0.75,3.25,4.25,6.75$. Residuals: $0.25,-0.25,-0.25,0.25$, so $SSE=0.25$. Since $\bar y=3.75$ and $SST=18.75$, $R^2=1-0.25/18.75=74/75\approx 0.9867$. With $n=4$ and $p=3$, $\hat\sigma^2=0.25/(4-3)=0.25$. This example has near-perfect fit; it is chosen so the normal equations can be checked by hand.

### 3.4 Assumptions and failure modes

- **Full column rank:** no exact linear dependence among predictors (including the intercept column). Dummy-variable traps and duplicate features make $X^TX$ singular.
- **Exogeneity:** $E[X^T\varepsilon]=0$. Omitting a relevant variable correlated with included features biases $\hat\beta$.
- **Spherical errors:** $\operatorname{Cov}(\varepsilon)=\sigma^2I$. Heteroscedasticity or autocorrelation preserves unbiasedness but invalidates the usual standard errors; use robust or generalized least squares.
- **No extrapolation guarantee:** the linear form is assumed over the relevant range of $x$.

## 4. Ridge regression

### 4.1 Objective and closed form

Ridge regression adds an $L_2$ squared penalty to the least-squares objective:

\[
\boxed{J(\beta)=(y-X\beta)^T(y-X\beta)+\lambda\|\beta\|_2^2},\qquad \lambda>0.
\]

Conventionally the intercept is not penalized; center $y$ and each feature first, or exclude the intercept column from the penalty. With $\beta$ denoting the penalized coefficients, differentiate:

\[
-2X^T(y-X\beta)+2\lambda\beta=0
\;\Longrightarrow\;
\boxed{(X^TX+\lambda I)\hat\beta_{\text{ridge}}=X^Ty},
\]

\[
\boxed{\hat\beta_{\text{ridge}}=(X^TX+\lambda I)^{-1}X^Ty}.
\]

Because $X^TX\succeq 0$, adding $\lambda I$ with $\lambda>0$ makes the matrix strictly positive definite, so it is invertible even when $X^TX$ is singular or $p>n$ (in the penalized subspace). No intercept penalization avoids shrinking predictions toward zero incorrectly.

### 4.2 Shrinkage and bias-variance view

Let $X^TX=Q\operatorname{diag}(d_1,\dots,d_p)Q^T$ with eigenvalues $d_i\ge 0$. Then

\[
\hat\beta_{\text{ridge}}=Q\operatorname{diag}\!\left(\frac{d_i}{d_i+\lambda}\right)Q^T X^Ty.
\]

The factor $d_i/(d_i+\lambda)$ lies in $[0,1)$: directions with small $d_i$ are shrunk much more strongly than directions with large $d_i$. Limits:

- $\lambda\to 0^+$: ridge tends to the least-squares solution (when it exists).
- $\lambda\to\infty$: $\hat\beta_{\text{ridge}}\to 0$ (penalized coefficients; the unpenalized intercept remains $\bar y$).
- $\lambda$ controls the effective degrees of freedom, $\operatorname{tr}(X(X^TX+\lambda I)^{-1}X^T)=\sum_i d_i/(d_i+\lambda)$, a decreasing function of $\lambda$.

For fixed $X$,

\[
E[\hat\beta_{\text{ridge}}]=(X^TX+\lambda I)^{-1}X^TX\beta,
\]

so for $\lambda>0$ the estimator is biased unless the true $\beta$ lies in the null space of the bias matrix. The variance is $\sigma^2(X^TX+\lambda I)^{-1}X^TX(X^TX+\lambda I)^{-1}$, which is smaller than the least-squares variance in the Loewner order. Thus ridge **increases bias and decreases variance**, and can give a smaller mean squared error. This is tested by official GATE DA 2026 Q37: the regularizer is $L_2$ (squared norm), it helps against overfitting (not against a model that performs badly on training data), it does not zero out negative coefficients, and its accepted statement is that it may increase bias while reducing prediction variance.

**Contrast:** Lasso uses an $L_1$ penalty $\lambda\|\beta\|_1$ and can set coefficients exactly to zero, producing sparse models. Ridge keeps all coefficients non-zero but small, and handles correlated predictors more smoothly.

### 4.3 Gradient and regularized loss for one instance

For squared loss, the gradient of the ridge objective is

\[
\nabla_\beta J=-2X^T(y-X\beta)+2\lambda\beta.
\]

For a single instance $(x,y)$ with squared loss, up to the usual constant factor, the per-instance loss is $(y-w^Tx)^2+\lambda\|w\|_2^2$. The factor $1$, $1/2$, or $1/n$ in front of each term must be read from the question; GATE DA 2026 Q55 instead uses mean absolute error for the prediction error, with a penalty weight of $0.20$.

### 4.4 GATE-style example: regularized MAE loss

This is official GATE DA 2026 Q55. A linear ridge model predicts $\hat y=w^Tx$ with $w=(-3,4)^T$. For $x=(1,2)^T$,

\[
\hat y=w^Tx=(-3)(1)+(4)(2)=-3+8=5.
\]

The true value is $y=x_1+x_2=1+2=3$, so the absolute error is $|5-3|=2$. The squared $L_2$ penalty is

\[
\|w\|_2^2=(-3)^2+4^2=9+16=25.
\]

With regularizer weight $\lambda=0.20$ on the squared norm,

\[
L=\underbrace{|\hat y-y|}_{\text{MAE}=2}+\lambda\|w\|_2^2
=2+0.20(25)=2+5=7.00.
\]

The official key accepts $6.90$ to $7.10$. The factor conventions are the only subtle point: using $\tfrac12\lambda\|w\|^2$ or dividing by the number of features gives a value outside the key range, so the intended objective is MAE plus $\lambda\|w\|_2^2$.

## 5. Logistic regression

### 5.1 Model and decision boundary

For binary classification with $y_i\in\{0,1\}$, logistic regression models

\[
P(y=1\mid x)=\sigma(w^Tx+b),\qquad \sigma(z)=\frac{1}{1+e^{-z}}.
\]

The quantity $w^Tx+b$ is the log-odds (logit):

\[
\log\frac{p(x)}{1-p(x)}=w^Tx+b.
\]

Thus the log-odds is linear in $x$, while the probability is a sigmoid. Since $\sigma(z)>0.5$ iff $z>0$, the classifier predicts class $1$ when $w^Tx+b>0$. The decision boundary is the hyperplane

\[
\boxed{w^Tx+b=0},
\]

which is linear in the features. Logistic regression is a **discriminative** model: it models $P(y\mid x)$ directly (plus a decision threshold), unlike naive Bayes, which models $P(x\mid y)$ and $P(y)$.

### 5.2 Maximum likelihood and convexity

Assuming independent observations, the likelihood is

\[
L(w,b)=\prod_{i=1}^n p_i^{y_i}(1-p_i)^{1-y_i},\qquad p_i=\sigma(w^Tx_i+b).
\]

Maximizing $L$ is the same as minimizing the negative log-likelihood (binary cross-entropy):

\[
\boxed{\ell(w,b)=-\sum_{i=1}^n\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]}.
\]

Using $\sigma'(z)=\sigma(z)(1-\sigma(z))$,

\[
\frac{\partial\ell}{\partial w}=\sum_{i=1}^n(p_i-y_i)x_i,\qquad
\frac{\partial\ell}{\partial b}=\sum_{i=1}^n(p_i-y_i).
\]

The Hessian with respect to $(w,b)$ is

\[
H=\sum_i p_i(1-p_i)\begin{pmatrix}x_i\\1\end{pmatrix}\begin{pmatrix}x_i\\1\end{pmatrix}^T\succeq 0,
\]

because $p_i(1-p_i)>0$. The objective is convex, so any local minimum is a global minimum, but there is generally **no closed-form solution**; use gradient descent, Newton/IRLS, or a convex solver. If the data are perfectly separable, the likelihood can be driven to its supremum only as $\|w\|\to\infty$; regularization or a stopping rule is needed.

### 5.3 Worked example: one gradient step

Data: $(x_1,y_1)=(1,1)$ and $(x_2,y_2)=(2,0)$. Start at $w=0$, $b=0$, so $p_1=p_2=0.5$. With learning rate $\eta=0.1$,

\[
\frac{\partial\ell}{\partial w}=(0.5-1)(1)+(0.5-0)(2)=-0.5+1=0.5,
\]

\[
\frac{\partial\ell}{\partial b}=(0.5-1)+(0.5-0)=-0.5+0.5=0.
\]

The gradient-descent updates are

\[
w\leftarrow 0-0.1(0.5)=-0.05,\qquad b\leftarrow 0-0.1(0)=0.
\]

At the new parameters, $z_1=-0.05$ and $z_2=-0.10$, so $p_1=\sigma(-0.05)\approx0.4875$ and $p_2=\sigma(-0.10)\approx0.4750$. The negative log-likelihood is

\[
\ell=-\ln(0.4875)-\ln(1-0.4750)\approx0.7185+0.6444=1.3629,
\]

down from $2\ln 2\approx1.3863$ at the start. The step is small because $\eta$ is small; this confirms the sign of the gradient update.

### 5.4 Interpretation, assumptions, and multiclass extension

- Each coefficient $w_j$ is the change in log-odds per unit increase in $x_j$ holding other features fixed; $\exp(w_j)$ is the odds ratio for a one-unit increase. For a large change $\Delta$, the odds multiply by $\exp(w_j\Delta)$.
- Assumptions: independent observations, linear log-odds, no severe multicollinearity, and a correctly specified model. Unlike LDA, logistic regression does not assume Gaussian class-conditional feature distributions or equal covariance matrices.
- **Multinomial logistic regression (softmax):** for $K$ classes, $P(y=k\mid x)=\exp(w_k^Tx+b_k)/\sum_j\exp(w_j^Tx+b_j)$; minimize the multiclass cross-entropy $-\sum_i\log P(y_i\mid x_i)$. There is a redundancy (adding a constant to all class scores leaves probabilities unchanged), so one class is often fixed as reference or a penalty is imposed.
- Evaluation should use log loss or proper scoring rules and classification metrics on held-out data; see [model evaluation](model-evaluation-bias-variance-cv.md).

## 6. Choosing among the supervised objectives

| Model | Objective (one common convention) | Closed form | Decision boundary |
|---|---|---|---|
| Simple linear regression | $\sum_i(y_i-\beta_0-\beta_1x_i)^2$ | Yes | Regression (no boundary) |
| Multiple linear regression | $\|y-X\beta\|_2^2$ | Yes, if $X^TX$ invertible | Regression (no boundary) |
| Ridge regression | $\|y-X\beta\|_2^2+\lambda\|\beta\|_2^2$ | Yes, $(X^TX+\lambda I)^{-1}X^Ty$ | Regression (no boundary) |
| Logistic regression | $-\sum_i[y_i\log p_i+(1-y_i)\log(1-p_i)]$, $p_i=\sigma(w^Tx_i+b)$ | No (convex numerical) | Linear: $w^Tx+b=0$ |

## 7. Procedure diagram

```mermaid
flowchart TD
    A[Supervised training data] --> B[Choose model family]
    B --> C[Define loss function]
    C --> D[Fit parameters by least squares or maximum likelihood]
    D --> E[Predict on validation data]
    E --> F[Choose regularization or model by cross validation]
    F --> G[Refit on training plus validation]
    G --> H[Report test error once]
```

A reusable version of this pipeline is in [the diagrams index](../../diagrams/machine-learning/README.md#supervised-learning-workflow).

## 8. Self-check (original practice, not PYQs)

1. Fit $y=\beta_0+\beta_1x$ to $(0,2),(1,3),(2,5),(3,6)$. Find $\hat\beta_0$, $\hat\beta_1$ and $R^2$.
2. For data $(1,1),(2,2),(3,4)$ with model $y=wx$, compute $\hat w$.
3. A ridge model with $w=(-1,2)^T$ predicts $\hat y=w^Tx$ at $x=(2,1)^T$. The true target is $y=x_1-x_2$. Compute the loss $|\hat y-y|+0.5\|w\|_2^2$.
4. What happens to the ridge coefficient vector as $\lambda\to\infty$, and what happens as $\lambda\to 0^+$ when $X^TX$ is singular?
5. For a logistic model with $w=1.5$, $b=-0.3$ and one feature $x$, find the decision boundary and $P(y=1\mid x=1)$.
6. Why is least squares for a model with no intercept not simply the same as the intercept model forced through $(0,0)$?

<details><summary>Show answers and short explanations</summary>

1. $n=4$, $\bar x=1.5$, $\bar y=4$; $S_{xx}=(-1.5)^2+(-0.5)^2+0.5^2+1.5^2=5$; $S_{xy}=(-1.5)(-2)+(-0.5)(-1)+(0.5)(1)+(1.5)(2)=3+0.5+0.5+3=7$. So $\hat\beta_1=7/5=1.4$ and $\hat\beta_0=4-1.4(1.5)=1.9$. Fitted values $1.9,3.3,4.7,6.1$; residuals $0.1,-0.3,0.3,-0.1$; $SSE=0.01+0.09+0.09+0.01=0.2$; $SST=4+1+0+4=9$; $R^2=1-0.2/9=0.9778$ (approximately).
2. $\sum x_iy_i=1(1)+2(2)+3(4)=1+4+12=17$; $\sum x_i^2=1+4+9=14$; $\hat w=17/14\approx1.2143$.
3. $\hat y=(-1)(2)+2(1)=0$; $y=2-1=1$; absolute error $=1$; penalty $=0.5(1+4)=2.5$; total $=3.5$.
4. As $\lambda\to\infty$, the penalized coefficients go to $0$ (the unpenalized intercept, if present, stays at $\bar y$). As $\lambda\to0^+$ with singular $X^TX$, the ridge solution tends to a minimum-norm least-squares solution rather than a unique OLS solution; at $\lambda=0$ the system $X^TX\beta=X^Ty$ has infinitely many solutions.
5. Decision boundary: $1.5x-0.3=0\Rightarrow x=0.2$. At $x=1$: $z=1.5-0.3=1.2$, so $P(y=1\mid x=1)=\sigma(1.2)=1/(1+e^{-1.2})\approx0.7685$.
6. The no-intercept model restricts the fitted line to pass through the origin. That restriction changes the normal equation to $w=\sum x_iy_i/\sum x_i^2$ and understates the slope when the true line has a non-zero intercept. Forcing the two-parameter least-squares line through the origin would instead give $\tilde\beta_1=(\sum x_iy_i)/(\sum x_i^2)$, which is a third estimator, not the OLS estimator under the model $y=wx+\varepsilon$; the two models have different assumptions and different optimal $w$.

</details>

## 9. Common GATE traps

- Using $S_{xx}$ in the through-origin slope formula; the no-intercept slope uses $\sum x_i^2$.
- Forgetting that the least-squares line passes through $(\bar x,\bar y)$; this is a quick check.
- Treating logistic regression as a regression model for continuous $y$; it is a binary classifier whose output is a probability.
- Assuming logistic regression has a closed-form solution; it does not, although the negative log-likelihood is convex.
- Calling the ridge penalty $L_1$ or saying it sets coefficients to zero; $L_1$ (lasso) does that. Ridge is $L_2$ squared and typically shrinks all coefficients.
- Ignoring the factor convention in a regularized loss: $1/2$, $1/n$, or no factor changes the numerical answer. Match the question statement.
- For ridge, thinking bias decreases; ridge increases bias and reduces variance. It is used against overfitting (high variance), not underfitting.
- For $R^2$, using the no-intercept formula carelessly; the usual decomposition requires an intercept.
- Confusing $p$ (number of parameters, including intercept) with the number of features; $E[SSE]=(n-p)\sigma^2$ uses parameters.
- Treating a high $R^2$ as proof of a good predictive model or causality; it is in-sample and can be inflated by overfitting.

## 10. Revision card

- **Simple OLS:** $\hat\beta_1=S_{xy}/S_{xx}$, $\hat\beta_0=\bar y-\hat\beta_1\bar x$, line through $(\bar x,\bar y)$.
- **Through origin:** $\hat w=\sum x_iy_i/\sum x_i^2$.
- **Multiple OLS:** $X^TX\hat\beta=X^Ty$; $\hat\beta=(X^TX)^{-1}X^Ty$ if full column rank; $H=X(X^TX)^{-1}X^T$ is symmetric idempotent with trace $p$.
- **Ridge:** $J=\|y-X\beta\|^2+\lambda\|\beta\|^2$; $\hat\beta=(X^TX+\lambda I)^{-1}X^Ty$; $L_2$, shrinks, increases bias, reduces variance.
- **Logistic:** $p=\sigma(w^Tx+b)$; logit linear; loss is negative log-likelihood; gradient $\sum(p_i-y_i)x_i$; decision boundary $w^Tx+b=0$.
- **Regression vs classification:** continuous target versus discrete label; logistic regression is classification.

## 11. Provenance

- Official GATE 2027 DA syllabus (IIT Madras): https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf
- Official GATE 2026 DA question paper (IIT Guwahati): https://gate2027.iitm.ac.in/static/doc/download/2026/QPs/DA.pdf
- Official GATE 2026 DA answer key: https://gate2027.iitm.ac.in/static/doc/download/2026/Keys/DA_Keys.pdf
- Official GATE 2025 DA question paper (IIT Roorkee): https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
- Official GATE 2025 DA answer key: https://gate2027.iitm.ac.in/static/doc/download/2025_Key/DA_Keys.pdf
- Official GATE 2024 DA question paper (IISc Bengaluru): https://gate2027.iitm.ac.in/static/doc/download/2024/DA24S1.pdf
- Official GATE 2024 DA final answer key: https://gate2027.iitm.ac.in/static/doc/download/2024/DAFinalAnswerKey.pdf
- Verified chapter PYQ map: [questions/06-machine-learning/README.md](../../questions/06-machine-learning/README.md)

PYQs mentioned: GATE DA 2026 Q37 and Q55 (ridge regression), GATE DA 2025 Q34 (least squares through the origin). The self-check questions are newly authored practice, not PYQs. The exact wording of each official question is in the paper links above.
