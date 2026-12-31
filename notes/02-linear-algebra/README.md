# Linear Algebra — GATE DA Complete Chapter Notes

**Syllabus alignment:** GATE 2027 DA Section 2. These notes cover vector spaces and subspaces; linear dependence and independence; matrices; projection, orthogonal, idempotent and partition matrices; quadratic forms; linear systems and Gaussian elimination; eigenvalues and eigenvectors; determinants; rank and nullity; projections; LU decomposition; and singular-value decomposition (SVD).

**Notation:** Unless stated otherwise, matrices and vectors are real. (A^T) denotes transpose, (A^{-1}) inverse, (I_n) the (n\times n) identity, and (\operatorname{rank}(A)) the dimension of the column space.

## 1. Scalars, vectors, matrices and basic operations

A scalar is a single number. A vector in (\mathbb R^n) is an ordered list (x=(x_1,\ldots,x_n)^T). A matrix (A\in\mathbb R^{m\times n}) represents a linear map from (\mathbb R^n) to (\mathbb R^m).

### 1.1 Operations and dimensions

- Addition is defined only for matrices of equal dimensions: ((A+B)_{ij}=a_{ij}+b_{ij}).
- Scalar multiplication: ((cA)_{ij}=ca_{ij}).
- Matrix product: if (A\in\mathbb R^{m\times n}) and (B\in\mathbb R^{n\times p}), then (AB\in\mathbb R^{m\times p}), with ((AB)_{ij}=\sum_{k=1}^n a_{ik}b_{kj}).
- Matrix multiplication is associative and distributive, but generally not commutative: (AB\ne BA).
- Transpose reverses product order: ((AB)^T=B^TA^T).
- For compatible vectors, (x^Ty) is the dot product and (\|x\|_2=\sqrt{x^Tx}).

**Dimension check:** Before multiplying, verify the inner dimensions. The number of columns of the left matrix must equal the number of rows of the right matrix.

### 1.2 Worked product

Let (A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}), (B=\begin{pmatrix}3&1\\2&4\end{pmatrix}). Then
[
AB=\begin{pmatrix}1(3)+2(2)&1(1)+2(4)\\0(3)-1(2)&0(1)-1(4)\end{pmatrix}
=\begin{pmatrix}7&9\\-2&-4\end{pmatrix}.
]
Reversing the order gives (BA=\begin{pmatrix}3&5\\2&0\end{pmatrix}), so (AB\ne BA).

## 2. Vector spaces, subspaces, span and basis

A vector space (V) over a field (here usually (\mathbb R)) is a set with vector addition and scalar multiplication satisfying closure, associativity, commutativity of addition, additive identity/inverses, scalar identity, and distributive laws.

### 2.1 Subspace test

A nonempty subset (W\subseteq V) is a subspace if, for all (u,v\in W) and scalars (a,b),
[
au+bv\in W.
]
This single closure test includes closure under addition and scalar multiplication. Every subspace must contain the zero vector.

**Fast rejection tests:** If the set does not contain zero, it is not a subspace. If it is defined by a non-homogeneous equation such as (x_1+x_2=1), it is not a subspace. The solution set of a homogeneous linear system (Ax=0) is always a subspace (the null space).

Example: (W=\{(x,y,z):x+2y-z=0\}\) is a subspace because it is the null space of ([1\ 2\ -1]). The set (x+2y-z=4) is not a subspace because it excludes the origin.

### 2.2 Span, linear combinations and basis

The span of vectors (v_1,\ldots,v_k) is
[
\operatorname{span}\{v_1,\ldots,v_k\}
=\left\{\sum_{i=1}^k c_iv_i:c_i\in\mathbb R\right\}.
]
It is the smallest subspace containing those vectors. A set spans (V) if every vector in (V) is a linear combination of the set.

A set is linearly independent if
[
c_1v_1+\cdots+c_kv_k=0
\quad\Longrightarrow\quad c_1=\cdots=c_k=0.
]
Otherwise it is dependent. A basis is a linearly independent spanning set. Every basis of a finite-dimensional vector space has the same number of elements; this number is the dimension.

