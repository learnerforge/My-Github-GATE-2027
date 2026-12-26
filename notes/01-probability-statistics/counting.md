# Counting: permutations and combinations

**GATE DA scope:** counting, permutations and combinations. This note focuses on choosing the correct counting model, stating its assumptions, and deriving the formulas rather than memorising them.

**Prerequisites:** basic algebra, factorial notation, and the meaning of an ordered sequence.

## 1. First decide what is being counted

A counting problem asks for the number of distinct outcomes satisfying specified rules. Before applying a formula, identify:

1. Are the objects distinct or identical?
2. Does order matter?
3. Is repetition allowed?
4. Are there restrictions (for example, no leading zero, at least one selected, or a minimum in each category)?
5. Are all outcomes equally likely? This last question matters when a count is used to calculate a probability.

A formula is valid only when its assumptions match the problem.

## 2. Fundamental counting principles

### 2.1 Product rule (multiplication principle)

If a construction has $k$ sequential stages and stage $i$ has $n_i$ choices for every valid completion of the preceding stages, then

\[
N=\prod_{i=1}^{k} n_i.
\]

**Why:** each choice at stage 1 can be paired with every allowed choice at stage 2, and so on. For two stages this gives $n_1n_2$; repeating the argument gives the product.

**Assumption:** the number $n_i$ is the number of valid choices conditional on the choices already made. If later choices depend on earlier ones, use the correct conditional count at each stage.

*Example:* A code has 3 letters followed by 2 digits. Letters may repeat; digits may repeat. There are $26^3\times10^2=1,757,600$ codes. If the first letter cannot be a particular character, replace 26 by 25 for that position.

### 2.2 Sum rule (addition principle)

If a result can be produced by one of several **mutually exclusive** cases containing $n_1,n_2,\ldots,n_k$ outcomes, then

\[
N=\sum_{i=1}^{k} n_i.
\]

If the cases overlap, simply adding double-counts their intersection. Use inclusion–exclusion instead.

*Example:* A student chooses exactly one elective from 4 AI electives or 3 database electives. If the lists are disjoint, there are $4+3=7$ choices.

### 2.3 Factorials

For integer $n\geq1$,

\[
\\[n!=n(n-1)(n-2)\\cdots2\\cdot1,\\qquad 0!=1.\\]
\]

The convention $0!=1$ makes formulas such as ${n\choose0}=1$ work. Factorials count the linear arrangements of $n$ distinct objects: there are $n$ choices for the first position, $n-1$ for the second, and so on.

## 3. Permutations: order matters

### 3.1 Arrange all $n$ distinct objects

\[
n!=n$n-1$\cdots1.
\]

Every object is used once and positions are distinguishable.

### 3.2 Arrange $r$ of $n$ distinct objects (without replacement)

\[
{}^nP_r=P(n,r)=\frac{n!}{$n-r$!}.
\]

**Derivation:** there are $n$ choices for position 1, $n-1$ for position 2, down to $n-r+1$ for position $r$. Thus

