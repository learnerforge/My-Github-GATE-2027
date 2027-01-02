# Continuous random variables: PDFs, CDFs, uniform, exponential and Poisson

**Plan mapping:** Day 8 — 4 January 2027.
**Official syllabus:** GATE 2027 DA, Section 1 — Probability and Statistics. IIT Madras lists continuous random variables and probability distribution functions, continuous uniform and exponential distributions, Poisson distribution, and cumulative distribution functions. Poisson is mathematically discrete despite its placement in the syllabus sequence; study it as a count distribution.

## 1. Continuous random variables and PDFs

A continuous random variable can take values in an interval. Its probability density function (PDF) f_X(x) satisfies:

1. f_X(x) >= 0 (up to changes on measure-zero sets).
2. Integral over the real line of f_X(x) equals 1.
3. For a < b, P(a < X <= b) = integral from a to b of f_X(x) dx.

For a continuous variable, P(X=x)=0 at every single point. Changing an interval endpoint from open to closed does not change its probability.

**Important distinction:** a PDF height is not a point probability. A density may exceed 1; only its integral over a set is a probability.

### Worked example 1 — probability from a PDF

Let f(x)=2x for 0<=x<=1, and zero otherwise. It is a valid PDF because integral from 0 to 1 of 2x dx = [x^2] from 0 to 1 = 1.

P(1/2 < X < 1) = integral from 1/2 to 1 of 2x dx = 1 - 1/4 = 3/4.

## 2. Cumulative distribution function (CDF)

For any random variable, F_X(x)=P(X<=x).

Properties:
- 0 <= F_X(x) <= 1.
- F is non-decreasing and right-continuous.
- Limits at negative and positive infinity are 0 and 1 respectively.
- P(a < X <= b)=F_X(b)-F_X(a).
- For a continuous variable, F_X(x)=integral from negative infinity to x of f_X(t)dt; where differentiable, f_X(x)=F'_X(x).

A jump of size F(x)-F(x-) is the probability mass at x. Thus CDFs also describe discrete and mixed variables.

### Worked example 2 — recover a PDF and interval probability

Suppose F(x)=0 for x<0, F(x)=x^2 for 0<=x<=1, and F(x)=1 for x>1. On (0,1), f(x)=F'(x)=2x.

P(1/4 < X <= 3/4)=F(3/4)-F(1/4)=9/16-1/16=1/2.

## 3. Continuous uniform distribution

X ~ Uniform(a,b), where a<b, has constant density 1/(b-a) on [a,b] and 0 otherwise.

CDF:
- 0, when x<a;
- (x-a)/(b-a), when a<=x<=b;
- 1, when x>b.

Mean and variance:

E[X]=integral from a to b of x/(b-a) dx=(a+b)/2.

E[X^2]=(a^2+ab+b^2)/3, so Var(X)=E[X^2]-E[X]^2=(b-a)^2/12.

**Assumption:** equal-length subintervals inside [a,b] have equal probability. This is a constant-density model.

### Worked example 3 — uniform interval

If X~Uniform(2,8), then P(3<=X<=5)=(5-3)/(8-2)=1/3, E[X]=5, and Var(X)=36/12=3.

## 4. Exponential distribution

The exponential model describes a non-negative waiting time under a constant event rate.

For rate lambda>0:
- PDF: f(x)=lambda*e^(-lambda*x) for x>=0, otherwise 0.
- CDF: F(x)=1-e^(-lambda*x) for x>=0.
- Survival: P(X>x)=e^(-lambda*x).

Moments:

E[X]=integral from 0 to infinity of x lambda e^(-lambda*x) dx=1/lambda (integration by parts).

E[X^2]=2/lambda^2, hence Var(X)=2/lambda^2-(1/lambda)^2=1/lambda^2.

The rate has units of inverse time; the mean has units of time.

**Memoryless property:** for s,t>=0,
P(X>s+t | X>s)=P(X>t),
because e^(-lambda(s+t))/e^(-lambda*s)=e^(-lambda*t).

**Model assumptions:** constant hazard/rate over time and the exponential waiting-time model. Do not use the memoryless property for an arbitrary continuous distribution.

