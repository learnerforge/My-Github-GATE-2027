# Continuous distributions: PDFs, CDFs, uniform, exponential and Poisson

**Plan:** Day 8 — 4 January 2027. **Scope:** GATE 2027 DA, Section 1, Probability and Statistics.

## 1. Continuous random variables and PDFs

A continuous random variable takes values over intervals. Its probability density function f_X(x) is non-negative and integrates to one:
- f_X(x)>=0.
- Integral over the real line of f_X(x) dx = 1.
- P(a<X<=b)=integral_a^b f_X(x) dx for a<b.

For every point x, P(X=x)=0. A PDF height is not a point probability; a density can exceed 1, while its integral over a set is a probability.

**Worked example.** Let f(x)=2x on [0,1] and zero elsewhere. The integral is [x^2]_0^1=1, so it is valid. P(1/2<X<1)=integral_(1/2)^1 2x dx=3/4.

## 2. Cumulative distribution function

For any random variable, F_X(x)=P(X<=x). It is non-decreasing, right-continuous, bounded between 0 and 1, and has limits 0 and 1 at negative and positive infinity. For a<b, P(a<X<=b)=F_X(b)-F_X(a).

For a continuous variable, F_X(x)=integral_-infinity^x f_X(t)dt and f_X(x)=F'_X(x) where differentiable. A jump F(x)-F(x-) is the probability mass at x, so CDFs also describe discrete and mixed variables.

**Worked example.** If F(x)=0 for x<0, x^2 for 0<=x<=1, and 1 for x>1, then f(x)=2x on (0,1). P(1/4<X<=3/4)=9/16-1/16=1/2.

## 3. Continuous uniform distribution

For X~Uniform(a,b), a<b, the density is 1/(b-a) on [a,b], zero elsewhere. Its CDF is 0 below a, (x-a)/(b-a) on [a,b], and 1 above b.

Mean derivation:
E[X]=integral_a^b x/(b-a) dx=(a+b)/2.

Second moment:
E[X^2]=integral_a^b x^2/(b-a) dx=(a^2+ab+b^2)/3.

Therefore Var(X)=E[X^2]-E[X]^2=(b-a)^2/12.

**Assumption:** equal-length subintervals within [a,b] have equal probability (constant density).

**Worked example.** If X~Uniform(2,8), P(3<=X<=5)=2/6=1/3, E[X]=5, Var(X)=36/12=3.

## 4. Exponential distribution

For rate lambda>0, an exponential waiting time has support x>=0:
- PDF f(x)=lambda*e^(-lambda*x).
- CDF F(x)=1-e^(-lambda*x).
- Survival P(X>x)=e^(-lambda*x).

Using integration by parts, E[X]=integral_0^infinity x lambda e^(-lambda*x)dx=1/lambda. Similarly E[X^2]=2/lambda^2, so Var(X)=1/lambda^2. Rate units are inverse time; mean units are time.

**Memorylessness:** P(X>s+t | X>s)=e^(-lambda(s+t))/e^(-lambda*s)=e^(-lambda*t)=P(X>t), for s,t>=0.

**Assumption:** constant hazard/event rate. Memorylessness is not true for arbitrary continuous distributions.

**Worked example.** If P(X>=2)=0.25, then e^(-2lambda)=1/4, hence lambda=ln(4)/2=ln 2 and E[X]=1/ln 2.

## 5. Poisson distribution — discrete count model

X~Poisson(lambda) models event counts in a fixed interval under a constant-rate Poisson process, with independent increments.

For k=0,1,2,...:
P(X=k)=e^(-lambda)lambda^k/k!.

Normalization follows from the exponential series:
sum_k e^(-lambda)lambda^k/k! = e^(-lambda)e^lambda=1.

Factorial moments give E[X]=lambda and E[X(X-1)]=lambda^2. Thus E[X^2]=lambda^2+lambda and Var(X)=lambda.

For rate r per unit time over duration t, lambda=rt. Counts in disjoint intervals are independent.

**Worked example.** If the average count per hour is 3, then P(X=0)=e^-3, P(X=1)=3e^-3 and P(X<=1)=4e^-3.

**Do not confuse:** Poisson is discrete; exponential is continuous. In a homogeneous Poisson process, inter-arrival times are exponential and interval counts are Poisson.

## 6. Distribution connections

- P(N(t)=0)=e^(-rt) for N(t)~Poisson(rt), which is the probability that the first arrival exceeds t.
- Poisson approximates Binomial(n,p) for large n, small p and moderate np, with lambda=np; this is not an identity.
- Use CDF subtraction for interval events and survival functions for tail events.

## 7. GATE method

1. Decide count (discrete) versus measurement/waiting time (continuous).
2. Write support before summing/integrating.
3. Check normalization.
4. Use CDF differences for interval probabilities.
5. Convert exponential mean to rate: lambda=1/mean.
6. For Poisson, compute lambda=rate*time.
7. Check whether the event is exactly k, at most k or at least k.

## 8. Original practice — NOT official PYQs

1. f(x)=c(1-x) on [0,1]. Find c and P(X>1/2).
2. X~Uniform(-2,4). Find mean, variance and P(0<X<3).
3. Exponential waiting time has mean 5 minutes. Find rate and P(X>10).
4. A Poisson process averages 4 arrivals/hour. Find P(exactly 2 arrivals in half an hour).
5. F(2)=0.7 and F(5)=0.9. Find P(2<X<=5).

**Answers:** 1) c=2, probability 1/4. 2) Mean 1, variance 3, probability 1/2. 3) lambda=1/5, tail e^-2. 4) lambda=2, probability 2e^-2. 5) 0.2.

## 9. Common traps

- A PDF value is not a point probability.
- For continuous X, P(X=x)=0.
- Exponential rate and scale are reciprocals.
- Uniform variance is (b-a)^2/12.
- Poisson mean and variance are both lambda; SD is sqrt(lambda).
- Use rt, not r alone, for a Poisson interval of length t.

## 10. Official provenance

IIT Madras, [GATE 2027 test papers and syllabus](https://gate2027.iitm.ac.in/exam_papers_and_syllabus), [official DA syllabus PDF](https://gate2027.iitm.ac.in/static/doc/GATE2027_Syllabus/DA_GATE2027_Syllabus.pdf), Section 1. Official PYQs are mapped separately in [Day 8 official PYQ map](../../questions/01-probability-statistics/continuous-pdfs-cdfs-uniform-exponential-poisson-pyq-map.md). All practice in section 8 is original and is not an official PYQ.
