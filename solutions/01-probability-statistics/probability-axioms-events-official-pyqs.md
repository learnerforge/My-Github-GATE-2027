# Official GATE DA PYQ solutions — probability axioms, sample spaces and events

These are solutions to verified official master-paper questions. The original question statements and options remain in the linked organiser PDFs; they are not reproduced here.

## 1. GATE 2024 DA — Session 1, Q12 (1 mark, MCQ)

**Official sources:** [IISc master paper, page 9](https://gate2024.iisc.ac.in/wp-content/uploads/2024/DA24S1.pdf#page=9) · [Official final answer key, page 1](https://gate2025.iitr.ac.in/doc/download/2024/DAFinalAnswerKey.pdf#page=1)

**Concept:** Event intersection and mutually exclusive events.

Let T be the event that at least two of three tosses are heads, and S the event that at least two are tails. Every outcome has exactly three tosses. If T occurs, there are at least two heads, leaving at most one tail; therefore S cannot occur. Hence
\[
T\cap S=\varnothing,\qquad P(T\cap S)=P(\varnothing)=\boxed{0}.
\]
**Answer:** Option A, as shown by the official master-paper options. The official key lists Q12 as Session 1, MCQ, DA, 1 mark.

**Exam lesson:** Translate the verbal conditions into counts before enumerating outcomes. The event intersection is empty; no probability multiplication is needed.

## 2. GATE 2025 DA — Session 5, Q45 (2 marks, MCQ)

**Official sources:** [IIT Roorkee master paper, page 24](https://gate2025.iitr.ac.in/doc/2025/2025_QP/DA.pdf#page=24) · [Official final answer key, page 2](https://gate2025.iitr.ac.in/doc/2025/2025_Key/DA_Keys.pdf#page=2)

**Concept:** Complement rule and repeated independent trials.

Let A be the event that at least one of the 100 fair dice shows 1. Its complement Aᶜ is the event that none shows 1. For one die, the probability of not showing 1 is 5/6. Under the stated independent fair-die experiment,
\[
P(A^c)=\left(\frac56\right)^{100}.
\]
Using the complement axiom,
\[
\boxed{P(A)=1-\left(\frac56\right)^{100}}.
\]
**Answer:** Option C. The official key records Q45 as Session 5, MCQ, DA, 2 marks, key C.

**Exam lesson:** For “at least one” across many independent trials, compute “none” first and subtract from one.

## Provenance and scope

- Identifiers and question context were checked against the official organising-institute master papers.
- Session, question type, marks and answer key were checked against the corresponding official final answer keys.
- This document contains original solution explanations; it does not reproduce the copyrighted question statements.
- Audit date: 29 December 2026.
