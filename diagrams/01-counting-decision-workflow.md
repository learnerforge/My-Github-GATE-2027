# Counting decision workflow

Use this workflow before selecting a formula. The branches encode the assumptions that distinguish permutations, combinations, repetition and stars-and-bars.

```mermaid
flowchart TD
    A([Read the counting task]) --> B{Are outcomes built in stages?}
    B -->|Yes| C{Are cases mutually exclusive?}
    C -->|Yes| D[Add case counts]
    C -->|No| E[Use inclusion–exclusion]
    B -->|No| F{Are selected objects arranged in positions?}
    F -->|Yes| G{Can an object repeat?}
    G -->|Yes| H[Product rule: n^r when each position has n choices]
    G -->|No| I[Permutation: n! / (n-r)!]
    F -->|No| J{Are identical units distributed among labelled groups?}
    J -->|Yes| K{Are all group counts positive?}
    K -->|Yes| L[Stars and bars: C(n-1, k-1)]
    K -->|No| M[Stars and bars: C(n+k-1, k-1)]
    J -->|No| N[Combination: C(n, r)]
    D --> O([Check restrictions and edge cases])
    E --> O
    H --> O
    I --> O
    L --> O
    M --> O
    N --> O
    O --> P{Probability from counts?}
    P -->|Yes| Q[Verify all outcomes are equally likely]
    P -->|No| R([State final count])
    Q --> R
```

## Reading the branches

- **Stages:** multiply conditional choice counts; do not multiply fixed counts when later choices depend on earlier choices.
- **Cases:** add only disjoint cases. If cases overlap, subtract intersections with inclusion–exclusion.
- **Positions:** order matters, so use a permutation model. Repetition changes the number of choices per position.
- **Groups:** stars and bars applies to identical units and labelled groups; distinguish zero-allowed from strictly-positive solutions.
- **Probability:** a ratio of counts is valid only for equally likely elementary outcomes.

## Edge-case reminders

- A PIN may begin with zero; a positive integer cannot.
- A non-empty subset count is (2^n-1), not (2^n).
- For positive solutions, first check (n\geq k); otherwise the count is zero.
- A circular arrangement formula assumes rotations are equivalent and reflections are distinct.
