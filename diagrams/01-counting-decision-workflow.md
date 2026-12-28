# Involution structure for counting

This diagram visualizes the cycle decomposition used in official GATE DA 2026 Session 8 Q33. It complements the general formula-selection flow in the counting practice supplement.

\`\`\`mermaid
flowchart TD
    A([Permutation f on a finite labelled set]) --> B{Does f composed with itself equal identity?}
    B -->|No| C[Not an involution]
    B -->|Yes| D[Every cycle length divides 2]
    D --> E[Only fixed points and pairwise swaps]
    E --> F{Choose j disjoint swaps}
    F --> G[Choose 2j elements: C(n, 2j)]
    G --> H[Pair them: (2j)! / (2^j j!)]
    H --> I[Remaining n - 2j elements are fixed]
    I --> J[Count for this j: n! / ((n-2j)! 2^j j!)]
    J --> K[Sum over j = 0 to floor(n/2)]
    K --> L([Total involutions])
\`\`\`

## Why only 1-cycles and 2-cycles?

If \`f(f(x)) = x\`, then every element returns to itself after at most two applications. A cycle of length three or more cannot satisfy this condition. Thus each element is either fixed or belongs to exactly one swap.

## Counting exactly j swaps

For \`n\` labelled elements:

1. Choose the \`2j\` elements that will be swapped: \`C(n, 2j)\`.
2. Pair those elements into \`j\` unordered pairs: \`(2j)! / (2^j j!)\`. Division by \`2^j\` removes the order within each pair; division by \`j!\` removes the order of the pairs.
3. Every remaining element is fixed.

Therefore, the number of involutions with exactly j swaps is

\`a(n,j) = n! / ((n-2j)! * 2^j * j!)\`.

Summing all possible values of j gives

\`I(n) = sum[j=0..floor(n/2)] n! / ((n-2j)! * 2^j * j!)\`.

For four elements, the cases j=0, 1, 2 contribute 1, 6, 3, respectively, so \`I(4) = 10\`, matching the accepted NAT value for the mapped official question. The official key cross-check is documented in PR #9 and the worked-solution file.
