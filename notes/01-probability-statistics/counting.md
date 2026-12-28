# Counting — simplified GATE DA notes

**Syllabus area:** Probability and Statistics → Counting, permutations and combinations  
**Goal:** identify what one outcome means, choose the correct counting model, apply restrictions, and justify any probability ratio.

## 1. The five questions to ask first

Before using a formula, write down:

1. **What is being counted?** People, positions, strings, subsets, or integer solutions?
2. **Does order matter?** Would swapping two chosen items create a different outcome?
3. **Can an item repeat?** Is selection with or without replacement?
4. **Are items identical or distinct?** Are groups/positions labelled?
5. **Is probability involved?** Are the outcomes equally likely?

Most counting errors happen because one of these assumptions is missed.

## 2. Basic counting rules

### Product rule — AND / successive stages

If a task has stages with (a_1,a_2,\ldots,a_k) valid choices at each stage, then

\[
N=a_1a_2\cdots a_k.
\]

Use it when **all stages must happen**.

*Example:* A code has 2 letters followed by 3 digits. Repetition is allowed.

\[
26^2\times10^3=676,000.
\]

If the first letter cannot be A, change only that factor:

\[
25\times26\times10^3=650,000.
\]

### Sum rule — OR / separate cases

If a result can occur in mutually exclusive cases with (a_1,a_2,\ldots,a_k) outcomes, then

\[
N=a_1+a_2+\cdots+a_k.
\]

If cases overlap, subtract the overlap using inclusion–exclusion.

*Example:* Choose one elective from 4 AI electives or 3 database electives, with no overlap:

\[
4+3=7.
\]

### Factorial

\[
n!=n(n-1)\cdots2\cdot1,\qquad 0!=1.
\]

(n!) counts the arrangements of (n) distinct objects in a line.

## 3. Permutations — order matters

### Arrange (r) distinct objects from (n), without repetition

\[
{}^nP_r=\frac{n!}{(n-r)!}
=n(n-1)\cdots(n-r+1).
\]

**Why:** fill the first position in (n) ways, the next in (n-1) ways, and continue for (r) positions.

*Example:* Gold, silver and bronze among 8 finalists:

\[
{}^8P_3=8\times7\times6=336.
\]

### Repetition allowed in (r) ordered positions

If every position has (n) independent choices:

\[
N=n^r.
\]

*Example:* A 5-digit PIN can start with zero and allows repetition:

\[
10^5=100,000.
\]

A 5-digit **number** cannot start with zero, so its count is (9\times10^4=90,000).

### Arrangements with identical objects

If (n) objects contain identical groups of sizes (a,b,\ldots), then

\[
N=\frac{n!}{a!b!\cdots}.
\]

*Example:* LEVEL has 5 letters; L and E each repeat twice:

\[
\frac{5!}{2!2!}=30.
\]

### Circular arrangements

For (n) distinct people around a round table, where rotations are considered the same:

\[
(n-1)!.
\]

Fix one person to remove rotational duplicates. This formula does **not** automatically identify mirror images.

## 4. Combinations — order does not matter

Choose (r) distinct objects from (n), without repetition:

\[
{n\choose r}=\frac{n!}{r!(n-r)!}.
\]

**Why:** permutations count each selected group (r!) times (one for every internal order), so divide by (r!).

*Example:* A 3-person committee from 8 people:

\[
{8\choose3}=56.
\]

If one of the 3 must also be appointed chair, the chair role matters:

\[
{8\choose3}\times3=168.
\]

### Useful identities

\[
{n\choose r}={n\choose n-r}
\qquad\text{(symmetry)}
\]

\[
{n\choose r}={n-1\choose r}+{n-1\choose r-1}
\qquad\text{(Pascal identity)}
\]

\[
\sum_{r=0}^{n}{n\choose r}=2^n
\qquad\text{(all subsets)}
\]

There are (2^n) subsets of an (n)-element set, including the empty set. Non-empty subsets: (2^n-1).

## 5. Stars and bars — identical units, labelled groups

Use this when distributing **identical units** among **labelled variables/groups**.

### Non-negative solutions

Number of integer solutions to

\[
x_1+x_2+\cdots+x_k=n,\qquad x_i\geq0
\]

is

\[
\boxed{{n+k-1\choose k-1}}.
\]

### Positive solutions

If every variable must be at least 1, first give one unit to each variable. Let (y_i=x_i-1\). Then

\[
\boxed{{n-1\choose k-1}}\quad\text{for }n\geq k.
\]

