# Counting — worked solutions for official GATE DA PYQs

**Source policy:** The question statements are not reproduced here. Open the linked official master paper for exact wording, figures and options. Session, question type, marks and answer are checked against the official final key.

## GATE 2026 DA — Session 8

### Q19 — non-empty subsets and parity

- **Paper:** [IIT Guwahati official DA master paper, page 13](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=13)
- **Official key:** [DA final answer key, page 1](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)
- **Metadata:** 1 mark, MCQ. **Key: C.**

A product is even if at least one selected element is even. It is easier to count the complement: subsets containing only odd numbers.

There are 1013 odd numbers in ({1,2,\ldots,2026}).

\[
\begin{aligned}
N_{\text{all non-empty}}&=2^{2026}-1,\\
N_{\text{non-empty, all odd}}&=2^{1013}-1.
\end{aligned}
\]

Therefore,

\[
\begin{aligned}
P(\text{even product})
&=1-\frac{2^{1013}-1}{2^{2026}-1}\\
&=\frac{2^{2026}-2^{1013}}{2^{2026}-1}\\
&=\frac{2^{1013}(2^{1013}-1)}{2^{2026}-1}.
\end{aligned}
\]

This is option C. The empty subset is excluded from both counts.

### Q20 — positive vs non-negative integer solutions

- **Paper:** [IIT Guwahati official DA master paper, page 13](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=13)
- **Official key:** [DA final answer key, page 1](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)
- **Metadata:** 1 mark, MCQ. **Key: A.**

The equation is

\[
n_1+n_2+n_3+n_4=20.
\]

For non-negative integer solutions, stars and bars gives

\[
N_{\geq0}={20+4-1\choose4-1}={23\choose3}.
\]

For positive solutions, set (m_i=n_i-1\). Then

\[
m_1+m_2+m_3+m_4=16,\qquad m_i\geq0.
\]

Thus,

\[
N_{>0}={16+4-1\choose4-1}={19\choose3}.
\]

Under the question's random-solution interpretation (uniform selection over the non-negative integer solutions), the required probability is

\[
P(\text{all positive})=
\frac{N_{>0}}{N_{\geq0}}
=\frac{{19\choose3}}{{23\choose3}}.
\]

This is option A.

**Modelling note:** the ratio assumes every non-negative integer solution is equally likely. In a probability problem, always check that the sampling mechanism supports this assumption.

### Q33 — involutive bijections

- **Paper:** [IIT Guwahati official DA master paper, page 21](https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=21)
- **Official key:** [DA final answer key, page 1](https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1)
- **Metadata:** 1 mark, NAT. **Accepted answer: 10.**

An involution satisfies (f(f(x))=x\). Its cycles can only be fixed points or swaps.

For (S=\{1,2,3,4\}\):

- No swaps: all four fixed — 1 map.
- One swap: choose the two elements — ({4\choose2}=6) maps.
- Two disjoint swaps: pair all four elements — (4!/(2^2 2!)=3) maps.

\[
1+6+3=10.
\]

This matches the official answer range 10–10.

## Official-source audit

The official IIT Guwahati final key records all three questions in Session 8. Q19 and Q20 are DA MCQs worth 1 mark each; Q33 is a DA NAT worth 1 mark. The official paper's master ordering may differ from the order shown on an individual candidate console, as noted by the organiser.

## Further practice

For newly authored questions (not PYQs), use [counting-worked-practice.md](../../notes/01-probability-statistics/counting-worked-practice.md).
