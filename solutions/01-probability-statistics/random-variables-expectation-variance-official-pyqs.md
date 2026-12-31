# Worked solutions — random variables, expectation and variance official PYQs

These are independently written derivations for the official question identifiers in the companion map. The original question statements and options are not reproduced; consult the linked official master papers.

## GATE 2025 DA — Session 5, Q11 (1 mark, MCQ)

**Topic:** Law of total expectation.  
For an integrable random variable (X) and conditioning variable (Y), the tower property states
\[
E[E[X\mid Y]]=E[X].
\]
The inner conditional expectation is a function of (Y); taking its expectation recovers the unconditional expectation. The official final key is **C**.

Sources: [official master paper, PDF p. 10](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=10); [official final key, PDF p. 1](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1).

## GATE 2025 DA — Session 5, Q20 (1 mark, MCQ)

**Topic:** Mean, covariance and variance under an affine transformation.  
Let (X=aZ+b), where (E[Z]=0) and (\operatorname{Var}(Z)=1). Then
\[
E[X]=b,\qquad X-E[X]=aZ,
\]
and
\[
E[(X-E[X])Z]=aE[Z^2]=a,\qquad
E[(X-E[X])^2]=a^2.
\]
Using the paper's conditions gives (b=1), (a=-2), and variance (a^2=4). Thus the ordered pair is (a=-2,b=1); the official final key is **A**.

Sources: [official master paper, PDF p. 13](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=13); [official final key, PDF p. 1](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1).

## GATE 2025 DA — Session 5, Q36 (2 marks, MCQ)

**Topic:** Moments and variance of a squared standard-normal variable.  
If (Z\sim N(0,1)) and (Y=Z^2), then the standard-normal moments are (E[Z^2]=1) and (E[Z^4]=3). Therefore
\[
E[Y]=1,\qquad E[Y^2]=3,
\]
so
\[
\operatorname{Var}(Y)=E[Y^2]-(E[Y])^2=3-1=2.
\]
The official final key is **B**.

Sources: [official master paper, PDF p. 19](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=19); [official final key, PDF p. 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2).

## GATE 2026 DA — Session 8, Q44 (2 marks, MCQ)

**Topic:** Variance of a product of independent random variables.  
Let (X\sim\operatorname{Bernoulli}(0.3)), (Y\sim N(0,100)), independently, and set (W=(2X-1)Y). Since (X\in\{0,1\}),
\[
(2X-1)^2=1
\]
for every possible value of (X). Also (E[Y]=0), so (E[W]=E[2X-1]E[Y]=0). Independence gives
\[
E[W^2]=E[(2X-1)^2]E[Y^2]=1\cdot100=100.
\]
Hence
\[
\operatorname{Var}(W)=E[W^2]-(E[W])^2=100.
\]
The official final key is **A**.

Sources: [official master paper, PDF p. 29](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=29); [official final key, PDF p. 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2).

## Source and integrity note

Question identifiers and mathematical setup were checked against official master papers. Session, question type, marks and accepted key were checked against the organising institutes' final answer keys. The solutions above are original derivations, not copied official explanations. No new practice question is labelled as a PYQ.