*Example:* (x_1+x_2+x_3=7).

- Non-negative: ({9\choose2}=36).
- Positive: ({6\choose2}=15).

**Memory cue:** zero allowed → add (k-1) to the total; positive → subtract 1 from the total first.

## 6. Complement counting and inclusion–exclusion

### Complement

\[
|A|=|S|-|A^c|.
\]

Use it for phrases such as **at least one**, **not all**, or **product is even**.

*Example:* From ({1,2,\ldots,10}), count subsets containing at least one even number. Count all subsets, then subtract subsets made only from the 5 odd numbers:

\[
2^{10}-2^5=992.
\]

### Inclusion–exclusion

For two sets:

\[
|A\cup B|=|A|+|B|-|A\cap B|.
\]

For three sets, add the three individual sizes, subtract the three pairwise intersections, then add the triple intersection.

Use this whenever cases overlap; do not simply add overlapping counts.

## 7. Counting-based probability

For a finite sample space with (N) **equally likely** outcomes and (m) favourable outcomes:

\[
P(A)=\frac{m}{N}.
\]

The equally-likely condition is essential. Counting outcomes does not by itself establish their probabilities.

*Example:* Choose a non-empty subset uniformly from ({1,2,\ldots,8}). Its product is odd only if every selected element is odd. There are 4 odd elements:

\[
P(\text{odd product})=
\frac{2^4-1}{2^8-1}
=\frac{15}{255}
=\frac1{17}.
\]

Therefore (P(\text{even product})=16/17).

## 8. Involutions — a permutation application

A bijection (f) is an **involution** if

\[
f(f(x))=x.
\]

Its cycles can only be:

- 1-cycles: an element stays fixed;
- 2-cycles: two elements swap.

For (n) labelled elements, the number with exactly (j) disjoint swaps is

\[
\frac{n!}{(n-2j)!\,2^j j!}.
\]

Hence the total number of involutions is

\[
I_n=\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{n!}{(n-2j)!\,2^j j!}.
\]

For 4 elements: zero swaps gives 1; one swap gives ({4\choose2}=6); two swaps gives 3 pairings.

\[
I_4=1+6+3=10.
\]

## 9. Formula selection — quick revision

| Problem structure | Use | Formula |
|---|---|---|
| Several stages, all required | Product rule | (a_1a_2\cdots a_k) |
| Mutually exclusive cases | Sum rule | (a_1+a_2+\cdots+a_k) |
| Arrange all distinct objects | Permutation | (n!) |
| Arrange (r) of (n), no reuse | Permutation | (n!/(n-r)!) |
| (r) ordered slots, reuse allowed | Power rule | (n^r) |
| Select (r) of (n), order irrelevant | Combination | ({n\choose r}) |
| Arrange identical/repeated objects | Divide duplicates | (n!/(a!b!\cdots)) |
| Round-table order, rotations same | Circular permutation | ((n-1)!) |
| (k) non-negative variables sum to (n) | Stars and bars | ({n+k-1\choose k-1}) |
| (k) positive variables sum to (n) | Shift, then stars and bars | ({n-1\choose k-1}) |
| At least one / not all | Complement | Total − unwanted |
| Overlapping cases | Inclusion–exclusion | Add singles, subtract overlaps |

## 10. Common GATE traps

1. **PIN vs number:** a PIN may start with zero; a positive integer cannot.
2. **Committee vs roles:** committee selection is a combination; chairperson/leader assignment adds order or a role.
3. **Repeated letters:** divide by factorials of identical-letter counts.
4. **Positive vs non-negative:** shift every positive variable down by one before stars and bars.
5. **Empty subset:** use (2^n-1) when the question says non-empty.
6. **Overlapping cases:** subtract intersections.
7. **Probability:** never use favourable/total counts unless the outcomes are equally likely or the sampling mechanism justifies that ratio.
8. **Involutions:** only fixed points and pairwise swaps are allowed.

## 11. Study and practice

- Read this core note and reproduce the formula-selection table from memory.
- Solve the [worked practice set](counting-worked-practice.md) without viewing solutions first.
- Then solve the [official GATE DA counting PYQs](counting-official-pyqs.md) using the linked master paper.
- Record time, accuracy and error type in the progress tracker. Reading notes is not the same as demonstrating mastery.

**Source boundary:** This note explains the counting concepts in the GATE DA syllabus. The official syllabus and official master papers remain the authority for scope and PYQ wording.