**Matrix test:** Put the vectors as columns of (A=[v_1\ \cdots\ v_k]). They are independent iff (Ax=0) has only the trivial solution, equivalently iff (\operatorname{rank}(A)=k). They span (\mathbb R^m) iff (\operatorname{rank}(A)=m).

### 2.3 Worked independence test

Take (v_1=(1,0,1)^T), (v_2=(0,1,1)^T), (v_3=(1,1,2)^T). Since (v_3=v_1+v_2), the three vectors are dependent. The first two are independent, so they form a basis for their span, which is a two-dimensional plane in (\mathbb R^3).

## 3. Rank, nullity and the four fundamental subspaces

For (A\in\mathbb R^{m\times n}):
- Column space (\mathcal C(A)\subseteq\mathbb R^m): span of columns.
- Row space (\mathcal C(A^T)\subseteq\mathbb R^n): span of rows.
- Null space (\mathcal N(A)=\{x:Ax=0\}\subseteq\mathbb R^n).
- Left null space (\mathcal N(A^T)\subseteq\mathbb R^m).

The rank is the dimension of the column space and row space. The nullity is (\dim\mathcal N(A)). Rank–nullity:
[
\boxed{\operatorname{rank}(A)+\operatorname{nullity}(A)=n.}
]
For an (m\times n) matrix, (\operatorname{rank}(A)\le\min(m,n)).

**Consequences for (Ax=b):**
- Consistent iff (\operatorname{rank}(A)=\operatorname{rank}([A\ b])).
- If consistent, there is a unique solution iff rank (=n).
- If consistent and rank (<n), infinitely many solutions (free variables).
- If rank (=m=n), the square matrix is invertible.

### 3.1 Row reduction

Elementary row operations preserve the solution set and rank:
1. Swap two rows.
2. Multiply a row by a nonzero scalar.
3. Add a multiple of one row to another.

Gaussian elimination produces row-echelon form; Gauss–Jordan elimination continues to reduced row-echelon form. Pivot columns identify a basis of the column space in the **original** matrix; non-pivot columns correspond to free variables.

Worked system:
[
x+y+z=4,quad 2x+y+3z=9,quad x-y+z=2.
]
Subtract twice the first equation from the second: (-y+z=1). Subtract the first from the third: (-2y=-2), so (y=1). Then (z=2), and (x=1). The unique solution is ((1,1,2)). Substitution gives (1+1+2=4), (2+1+6=9), (1-1+2=2).

## 4. Determinants and invertibility

The determinant is defined for square matrices. For (2\times2),
[
\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc.
]
For larger matrices, use cofactor expansion or row reduction (tracking row-operation effects).

Key properties:
- (A) is invertible iff (\det(A)\ne0) iff rank (=n) iff nullity (=0).
- (\det(AB)=\det(A)\det(B)); (\det(A^T)=\det(A)).
- Swapping rows changes the sign; multiplying a row by (c) multiplies determinant by (c); adding a multiple of one row to another leaves it unchanged.
- A triangular matrix has determinant equal to the product of diagonal entries.
- Eigenvalues counted with algebraic multiplicity multiply to (\det(A)) and sum to (\operatorname{tr}(A)).

For (A=\begin{pmatrix}2&1\\4&3\end{pmatrix}), determinant (=6-4=2\ne0), hence invertible, and
[
A^{-1}=\frac12\begin{pmatrix}3&-1\\-4&2\end{pmatrix}.
]

## 5. Eigenvalues, eigenvectors and diagonalisation

A nonzero vector (v) is an eigenvector of square (A) with eigenvalue (\lambda) if (Av=\lambda v). Rearranging,
[
(A-\lambda I)v=0.
]
A nonzero solution exists iff
[
\boxed{\det(A-\lambda I)=0,}
]
the characteristic equation. For each eigenvalue, its eigenspace is (\mathcal N(A-\lambda I)).

For a (2\times2) matrix, the characteristic polynomial is
[
\lambda^2-\operatorname{tr}(A)\lambda+\det(A)=0.
]
Eigenvalues are not generally the diagonal entries unless the matrix is triangular or diagonal.

### 5.1 Worked eigenpair example

