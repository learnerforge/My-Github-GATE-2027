# Step-by-step solutions — official GATE DA random-variable PYQs

These are original derivations for the official question identifiers in the companion [PYQ map](../../questions/01-probability-statistics/random-variables-expectation-variance-pyq-map.md). The question statements and options are not reproduced; consult the official master papers for exact wording and figures.

## GATE 2025 DA — Session 5, Q11 (1 mark, MCQ)

**Concept:** law of total expectation (tower property).

For an integrable random variable (X) and a conditioning variable (Y),
\[
E[E[X\mid Y]]=E[X].
\]

For a discrete (Y), expand the outer expectation:
\[
E[E[X\mid Y]]
=\sum_y E[X\mid Y=y]P(Y=y).
\]
Expand each conditional mean:
\[
=\sum_y\left(\sum_x xP(X=x\mid Y=y)\right)P(Y=y)
=\sum_x x\sum_y P(X=x,Y=y).
\]
The events \\(Y=y\\) partition the sample space, so the inner sum is (P(X=x)). Thus
\[
E[E[X\mid Y]]=\sum_x xP(X=x)=E[X].
\]

**Answer:** option **C**, matching the official final key.

**Common trap:** (E[X\mid Y]) is generally a random variable (a function of (Y)), not a fixed number. The outer expectation averages that random conditional mean.

**Edge condition:** the tower property is used when (X) is integrable. For a conditioning event of probability zero, the elementary ratio definition (E[X\mid Y=y]) is not directly defined; conditional-expectation theory handles this through almost-sure equivalence.

Sources: [official IIT Roorkee master paper, PDF p. 10](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=10); [official final key, PDF p. 1](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1).

## GATE 2025 DA — Session 5, Q20 (1 mark, MCQ)

**Concept:** affine transformation of a standard normal variable.

Let
\[
X=aZ+b,\qquad E[Z]=0,\qquad E[Z^2]=\operatorname{Var}(Z)=1.
\]

**Step 1 — use the mean condition.**
\[
E[X]=aE[Z]+b=b.
\]
The given mean is 1, hence (b=1).

**Step 2 — centre the affine variable.**
\[
X-E[X]=aZ+b-b=aZ.
\]

**Step 3 — use the cross-moment condition.**
\[
E[(X-E[X])Z]=E[aZ^2]=aE[Z^2]=a.
\]
The supplied value is (-2), so (a=-2).

**Step 4 — verify the variance condition independently.**
\[
E[(X-E[X])^2]=E[a^2Z^2]=a^2E[Z^2]=(-2)^2=4.
\]
This agrees with the third supplied condition.

Therefore ((a,b)=(-2,1)).

**Answer:** option **A**, matching the official final key.

**Common traps:** the scale coefficient is (-2), but the variance is (a^2=4), not (-2) or (-4). Since (E[Z]=0), the cross-moment (E[(X-E[X])Z]) is also (operatorname{Cov}(X,Z)).

Sources: [official IIT Roorkee master paper, PDF p. 13](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=13); [official final key, PDF p. 1](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1).

## GATE 2025 DA — Session 5, Q36 (2 marks, MCQ)

**Concept:** moments of the square of a standard normal variable.

The standardisation in the official question gives (Z\sim N(0,1)), and the target variable is (Y=Z^2).

For a standard normal variable,
\[
E[Z^2]=1,\qquad E[Z^4]=3.
\]
These are the second and fourth central moments of (N(0,1)). They can also be obtained from the normal moment recursion (E[Z^{2k}]=(2k-1)E[Z^{2k-2}]), starting with (E[Z^0]=1).

**Step 1 — mean of the square.**
\[
E[Y]=E[Z^2]=1.
\]

**Step 2 — second moment of the square.**
\[
E[Y^2]=E[Z^4]=3.
\]

**Step 3 — variance.**
\[
\operatorname{Var}(Y)=E[Y^2]-(E[Y])^2=3-1=2.
\]

**Answer:** option **B**, matching the official final key.

**Common trap:** (Y=Z^2) is not standard normal. Its mean is 1, and its variance is 2 (equivalently, it has a chi-square distribution with one degree of freedom).

Sources: [official IIT Roorkee master paper, PDF p. 19](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=19); [official final key, PDF p. 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2).

## GATE 2026 DA — Session 8, Q44 (2 marks, MCQ)

**Concept:** variance of a product involving independent random variables.

Let
\[
X\sim\operatorname{Bernoulli}(0.3),\qquad
Y\sim N(0,100),\qquad X\perp Y,
\]
and define (W=(2X-1)Y).

**Step 1 — use the Bernoulli support, not an approximation.**

Since (X\in\{0,1\}):
- if (X=0), then (2X-1=-1);
- if (X=1), then (2X-1=+1).

Therefore
\[
(2X-1)^2=1
\]
for every possible outcome, so (E[(2X-1)^2]=1).

**Step 2 — find the mean.**

Independence and (E[Y]=0) give
\[
E[W]=E[2X-1]E[Y]=(2(0.3)-1)\cdot0=0.
\]

**Step 3 — find the second moment.**

By independence,
\[
E[W^2]
=E[(2X-1)^2Y^2]
=E[(2X-1)^2]E[Y^2].
\]
A zero-mean normal variable with variance 100 has (E[Y^2]=100). Hence
\[
E[W^2]=1\cdot100=100.
\]

**Step 4 — compute variance.**
\[
\operatorname{Var}(W)=E[W^2]-(E[W])^2=100-0=100.
\]

**Answer:** option **A**, matching the official final key.

**Independent check:** conditional on either value of (X), (W) is either (Y) or (-Y). Both have mean 0 and variance 100 because (Y) is symmetric about zero. The unconditional variance is therefore also 100.

**Common traps:** do not replace (E[(2X-1)^2]) by ((E[2X-1])^2); expectation of a square is not the square of an expectation. Independence is what permits factorising (E[(2X-1)^2Y^2]). The fact that (Y) has zero mean alone does not justify that factorisation.

Sources: [official IIT Guwahati master paper, PDF p. 29](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=29); [official final key, PDF p. 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2).

## Final-key cross-check record

| Official question | Independently derived result | Official final key | Cross-check |
|---|---|---|---|
| 2025 DA S5 Q11 | (E[E[X\mid Y]]=E[X]) | C | Match |
| 2025 DA S5 Q20 | ((a,b)=(-2,1)) | A | Match |
| 2025 DA S5 Q36 | (\operatorname{Var}(Z^2)=2) | B | Match |
| 2026 DA S8 Q44 | (\operatorname{Var}((2X-1)Y)=100) | A | Match |

**Pending official-key cross-checks:** none for the four mappings above. Question identifiers and mathematical setups were checked against the official master papers; session, type, marks and accepted answer were checked against the organising institutes' final answer keys. The solutions are independently written and are not copied official explanations.
