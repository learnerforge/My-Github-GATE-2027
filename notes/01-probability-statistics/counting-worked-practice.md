# Counting — worked practice

This is an **original practice set**, not a collection of previous-year questions. Attempt all five before opening the solutions.

**Suggested time:** 12 minutes. Show the counting model before calculating.

## Questions

1. An eight-character access code uses six uppercase English letters followed by two digits. Repetition is allowed, but the first letter cannot be A. How many codes are possible?
2. From 9 distinct students, choose a 3-person committee and appoint one selected student as chair. How many outcomes are possible?
3. Find the number of positive integer solutions of (a+b+c+d=15).
4. How many distinct arrangements can be formed from the letters of MISSISSIPPI?
5. A non-empty subset is selected uniformly from ({1,2,\ldots,8}). Find the probability that its product is odd.

## Worked solutions

### 1. Restricted access code

The first letter has 25 choices; each of the next five letters has 26 choices; each digit has 10 choices.

\[
25\times26^5\times10^2
=29,703,440,000.
\]

### 2. Committee with a chair

First choose the committee, then choose its chair:

\[
{9\choose3}\times3=84\times3=252.
\]

Equivalent check: choose the chair first, then the other two members:

\[
9{8\choose2}=9\times28=252.
\]

### 3. Positive integer solutions

Set (x_1=a-1,\ldots,x_4=d-1). Then each (x_i\geq0), and

\[
x_1+x_2+x_3+x_4=15-4=11.
\]

Stars and bars:

\[
{11+4-1\choose4-1}={14\choose3}=364.
\]

### 4. Repeated letters

MISSISSIPPI has 11 letters: I appears 4 times, S appears 4 times, P appears twice, and M appears once.

\[
\frac{11!}{4!4!2!}=34,650.
\]

### 5. Odd product

The product is odd exactly when every selected element is odd. There are four odd elements.

- Non-empty all-odd subsets: (2^4-1=15).
- All non-empty subsets: (2^8-1=255).

\[
P(\text{odd product})=\frac{15}{255}=\frac1{17}.
\]

The uniform-selection condition is required for this ratio.

## Answer check

| Q | Answer |
|---:|---:|
| 1 | 29,703,440,000 |
| 2 | 252 |
| 3 | 364 |
| 4 | 34,650 |
| 5 | (1/17) |

## Error checklist

- Did I distinguish ordered roles from an unordered committee?
- Did I allow zero in a code only when the wording permits it?
- Did I divide by repeated-object factorials?
- Did I shift positive variables before applying stars and bars?
- Did I remove the empty subset?
- Did I justify equal likelihood before using a probability ratio?