Let (A=\begin{pmatrix}2&1\\1&2\end{pmatrix}). Then
[
\det(A-\lambda I)=(2-\lambda)^2-1
=(\lambda-3)(\lambda-1).
]
For (\lambda=3), solving ((A-3I)v=0) gives (v_1=v_2), so one eigenvector is ((1,1)^T). For (\lambda=1), (v_1=-v_2), so one eigenvector is ((1,-1)^T). Check: (A(1,1)^T=(3,3)^T) and (A(1,-1)^T=(1,-1)^T).

### 5.2 Important eigenvalue facts

- Similar matrices have the same characteristic polynomial and eigenvalues.
- A real symmetric matrix has real eigenvalues and an orthonormal eigenbasis.
- Eigenvectors belonging to distinct eigenvalues are linearly independent.
- (A) is diagonalizable iff it has (n) linearly independent eigenvectors: (A=PDP^{-1}).
- A matrix with (n) distinct eigenvalues is diagonalizable; repeated eigenvalues require checking eigenspace dimensions.
- For triangular (A), eigenvalues are its diagonal entries.
- If (A) is invertible, eigenvalues of (A^{-1}) are (1/\lambda_i); eigenvalues of (A^k) are (\lambda_i^k).

## 6. Orthogonality and projections

Vectors (u,v) are orthogonal if (u^Tv=0). A set is orthonormal if each vector has unit norm and distinct vectors are mutually orthogonal. For an orthonormal matrix (Q), (Q^TQ=QQ^T=I), so (Q^{-1}=Q^T).

### 6.1 Projection onto a vector

For nonzero (u), the projection of (x) onto the line spanned by (u) is
[
\operatorname{proj}_u(x)=\frac{u^Tx}{u^Tu}u.
]
If (u) is unit length, this becomes (uu^Tx).

### 6.2 Projection onto a column space

If columns of (A\in\mathbb R^{m\times k}) are independent, the orthogonal projector onto (\mathcal C(A)) is
[
\boxed{P=A(A^TA)^{-1}A^T.}
]
It is symmetric and idempotent: (P^T=P), (P^2=P). The residual (r=x-Px) is orthogonal to every column of (A), i.e. (A^Tr=0).

If columns of (Q) are orthonormal, (P=QQ^T). If (A) is rank-deficient, use the Moore–Penrose pseudoinverse: (P=AA^+\) (equivalently (A(A^TA)^+A^T)).

**Least squares connection:** The fitted vector (\hat b=Pb) is the closest vector in the column space of (A) to (b). The residual (b-\hat b) is perpendicular to that space, yielding the normal equations (A^T(Ax-b)=0).

## 7. Special matrices in the syllabus

### 7.1 Orthogonal matrices

A square matrix (Q) is orthogonal if (Q^TQ=I). Its columns and rows form orthonormal bases. It preserves Euclidean length and inner products:
[
\|Qx\|_2=\|x\|_2,\qquad (Qx)^T(Qy)=x^Ty.
]
Also (Q^{-1}=Q^T), and (\det(Q)=\pm1).

### 7.2 Idempotent matrices

A square matrix (P) is idempotent if (P^2=P). Its eigenvalues can only be 0 or 1 because (\lambda^2=\lambda). Its trace and determinant satisfy (\operatorname{tr}(P)=\operatorname{rank}(P)) and (\det(P)\in\{0,1\}). An idempotent matrix need not be symmetric; symmetry makes it an orthogonal projector.

### 7.3 Projection matrices

An orthogonal projection matrix satisfies both (P^2=P) and (P^T=P). A general (oblique) projection is idempotent but may not be symmetric. For any projection, the vector space decomposes into image and null space, with intersection ({0}).

### 7.4 Partition matrices

A partition matrix (in the common GATE convention) is a matrix whose entries are 0 or 1, with exactly one 1 in each row and each column. It is a permutation matrix: (P^TP=PP^T=I), (P^{-1}=P^T), and it permutes coordinates. Check the exact convention in a question because some texts use “partition matrix” for related block-partition structures.

## 8. Quadratic forms and definiteness

