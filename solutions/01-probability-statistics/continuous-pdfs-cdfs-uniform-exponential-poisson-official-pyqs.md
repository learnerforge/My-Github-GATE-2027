# Day 8 — worked solutions for official continuous-distribution PYQs

These are independently written derivations for the official questions listed in the [Day 8 PYQ map](../../questions/01-probability-statistics/continuous-pdfs-cdfs-uniform-exponential-poisson-pyq-map.md). Original question statements are not reproduced.

## GATE 2025 DA, Session 5, Q21 — 1-mark MCQ

The official paper specifies an exponential random variable with P(X>=2)=0.25 and asks for its rate parameter.

For rate lambda, the survival function is P(X>=x)=e^(-lambda*x) for x>=0. Therefore,

e^(-2lambda)=0.25=1/4.

Taking natural logarithms:

-2lambda=ln(1/4)=-ln 4, so lambda=(ln 4)/2=ln 2.

This matches official final-key option A. Source: [official paper, p. 14](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=14); [official final key, p. 1](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=1).

## GATE 2025 DA, Session 5, Q41 — 2-mark MCQ

The official paper defines Y=floor(X) for an exponential X with mean 1/ln(10), and gives P(Y=ell)=q^ell(1-q) for positive integer ell. It asks for q.

The exponential rate is the reciprocal of the mean: lambda=ln 10.

For positive integer ell,

P(Y=ell)=P(ell<=X<ell+1).

Using the exponential survival function:

P(Y=ell)=P(X>=ell)-P(X>=ell+1)
=e^(-lambda*ell)-e^(-lambda*(ell+1))
=e^(-lambda*ell)(1-e^(-lambda)).

Thus q=e^(-lambda)=e^(-ln 10)=0.1. This matches official final-key option A.

Source: [official paper, p. 21](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=21); [official final key, p. 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2).

## GATE 2026 DA, Session 8, Q45 — 2-mark MCQ

The official paper gives the limit

L=lim_(n->infinity) sum_(k=0)^n e^(-n)n^k/k!.

For N_n~Poisson(n), the sum is P(N_n<=n). The Poisson mean and variance are both n. Standardize:

Z_n=(N_n-n)/sqrt(n).

As n grows, the standardized Poisson variable converges in distribution to a standard normal (normal approximation/CLT for Poisson counts). The event N_n<=n becomes Z_n<=0. Hence

L -> Phi(0)=1/2.

This matches official final-key option A. Source: [official paper, p. 29](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=29); [official final key, p. 2](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=2).

## Verification boundary

Question identifiers and mathematical setups were read from the official master papers. Session, type, marks and final-key options were checked against the official organising-institute final keys. No question text, identifier or answer has been inferred from a third-party question bank.
