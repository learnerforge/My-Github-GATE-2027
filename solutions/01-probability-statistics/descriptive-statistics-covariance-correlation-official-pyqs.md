# Worked official GATE DA PYQ — descriptive statistics, covariance and correlation

This file contains an original derivation for an official question identifier. It does not reproduce the full question statement.

## GATE 2025 DA — Session 5, Q60

- Marks: 2
- Type: NAT
- Concept: covariance matrix; variance of a projection; maximum eigenvalue.
- Official master paper: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=32
- Official final answer key: https://gate2026.iitg.ac.in/doc/download/2025_Key/DA_Keys.pdf#page=2
- Official accepted range: 100–100.

### Derivation

Let the centred observation vectors be \(x^{(1)},\ldots,x^{(n)}\), with
\[
\sum_{i=1}^n x^{(i)}=0.
\]
Under the covariance convention used in the question, the covariance matrix is
\[
\Sigma=\frac1n\sum_{i=1}^n x^{(i)}x^{(i)T}.
\]
For a unit vector \(u\), the variance along the projected direction is
\[
\frac1n\sum_{i=1}^n(u^Tx^{(i)})^2
=\frac1n\sum_i u^Tx^{(i)}x^{(i)T}u
=u^T\Sigma u.
\]
For symmetric covariance matrix \(\Sigma\), the Rayleigh quotient result gives
\[
\max_{u^Tu=1}u^T\Sigma u=\lambda_{\max}(\Sigma).
\]
The eigenvalues are specified as \(\lambda_i=100^{2-i}\), for \(i=1,\ldots,100\). Since the base 100 is greater than 1, the largest value occurs at \(i=1\):
\[
\lambda_{\max}=100^{2-1}=100.
\]
Therefore the required maximum projected variance is **100**, matching the official final answer-key range 100–100.

### Why this method is valid

1. The observations are centred, so the projection has mean zero.
2. The vector \(u\) is constrained to have unit Euclidean norm.
3. A covariance matrix is symmetric positive semidefinite, so its eigenvalues are real and non-negative.
4. The Rayleigh quotient maximum over unit vectors equals the largest eigenvalue.
5. The divisor is \(n\) as represented in the question's expression. Do not replace it by \(n-1\), which would rescale the covariance matrix and its eigenvalues.

### GATE trap

Do not select the smallest eigenvalue or sum the eigenvalues. The question asks for variance in the direction of maximum variance, hence the largest eigenvalue.

## Original practice — not an official PYQ

Let a centred two-dimensional dataset have covariance matrix
\[
\Sigma=\begin{pmatrix}8&2\\2&5\end{pmatrix}.
\]
Find the maximum variance of a unit projection.

**Solution:** The characteristic equation is
\[
(8-\lambda)(5-\lambda)-4=0
\Rightarrow \lambda^2-13\lambda+36=0.
\]
Thus \(\lambda=(13\pm\sqrt{25})/2\), giving eigenvalues 9 and 4. The maximum projected variance is **9**. This is an original practice problem, not a GATE PYQ.
