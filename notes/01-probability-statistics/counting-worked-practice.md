# Counting — decision method and worked practice

This supplement extends [the core counting notes](counting.md). It is a learning aid, not an official GATE document. All questions in the practice set below are newly authored; none is a PYQ.

## 1. A reliable decision procedure

Use this sequence before selecting a formula:

~~~mermaid
flowchart TD
 A[Describe one outcome precisely] --> B{Are positions or roles distinguishable?}
 B -->|Yes| C[Ordered counting]
 B -->|No| D[Unordered selection]
 C --> E{Can an object be reused?}
 E -->|No| F[Permutation / sequential product]
 E -->|Yes| G[Power rule n^r]
 D --> H{Are selected objects distinct?}
 H -->|Yes| I[Combination]
 H -->|Identical units into labelled groups| J[Stars and bars]
 F --> K{Repeated identical objects in arrangement?}
 K -->|Yes| L[Divide by repeated factorials]
 K -->|No| M[Use direct product]
 I --> N[Apply restrictions or complement]
 J --> N
 G --> N
 L --> N
 M --> N
~~~

Audit the result:
1. **Domain:** are the objects distinct, identical, labelled, or unlabelled?
2. **Order:** would swapping two selected objects create a different outcome?
3. **Replacement:** can the same object occur more than once?
4. **Restrictions:** leading zero, minimum occupancy, forbidden pairs, or non-empty selection?
5. **Probability:** are all outcomes in the counting denominator equally likely?

## 2. Derivation reminders

### Ordered selection without replacement

For \(r\) ordered positions filled from \(n\) distinct objects, successive choice counts are \(n,n-1,\ldots,n-r+1\). Hence

\[
{}^nP_r=n(n-1)\cdots(n-r+1)=\frac{n!}{(n-r)!}.
\]

### Unordered selection

Each selected \(r\)-element set has exactly \(r!\) orderings. Dividing the ordered count by this multiplicity gives

\[
{n\choose r}=\frac{{}^nP_r}{r!}=\frac{n!}{r!(n-r)!}.
\]

### Stars and bars

For \(x_1+\cdots+x_k=n\), \(x_i\geq0\), arrange \(n\) stars and \(k-1\) separators. Choosing separator positions among \(n+k-1\) slots gives

\[
{n+k-1\choose k-1}.
\]

For \(x_i\geq1\), write \(y_i=x_i-1\). Then \(\sum y_i=n-k\), giving \({n-1\choose k-1}\), provided \(n\geq k\).

### Involutions

An involution satisfies \(f(f(x))=x\). Its cycle decomposition can contain only 1-cycles and 2-cycles. If exactly \(j\) disjoint transpositions occur among \(n\) elements, choose their \(2j\) elements and pair them:

\[
\frac{n!}{(n-2j)!2^j j!}.
\]

Therefore the total number of involutions is

\[
I_n=\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{n!}{(n-2j)!2^j j!}.
\]

For \(n=4\), this is \(1+6+3=10\).

## 3. Five-question timed practice

**Suggested time:** 12 minutes. These are original practice questions, not official PYQs. Attempt before reading the solutions.

1. An eight-character access code uses six uppercase English letters followed by two digits, with repetition allowed. How many codes are possible if the first letter cannot be A?
2. From 9 distinct students, choose a 3-person committee and then appoint one of the selected students as chair. How many outcomes are possible?
3. Find the number of positive integer solutions of \(a+b+c+d=15\).
4. How many distinct arrangements can be formed from the letters of MISSISSIPPI?
5. A non-empty subset is selected uniformly from \(\{1,2,\ldots,8\}\). Find the probability that its product is odd.

## 4. Worked solutions

### Problem 1

There are 25 choices for the first letter, 26 choices for each of the next five letters, and 10 choices for each digit. Repetition is allowed, so

\[
25\cdot26^5\cdot10^2=29,703,440,000.
\]

### Problem 2

Choose the committee, then choose its chair:

\[
{9\choose3}\cdot3=84\cdot3=252.
\]

Equivalently, choose the chair first (9 ways), then two committee members from the remaining eight: \(9{8\choose2}=252\). The two methods agree.

### Problem 3

Set \(x_1=a-1,\ldots,x_4=d-1\). Each \(x_i\geq0\), and their sum is \(15-4=11\). By stars and bars,

\[
{11+4-1\choose4-1}={14\choose3}=364.
\]

### Problem 4

MISSISSIPPI has 11 letters: I occurs 4 times, S occurs 4 times, P occurs 2 times, and M occurs once. The number of distinct arrangements is

\[
\frac{11!}{4!4!2!}=34,650.
\]

### Problem 5

A product is odd exactly when every selected element is odd. There are four odd elements, so there are \(2^4-1=15\) non-empty all-odd subsets. There are \(2^8-1=255\) non-empty subsets in total. Uniform selection therefore gives

\[
P(\text{odd product})=\frac{15}{255}=\frac1{17}.
\]

The equal-likelihood condition is essential to this ratio.

## 5. Error checklist

- Did I count permutations when order is irrelevant?
- Did I forget to remove the empty subset?
- Did I apply positive-solution stars and bars when zero was allowed?
- Did I account for identical objects by dividing by multiplicity factorials?
- Did I assume a uniform distribution that the question did not specify?
- Did I treat a role (chair, captain, first position) as distinguishable?

## 6. Topic provenance

- Official syllabus authority: IIT Madras, GATE 2027 DA syllabus, linked from the [official test papers and syllabus page](https://gate2027.iitm.ac.in/exam_papers_and_syllabus). The site explicitly warns that 2027 syllabi were revised.
- The worked practice set in this file is original and must not be entered into the PYQ register.
- Official PYQs and their exact metadata are maintained separately in [the chapter-wise question index](../../questions/01-probability-statistics/README.md).
