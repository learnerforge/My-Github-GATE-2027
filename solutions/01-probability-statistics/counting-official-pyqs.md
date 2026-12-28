# Counting — worked solutions for official GATE DA PYQs

**Source policy:** These are explanatory derivations for the official questions identified in the [chapter-wise PYQ index](../../questions/01-probability-statistics/README.md). The original question statements are not reproduced. Always use the linked official PDF for exact wording and figures.

## GATE 2026 DA — Session 8

### Q19 — non-empty subsets and parity (1 mark, MCQ)

- **Official paper:** https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=13  
- **Official final key:** https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1  
**Key:** C

The product of a subset is odd exactly when every selected element is odd. The set from 1 through 2026 contains 1013 odd elements.

- Total non-empty subsets: \(2^{2026}-1\).
- Non-empty subsets containing only odd elements: \(2^{1013}-1\).
- Therefore, by complement counting,

\[
P(\text{even product})
=1-\frac{2^{1013}-1}{2^{2026}-1}
=\frac{2^{2026}-2^{1013}}{2^{2026}-1}
=\frac{2^{1013}(2^{1013}-1)}{2^{2026}-1}.
\]

This is option C. The denominator excludes the empty subset because the question samples a non-empty subset.

### Q20 — non-negative and positive integer solutions (1 mark, MCQ)

- **Official paper:** https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=13  
- **Official final key:** https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1  
**Key:** A

The equation has four variables and right-hand side 20.

For non-negative solutions, stars and bars gives

\[
N_{\geq0}={20+4-1\choose4-1}={23\choose3}.
\]

For strictly positive solutions, set \(m_i=n_i-1\). Then each \(m_i\geq0\) and \(m_1+m_2+m_3+m_4=16\). Thus

\[
N_{>0}={16+4-1\choose4-1}={19\choose3}.
\]

Under the question's random-solution interpretation, the required fraction is

\[
\frac{N_{>0}}{N_{\geq0}}=\frac{{19\choose3}}{{23\choose3}},
\]

which is option A. The distinction between non-negative and positive variables is the central step.

### Q33 — involutive bijections (1 mark, NAT)

- **Official paper:** https://gate2026.iitg.ac.in/doc/download/2026/QPs/DA.pdf#page=21  
- **Official final key:** https://gate2026.iitg.ac.in/doc/download/2026/Keys/DA_Keys.pdf#page=1  
**Accepted answer:** 10

A bijection \(f\) satisfying \(f(f(x))=x\) decomposes only into fixed points (1-cycles) and swaps (2-cycles). On four labelled elements:

- Zero swaps: all four fixed — 1 map.
- One swap: choose the pair — \({4\choose2}=6\) maps.
- Two disjoint swaps: partition four elements into two unordered pairs — \(4!/(2^2 2!)=3\) maps.

Total:

\[
1+6+3=10.
\]

This matches the official NAT answer range 10–10.

## Answer-key metadata check

The official IIT Guwahati key identifies Q19 and Q20 as DA MCQs worth 1 mark each, and Q33 as a DA NAT worth 1 mark. All three are Session 8. The key entries are on page 1 of the two-page answer-key PDF.

## Original practice solutions

These are not PYQs. The supplementary [counting worked-practice notes](../../notes/01-probability-statistics/counting-worked-practice.md) contain five newly authored questions with full derivations.