A quadratic form is (q(x)=x^TAx), where (A) can be taken symmetric because
[
x^TAx=x^T\left(\frac{A+A^T}{2}\right)x.
]
A symmetric matrix (A) is:
- positive definite (PD) if (x^TAx>0) for all nonzero (x);
- positive semidefinite (PSD) if (x^TAx\ge0);
- negative definite/semidefinite if the corresponding inequalities are negative/nonpositive;
- indefinite if it takes both positive and negative values.

For symmetric (A), PD iff all eigenvalues are positive; PSD iff all eigenvalues are nonnegative. For a (2\times2) symmetric matrix (\begin{pmatrix}a&b\\b&c\end{pmatrix}), PD iff (a>0) and (ac-b^2>0). For general symmetric matrices, Sylvester's criterion says all leading principal minors must be positive for PD.

Example: (A=\begin{pmatrix}2&0\\0&-1\end{pmatrix}) gives (q(x,y)=2x^2-y^2). At ((1,0)), (q=2>0); at ((0,1)), (q=-1<0); hence indefinite.

**Optimization connection:** A stationary point of a twice-differentiable function is a local minimum when its Hessian is PD, a local maximum when ND, and a saddle can occur when the Hessian is indefinite. PSD alone is inconclusive for a strict minimum.

## 9. LU decomposition

LU factorisation writes (A=LU), where (L) is lower triangular (often unit diagonal) and (U) is upper triangular. Gaussian elimination multipliers populate (L); the resulting echelon matrix is (U).

To solve (Ax=b):
1. Factor (A=LU).
2. Solve (Ly=b) by forward substitution.
3. Solve (Ux=y) by back substitution.

If pivoting is required, use (PA=LU), where (P) is a permutation matrix. Not every matrix admits an unpivoted LU factorisation with nonzero pivots. Pivoting improves numerical stability and avoids division by zero.

For (L=\begin{pmatrix}1&0\\2&1\end{pmatrix}), (U=\begin{pmatrix}3&1\\0&4\end{pmatrix}), (b=(5,10)^T): solve (Ly=b): (y_1=5), (2y_1+y_2=10\Rightarrow y_2=0). Then (Ux=y): (4x_2=0\Rightarrow x_2=0), (3x_1+x_2=5\Rightarrow x_1=5/3).

## 10. Singular-value decomposition (SVD)

Every real (m\times n) matrix has an SVD:
[
\boxed{A=U\Sigma V^T}
]
where (U\in\mathbb R^{m\times m}) and (V\in\mathbb R^{n\times n}) are orthogonal, and (\Sigma\) is rectangular diagonal with nonnegative singular values (\sigma_1\ge\cdots\ge\sigma_r>0) followed by zeros. The number of positive singular values is rank (r).

- Columns of (V) are eigenvectors of (A^TA); (\sigma_i^2) are its eigenvalues.
- Columns of (U) are eigenvectors of (AA^T).
- (\|A\|_2=\sigma_1); the Frobenius norm satisfies (\|A\|_F^2=\sum_i\sigma_i^2).
- The pseudoinverse is (A^+=V\Sigma^+U^T), where each nonzero singular value is replaced by its reciprocal.
- The best rank-(k) approximation in spectral and Frobenius norm is obtained by retaining the top (k) singular values (Eckart–Young theorem).

**PCA connection:** For centred data matrix (X), right singular vectors of (X) are principal directions; squared singular values divided by the appropriate sample-size convention give variance along those directions. Always check whether a problem uses (n) or (n-1) for covariance scaling.

## 11. Numerical stability and conditioning

Exact algebra and floating-point computation are different. A matrix can be invertible but ill-conditioned. The 2-norm condition number is
[
\kappa_2(A)=\frac{\sigma_{\max}(A)}{\sigma_{\min}(A)}
]
for full-rank square (A). A large condition number means small input or rounding errors can produce large solution errors. Prefer pivoted elimination or QR/SVD methods over explicitly computing (A^{-1}) for numerical solving.

## 12. GATE problem-solving checklist

1. Write matrix dimensions before multiplying.
2. For subspaces, test zero and closure; homogeneous systems define subspaces.
3. For independence, form a column matrix and row-reduce; count pivots.
4. For (Ax=b), compare ranks of (A) and augmented matrix.
5. For square invertibility, use determinant, rank, or null space equivalently.
6. For eigenpairs, solve the characteristic equation, then find each eigenspace and verify (Av=\lambda v).
7. For a projection, verify symmetry and idempotence if it is orthogonal.
8. For quadratic forms, use eigenvalue signs or Sylvester's criterion.
9. For LU, state whether pivoting is needed.
10. For SVD, distinguish singular values (\sigma_i) from eigenvalues (\sigma_i^2) of (A^TA).