\[
P(n,r)=n$n-1$\cdots$n-r+1$=\frac{n!}{$n-r$!}.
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

*Worked example:* A 5-character PIN using digits 0–9, with repetition allowed and leading zero allowed, has $10^5=100,000$ possible PINs.

**Important contrast:** a 5-digit positive integer cannot start with zero. Its count is $9\times10^4=90,000$. A PIN and a 5-digit integer are not the same counting problem.

### 3.4 Arrangements with repeated/identical objects

If $n$ objects contain groups of indistinguishable objects of sizes $n_1,n_2,\ldots,n_k$, with \$\sum_i n_i=n\$, then the number of distinct linear arrangements is

\[
\frac{n!}{n_1!n_2!\cdots n_k!}.
\]

**Derivation:** temporarily label all objects; there are $n!$ arrangements. Permuting the $n_i$ identical objects within each group does not create a new visible arrangement, so divide by each $n_i!$.

*Worked example:* The letters of LEVEL have 5 positions, with L repeated twice and E repeated twice. The number of distinct arrangements is

\[
\frac{5!}{2!2!}=30.
\]

### 3.5 Circular arrangements

For $n$ distinct people around a circular table, where rotations are considered the same arrangement and reflections are considered different,

\[
$(n-1)!$.
\]

**Reason:** fix one person as an anchor to remove the $n$ rotational copies; arrange the remaining $n-1$ people.

Do not use this formula if seats are labelled, or if mirror-image arrangements are also considered identical. Those are different equivalence rules.

## 4. Combinations: order does not matter

Selecting $r$ distinct objects from $n$, without repetition:

\[
{n\choose r}=C(n,r)=\frac{n!}{r!(n-r)!},\qquad 0\leq r\leq n.
\]

**Derivation from permutations:** $P(n,r)$ counts ordered selections. Each unordered group of $r$ objects is counted $r!$ times, once for every internal ordering. Therefore

\[
C(n,r)=\frac{P(n,r)}{r!}=\frac{n!}{r!(n-r)!}.
\]

*Worked example:* Select a 3-person committee from 8 people. Committee positions are not distinguished, so

\[
C(8,3)=\frac{8\times7\times6}{3\times2\times1}=56.
\]

If the committee must have a chairperson, first choose the chair (8 ways), then choose 2 other members from 7: $8C(7,2)=168$. The chair role makes the selection structured; it is not just an ordinary committee.

### 4.1 Important identities

\[
{n\choose r}={n\choose n-r}
\]

Choosing the $r$ selected objects is equivalent to choosing the $n-r$ objects left out.

\[
{n\choose r}={n-1\choose r}+{n-1\choose r-1}
\]

**Pascal identity:** divide selections into two disjoint cases according to whether a fixed object is excluded or included.

\[
\sum_{r=0}^{n}{n\choose r}=2^n
\]

Every object is either included or excluded, giving two independent choices per object. This also counts all subsets, including the empty set.

## 5. Combinations with repetition: stars and bars

The number of non-negative integer solutions to

\[
x_1+x_2+\cdots+x_k=n,\qquad x_i\geq0
\]

is

\[
{n+k-1\choose k-1}={n+k-1\choose n}.
\]

**Derivation:** represent the $n$ identical units as stars and use $k-1$ separators to divide them into $k$ labelled groups. There are $n+k-1$ total positions; choose which $k-1$ are separators.

For strictly positive integer solutions $x_i\geq1$, set $y_i=x_i-1\geq0$. Then \$\sum_i y_i=n-k\$, so the count is

\[
{n-1\choose k-1}\quad$n\geq k$.
\]

*Worked example:* Count non-negative integer solutions of $x_1+x_2+x_3=7$:

\[
{7+3-1\choose3-1}={9\choose2}=36.
\]

If all three variables must be positive, the count is

\[
{7-1\choose3-1}={6\choose2}=15.
\]

**Uniformity warning:** stars and bars counts integer solutions. It does not, by itself, prove that a program or experiment chooses each solution with equal probability. A probability ratio using these counts requires a uniform distribution over the solution set.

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

For a finite sample space $S$,  the complement principle is

\[
|A|=|S|-|A^c|.
\]

This is often efficient for “at least one”, “not all”, or “product is even” questions.

*Worked example:* From the integers 1 through 10, count subsets containing at least one even integer. There are $2^{10}$ total subsets. There are $2^5$ subsets containing only odd integers (including the empty set). Hence the answer is $2^{10}-2^5=992$. If the empty subset is excluded from the sample space, it is not in the desired event anyway, so the same favourable count applies.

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
=\frac{2^{1013}$2^{1013}-1$}{2^{2026}-1}.
\]

This is the counting structure used in the official GATE DA 2026 Q19. See the official-paper mapping in [the PYQ index](../../questions/01-probability-statistics/README.md).

## 8. Involutions as a permutation-counting application

A permutation $f$ is an **involution** if applying it twice returns every element to itself:

\[
f(f(x))=x.
\]

Every cycle in an involution has length 1 (a fixed point) or 2 (a transposition). For a set of four elements, count possible decompositions:

- No transpositions: all four fixed, 1 arrangement.
- One transposition: choose its two elements, \${4\choose2}=6\$.
- Two transpositions: pair all four elements; there are 3 pairings.

Total:

\[
1+6+3=10.
\]

This is the structure tested by official GATE DA 2026 Q33 (a NAT question).

## 9. Quick formula-selection table

| Wording / structure | Model | Formula |
|---|---|---|
| Sequential independent choices | Product rule | \$\prod_i n_i\$ |
| Mutually exclusive cases | Sum rule | \$\sum_i n_i\$ |
| Arrange all distinct objects | Permutation | \$n!\$ |
| Arrange $r$ of $n$, no repetition | Permutation | \(n!/$n-r$!\) |
| $r$ ordered positions, repetition allowed | Product rule | \$n^r\$ |
| Select $r$ of $n$, no order | Combination | \${n\choose r}\$ |
| Arrange a multiset | Repeated-object permutation | \$n!/\prod_i n_i!\$ |
| Circular order, rotations identical | Circular permutation | \($n-1$!\) |
| Non-negative integer solutions in $k$ variables | Stars and bars | \${n+k-1\choose k-1}\$ |
| Positive integer solutions in $k$ variables | Shift then stars and bars | \${n-1\choose k-1}\$ |
| At least one / not all | Complement | total − complement |
| Overlapping cases | Inclusion–exclusion | subtract intersections |

## 10. Common GATE traps

- Confusing an ordered code/PIN with an integer (leading zero rule).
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
3. \${9\choose3}=84\$.
4. \(6!/$3!2!$=60\): A occurs three times, N twice.
5. \${15\choose3}=455\$.
6. \${11\choose3}=165\$.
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
- Official GATE 2026 DA question paper (IIT Guwahati, session and question IDs are recorded in the PYQ index): https://gate2027.iitm.ac.in/static/doc/download/2026/QPs/DA.pdf
- Official GATE 2026 DA answer key: https://gate2027.iitm.ac.in/static/doc/download/2026/Keys/DA_Keys.pdf

Only official paper references are labelled PYQs. The self-check set above is newly authored practice.
