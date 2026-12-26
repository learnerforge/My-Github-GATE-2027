# GATE DA 2025 — Q61 — Expected number of black balls
**Source:** Official GATE 2025 DA paper, Q61, page 32: https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf
There are 10 black and 5 white balls, with replacement. Each draw is an independent Bernoulli trial with p=10/15=2/3 for black.
Let I_i be 1 if draw i is black and 0 otherwise. S_100=Σ I_i.
By linearity of expectation, E[S_100]=Σ E[I_i]=100×(2/3)=200/3≈66.6667.
Rounded to one decimal place: **66.7**.
Verification: independently derived; final-key comparison pending.