## 13. Common errors and boundary cases

- A nonzero determinant is only defined for square matrices; rectangular matrices are not invertible in the ordinary two-sided sense.
- (AB=0) does not imply (A=0) or (B=0).
- Independent vectors need not be orthogonal.
- Pairwise orthogonal nonzero vectors are independent, but the converse is false.
- A system with fewer equations than unknowns can still be inconsistent; compare ranks.
- Repeated eigenvalues do not automatically imply non-diagonalizability.
- A real matrix can have complex eigenvalues; real symmetric matrices cannot.
- Idempotent does not imply symmetric; symmetric idempotent is an orthogonal projector.
- (A^TA) is always PSD, since (x^TA^TAx=\|Ax\|^2\ge0).
- A singular matrix has at least one zero singular value; a full-column-rank tall matrix can have all (n) singular values positive.
- A square matrix is orthogonal only if its columns are orthonormal; (A^TA=I) is the direct test.
- In row reduction, pivot columns of the original matrix—not the reduced matrix—give a column-space basis.

## 14. Formula sheet

| Topic | Core result |
|---|---|
| Rank–nullity | (\operatorname{rank}(A)+\operatorname{nullity}(A)=n) |
| Consistency | (\operatorname{rank}(A)=\operatorname{rank}([A\ b])) |
| Invertibility | (\det(A)\ne0\iff\operatorname{rank}(A)=n\) |
| Eigenvalues | (\det(A-\lambda I)=0) |
| Trace/determinant | Sum/product of eigenvalues, with multiplicity |
| Orthogonal matrix | (Q^TQ=I, Q^{-1}=Q^T) |
| Orthogonal projector | (P^T=P, P^2=P) |
| Projection onto columns | (P=A(A^TA)^{-1}A^T), full column rank |
| Quadratic form | (q(x)=x^TAx), use symmetric part |
| LU solve | (Ax=b\Rightarrow Ly=b, Ux=y) |
| SVD | (A=U\Sigma V^T) |
| Singular values | Square roots of eigenvalues of (A^TA) |

## 15. Self-review prompts (not PYQs)

1. Give a one-line proof that the null space of (A) is a subspace.
2. If (A\) is (4\times6) and rank 3, find nullity and the dimension of the left null space.
3. State the exact rank conditions for zero, one and infinitely many solutions of (Ax=b).
4. Explain why a symmetric idempotent matrix is an orthogonal projector.
5. For a symmetric matrix with eigenvalues (-2,0,5), classify its quadratic form.
6. State how the singular values of (A) relate to eigenvalues of (A^TA).

<details><summary>Show concise answers</summary>

1. If (u,v\in\mathcal N(A)), then (Au=Av=0); hence (A(au+bv)=aAu+bAv=0), so (au+bv\in\mathcal N(A)), and zero is included.
2. Nullity (=6-3=3); left-nullity (=4-3=1).
3. Inconsistent if augmented rank exceeds coefficient rank; unique if consistent and rank equals number of unknowns; infinitely many if consistent and rank is smaller than number of unknowns.
4. Symmetry makes the residual perpendicular to the image, and idempotence means applying the map twice has the same effect as once; these are the defining properties of orthogonal projection.
5. Indefinite: the form takes negative and positive values.
6. Singular values are the nonnegative square roots of the eigenvalues of (A^TA), including zeros.

</details>

## 16. Sources and scope

- Official GATE 2027 syllabus (IIT Madras): https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf
- Linear algebra definitions and theorems should be checked against a standard text such as Gilbert Strang, *Introduction to Linear Algebra*, or David C. Lay, Steven R. Lay and Judi J. McDonald, *Linear Algebra and Its Applications*. The official syllabus, not any textbook, determines examinable scope.

This is a notes chapter. Official PYQs, answer-key claims, question banks, quizzes and diagrams are intentionally outside this work package.
