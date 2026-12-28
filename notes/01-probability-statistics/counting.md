# Counting: permutations and combinations

**GATE DA scope:** counting, permutations and combinations. The objective is to choose the correct counting model, state its assumptions, and derive the result rather than memorise a formula.

**Prerequisites:** basic algebra, factorial notation, and the meaning of an ordered sequence.

## 1. A decision checklist

Before counting, identify:

1. Are the objects distinct or identical?
2. Does order matter?
3. Is repetition allowed?
4. Are there restrictions (leading zero, at least one selected, minimum in each group)?
5. If calculating probability, are all counted outcomes equally likely?

A formula is valid only when its assumptions match the problem.

## 2. Fundamental counting principles

### 2.1 Product rule (multiplication principle)

If a construction has $k$ sequential stages and stage $i$ has $n_i$ choices for every valid completion of the preceding stages, then

\[
N=\prod_{i=1}^{k}n_i.
\]

**Derivation:** for two stages, every first-stage choice can be paired with every valid second-stage choice, giving $n_1n_2$. Repeat this argument for each stage.

**Assumption:** $n_i$ is the number of valid choices conditional on earlier choices. If later choices depend on earlier choices, use the correct conditional count at each stage.

*Worked example:* A code has 3 letters followed by 2 digits. Repetition is allowed. The number of codes is

\[
26^3\times10^2=1,757,600.
\]

If the first letter cannot be a particular character, use $25\times26^2\times10^2$ instead.

### 2.2 Sum rule (addition principle)

If a result can be produced by mutually exclusive cases with $n_1,n_2,\ldots,n_k$ outcomes, then

\[
N=\sum_{i=1}^{k}n_i.
\]

If the cases overlap, simple addition double-counts intersections; use inclusion–exclusion.

*Worked example:* Choose exactly one elective from 4 AI electives or 3 database electives. If the lists are disjoint, there are $4+3=7$ choices.

### 2.3 Factorials

For integer $n\geq1$,

\[
n!=n(n-1)(n-2)\cdots2\cdot1,\qquad 0!=1.
\]

The convention $0!=1$ makes identities such as $\binom{n}{0}=1$ work. Factorials count linear arrangements of $n$ distinct objects: $n$ choices for the first position, $n-1$ for the second, and so on.

## 3. Permutations: order matters

### 3.1 Arrange all $n$ distinct objects

\[
n!=n(n-1)\cdots1.
\]

Every object is used once and positions are distinguishable.

### 3.2 Arrange $r$ of $n$ distinct objects, without replacement

\[
P(n,r)={}^{n}P_r=\frac{n!}{(n-r)!}.
\]

**Derivation:** there are $n$ choices for position 1, $n-1$ for position 2, down to $n-r+1$ for position $r$:

\[
P(n,r)=n(n-1)\cdots(n-r+1)=\frac{n!}{(n-r)!}.
\]

**Assumptions:** objects are distinct, positions are ordered, and an object cannot be selected twice.

*Worked example:* Gold, silver and bronze are awarded among 8 distinct finalists. The awards are different, so order matters:

\[
P(8,3)=8\times7\times6=336.
\]

### 3.3 Repetition allowed in ordered positions

If each of $r$ positions independently has $n$ possible symbols, then

\[
n^r.
\]

*Worked example:* A 5-character PIN using digits 0–9, with repetition and leading zero allowed, has $10^5=100,000$ possible PINs.

**Important contrast:** a 5-digit positive integer cannot start with zero. Its count is $9\times10^4=90,000$. A PIN and a 5-digit integer are different counting problems.

### 3.4 Arrangements with repeated/identical objects

If $n$ objects contain indistinguishable groups of sizes $n_1,n_2,\ldots,n_k$, where $\sum_i n_i=n$, then the number of distinct linear arrangements is

\[
\frac{n!}{n_1!n_2!\cdots n_k!}.
\]

**Derivation:** temporarily label all objects; there are $n!$ arrangements. Permuting the $n_i$ identical objects within a group does not create a new visible arrangement, so divide by each $n_i!$.

*Worked example:* LEVEL has 5 letters, with L repeated twice and E repeated twice:

\[
\frac{5!}{2!2!}=30.
\]

### 3.5 Circular arrangements

For $n$ distinct people around a circular table, where rotations are considered the same and reflections are different,

\[
(n-1)!.
\]

**Reason:** fix one person as an anchor to remove the $n$ rotational copies; arrange the remaining $n-1$ people.

Do not use this formula if seats are labelled, or if mirror-image arrangements are also considered identical. Those are different equivalence rules.

## 4. Combinations: order does not matter

Selecting $r$ distinct objects from $n$, without repetition:

\[
\binom{n}{r}=C(n,r)=\frac{n!}{r!(n-r)!},\qquad 0\leq r\leq n.
\]