### Worked example 4 — infer the rate

Given P(X>=2)=0.25, continuity gives e^(-2lambda)=1/4. Taking logarithms, lambda=(ln 4)/2=ln 2. The mean is therefore 1/ln 2.

## 5. Poisson distribution (discrete count model)

X~Poisson(lambda) models a count in a fixed interval when events occur at a constant average rate and independently, under Poisson-process assumptions.

P(X=k)=e^(-lambda) lambda^k/k!, for k=0,1,2,..., lambda>0.

Normalization follows from the exponential series:
sum from k=0 to infinity of e^(-lambda)lambda^k/k! = e^(-lambda)e^lambda=1.

Mean and variance can be derived using factorial moments:
- E[X]=lambda.
- E[X(X-1)]=lambda^2, so E[X^2]=lambda^2+lambda and Var(X)=lambda.

For a Poisson process with rate r per unit time, the count over duration t has parameter lambda=rt. Counts in disjoint intervals are independent.

**Do not confuse:** Poisson is discrete; exponential is continuous. In a Poisson process, exponential waiting times and Poisson interval counts are linked, but they are different random variables.

### Worked example 5 — Poisson count

If the mean count in an hour is 3, then P(X=0)=e^-3, P(X=1)=3e^-3, and P(X<=1)=4e^-3.

## 6. Useful links between the models

- Exponential waiting times correspond to a homogeneous Poisson process.
- If N(t)~Poisson(rt), then P(N(t)=0)=e^(-rt), the probability that the first event occurs after t.
- A CDF converts interval questions into subtraction; a survival function is often faster for “at least” or “after” questions.
- Poisson approximates Binomial(n,p) when n is large, p is small, and np is moderate, with lambda=np. This is an approximation, not an identity.

## 7. GATE problem-solving checklist

1. Identify whether the variable is a count (discrete) or a measurement/waiting time (continuous).
2. Write the support before integrating or summing.
3. Check PDF normalization or PMF normalization.
4. For interval probabilities, use CDF differences.
5. For exponential questions, translate the stated mean into lambda=1/mean before using the survival function.
6. For Poisson, identify the interval and rate so lambda=rate*time.
7. Check units and whether the event is exactly k, at most k, or at least k.

## 8. Original practice — NOT official PYQs

These are newly authored revision questions, not questions copied from GATE papers.

1. Let f(x)=c(1-x) on [0,1], zero elsewhere. Find c and P(X>1/2).
2. For X~Uniform(-2,4), find the mean, variance and P(0<X<3).
3. An exponential waiting time has mean 5 minutes. Find its rate and P(X>10).
4. A Poisson process averages 4 arrivals per hour. Find the probability of exactly 2 arrivals in half an hour.
5. For a CDF with F(2)=0.7 and F(5)=0.9, find P(2<X<=5).

### Answers and brief checks

1. c=2; P(X>1/2)=integral from 1/2 to 1 of 2(1-x)dx=1/4.
2. Mean 1; variance 3; probability 3/6=1/2.
3. lambda=1/5; survival e^-2.
4. Parameter lambda=4(1/2)=2; probability e^-2*2^2/2=2e^-2.
5. 0.9-0.7=0.2.

## 9. Common GATE traps

- P(X=x)=0 for continuous X, even when the PDF at x is positive.
- f(x) is density, not probability; integrate it.
- The exponential parameter used here is the rate lambda, not the scale 1/lambda.
- For Uniform(a,b), variance is (b-a)^2/12, not (b-a)/12.
- Poisson mean and variance both equal lambda; standard deviation is sqrt(lambda).
- A Poisson count over t time units uses rt, not r alone.

## 10. Source provenance

- Official scope: IIT Madras, GATE 2027 DA Section 1, [official test papers and syllabus page](https://gate2027.iitm.ac.in/exam_papers_and_syllabus) and [official DA syllabus PDF](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf).
- Official previous-year questions are mapped separately in [the Day 8 PYQ map](../../questions/01-probability-statistics/continuous-pdfs-cdfs-uniform-exponential-poisson-pyq-map.md).
- Original practice above is authored for revision and is not an official PYQ.