**Derivation from permutations:** $P(n,r)$ counts ordered selections. Each unordered group of $r$ objects is counted $r!$ times, once for every internal ordering. Therefore

\[
C(n,r)=\frac{P(n,r)}{r!}=\frac{n!}{r!(n-r)!}.
\]

*Worked example:* Select a 3-person committee from 8 people. Committee positions are not distinguished:

\[
\binom{8}{3}=\frac{8\times7\times6}{3\times2\times1}=56.
\]

If the committee must have a chairperson, first choose the chair (8 ways), then choose 2 other members from 7:

\[
8\binom{7}{2}=168.
\]

The chair role makes this a structured selection, not an ordinary committee.

### 4.1 Important identities

Symmetry:

\[
\binom{n}{r}=\binom{n}{n-r}.
\]

Choosing the $r$ selected objects is equivalent to choosing the $n-r$ objects left out.

Pascal identity:

\[
\binom{n}{r}=\binom{n-1}{r}+\binom{n-1}{r-1}.
\]

Divide selections into two disjoint cases according to whether a fixed object is excluded or included.

Sum of all binomial coefficients:

\[
\sum_{r=0}^{n}\binom{n}{r}=2^n.
\]

Every object is either included or excluded, giving two choices per object. This counts all subsets, including the empty set.

## 5. Combinations with repetition: stars and bars

The number of non-negative integer solutions to

\[
x_1+x_2+\cdots+x_k=n,\qquad x_i\geq0
\]

is

\[
\binom{n+k-1}{k-1}=\binom{n+k-1}{n}.
\]

**Derivation:** represent the $n$ identical units as stars and use $k-1$ separators to divide them into $k$ labelled groups. There are $n+k-1$ total positions; choose which $k-1$ positions are separators.

For strictly positive integer solutions $x_i\geq1$, set $y_i=x_i-1\geq0$. Then $\sum_i y_i=n-k$, so the count is

\[
\binom{n-1}{k-1}\qquad(n\geq k).
\]

*Worked example:* Count non-negative integer solutions of $x_1+x_2+x_3=7$:

\[
\binom{7+3-1}{3-1}=\binom{9}{2}=36.
\]

If all three variables must be positive:

\[
\binom{7-1}{3-1}=\binom{6}{2}=15.
\]

**Uniformity warning:** stars and bars counts integer solutions. It does not prove that a program or experiment chooses each solution with equal probability. A probability ratio using these counts requires a uniform distribution over the solution set.

## 6. Inclusion–exclusion and complement counting

For two finite sets $A$ and $B$,

\[
|A\cup B|=|A|+|B|-|A\cap B|.
\]

For three sets,

\[
\begin{aligned}
|A\cup B\cup C|={}&|A|+|B|+|C|\\
&-|A\cap B|-|A\cap C|-|B\cap C|\\
&+|A\cap B\cap C|.
\end{aligned}
\]

Subtract intersections because they were counted more than once; add the triple intersection back because it was then subtracted too many times.

For a finite sample space $S$, the complement principle is

\[
|A|=|S|-|A^c|.
\]

This is often efficient for “at least one”, “not all”, or “product is even” questions.

*Worked example:* From the integers 1 through 10, count subsets containing at least one even integer. There are $2^{10}$ total subsets. There are $2^5$ subsets containing only odd integers (including the empty set). Hence the answer is

\[
2^{10}-2^5=992.
\]

## 7. Counting-based probability

If a finite sample space has $N$ equally likely outcomes and an event has $m$ favourable outcomes, then

\[
P(A)=\frac{m}{N}.
\]

The equal-likelihood assumption is essential. Counting outcomes alone does not justify this ratio when outcomes have unequal probabilities.

### Worked GATE-style example: even product among non-empty subsets

Let $S=\{1,2,\ldots,2026\}$. Choose a non-empty subset uniformly. The product is odd exactly when every chosen element is odd. There are 1013 odd elements, so the number of non-empty all-odd subsets is $2^{1013}-1$. The total number of non-empty subsets is $2^{2026}-1$.

By complement counting, the required probability is

\[
1-\frac{2^{1013}-1}{2^{2026}-1}
=\frac{2^{2026}-2^{1013}}{2^{2026}-1}
=\frac{2^{1013}(2^{1013}-1)}{2^{2026}-1}.
\]

This is the counting structure used in official GATE DA 2026 Q19. See [the official-paper mapping](../../questions/01-probability-statistics/README.md).

## 8. Involutions as a permutation-counting application

A permutation $f$ is an **involution** if applying it twice returns every element to itself:

\[
f(f(x))=x.
\]

Every cycle in an involution has length 1 (a fixed point) or 2 (a transposition). For a set of four elements, count possible decompositions:

- No transpositions: all four fixed, 1 arrangement.
- One transposition: choose its two elements, $\binom{4}{2}=6$.
- Two transpositions: pair all four elements; there are 3 pairings.

Total:

\[
1+6+3=10.
\]

This is the structure tested by official GATE DA 2026 Q33 (a NAT question).

## 9. Quick formula-selection table

| Wording / structure | Model | Formula |
|---|---|---|
| Sequential choices | Product rule | $\prod_i n_i$ |
| Mutually exclusive cases | Sum rule | $\sum_i n_i$ |
| Arrange all distinct objects | Permutation | $n!$ |
| Arrange $r$ of $n$, no repetition | Permutation | $n!/(n-r)!$ |
| $r$ ordered positions, repetition allowed | Product rule | $n^r$ |
| Select $r$ of $n$, no order | Combination | $\binom{n}{r}$ |
| Arrange a multiset | Repeated-object permutation | $n!/\prod_i n_i!$ |
| Circular order, rotations identical | Circular permutation | $(n-1)!$ |
| Non-negative integer solutions in $k$ variables | Stars and bars | $\binom{n+k-1}{k-1}$ |
| Positive integer solutions in $k$ variables | Shift then stars and bars | $\binom{n-1}{k-1}$ |
| At least one / not all | Complement | total − complement |
| Overlapping cases | Inclusion–exclusion | subtract intersections |

## 10. Common GATE traps

- Confusing an ordered code/PIN with an integer (leading-zero rule).
- Treating a committee as a permutation when roles are not assigned.
- Forgetting to divide by factorials for identical objects.
- Applying stars and bars to distinguishable objects.
- Using the positive-solution formula when zero is allowed, or vice versa.
- Adding overlapping cases without subtracting intersections.
- Using $2^n$ for non-empty subsets; the non-empty count is $2^n-1$.
- Assuming all integer solutions are equally likely without an explicit uniform-selection condition.
- Applying $(n-1)!$ when seats are labelled or rotations are distinguishable.

## 11. Self-check (original practice, not PYQs)

1. How many 4-digit PINs can be made from 0–9 if repetition is allowed?
2. How many 4-digit positive integers have distinct digits?
3. How many 3-person committees can be selected from 9 people?
4. How many distinct arrangements can be made from the letters of BANANA?
5. How many non-negative integer solutions satisfy $a+b+c+d=12$?
6. How many positive integer solutions satisfy $a+b+c+d=12$?
7. How many non-empty subsets does a 12-element set have?

<details><summary>Show answers and short checks</summary>

1. $10^4=10,000$: a PIN may start with zero.
2. $9\times9\times8\times7=4,536$: first digit non-zero, then three distinct remaining digits.
3. $\binom{9}{3}=84$.
4. $6!/(3!2!)=60$: A occurs three times, N twice.
5. $\binom{15}{3}=455$.
6. $\binom{11}{3}=165$.
7. $2^{12}-1=4,095$: exclude the empty set.

</details>

## 12. Revision card

- **Permutation:** order matters.
- **Combination:** order does not matter.
- **Repetition:** determine whether an object/symbol can be reused.
- **Identical objects:** divide by repeated factorials.
- **Stars and bars:** identical units distributed among labelled variables.
- **At least one:** often total minus zero cases.
- **Probability from counts:** only when the counted outcomes are equally likely.

## 13. Official syllabus and PYQ provenance

- Official GATE 2027 DA syllabus (IIT Madras): https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf
- Official GATE 2026 DA question paper (IIT Guwahati): https://gate2027.iitm.ac.in/static/doc/download/2026/QPs/DA.pdf
- Official GATE 2026 DA answer key: https://gate2027.iitm.ac.in/static/doc/download/2026/Keys/DA_Keys.pdf

Only official paper references are labelled PYQs. The self-check set above is newly authored practice.


## 14. Visual workflow and interactive assessment

The [involution cycle-structure diagram](../../diagrams/01-counting-involution-structure.md) visualizes the fixed-point/transposition decomposition used in the official 2026 Q33 solution. The broader formula-selection decision flow and worked practice are already covered in [the counting practice supplement proposed in PR #8](https://github.com/learnerforge/My-Github-GATE-2027/blob/docs/counting-practice-deep-dive/notes/01-probability-statistics/counting-worked-practice.md).

Open the [counting self-assessment](../../interactive/counting-self-assessment.html) for five original questions with immediate explanations. The page includes a static answer key in a `noscript` section, so the key remains available when JavaScript is disabled. These exercises are original practice, not PYQs.

Record real timed attempts, error codes and due dates in [the counting revision log](../../syllabus-and-status/COUNTING-REVISION-LOG.md). Do not mark learner assessment complete until an actual attempt is entered.
