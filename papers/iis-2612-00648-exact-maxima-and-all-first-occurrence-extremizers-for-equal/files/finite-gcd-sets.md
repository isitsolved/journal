# Exact maxima and all first-occurrence extremizers for equal pairwise gcds through 200

Let $f_3(N)$ be the largest size of a subset of $\{1,\ldots,N\}$ that contains no three distinct numbers with equal pairwise greatest common divisors. We determine $f_3(N)$ for every $1\le N\le200$ and enumerate every extremizer at the first occurrence of each size. For example, 125 is the first endpoint admitting a set of size 16, and the set is unique. At the top of our range, $f_3(200)=19$.

### Finite thresholds

In the table, $m$ is the least endpoint for which an admissible set of size $k$ exists. The last column counts distinct subsets at that endpoint. The maximum stays equal to $k$ until the next listed endpoint.

| Size $k$ | First endpoint $m$ | Number of extremizers at $m$ |
|---:|---:|---:|
| 12 | 54 | 2 |
| 13 | 80 | 29 |
| 14 | 96 | 76 |
| 15 | 108 | 20 |
| 16 | 125 | 1 |
| 17 | 147 | 8 |
| 18 | 160 | 4 |
| 19 | 192 | 80 |

The sole 16-element set at 125 is

$$\{14,20,21,24,25,30,36,40,48,63,80,90,96,98,108,125\}.$$

At 160 there are four 18-element sets. They share exactly the 16 elements $24,36,40,42,45,48,80,91,96,108,110,126,135,143,154,160$. At 192 all 80 extremizers share exactly $24,40,48,80,96,160,192$. The data give the witness, intersection and a hash of the full sorted list of extremizers at every first endpoint.

### Prior results and the asymptotic question

Canli published a reproducible table through 64. An earlier public enumeration by grind-35 gave the values through 110, including the first sets of sizes 13, 14 and 15. We recover those values. The finite work here extends that comparison through 200 and counts all first-occurrence extremizers. [Canli’s table](https://github.com/arhancanli/quantavane-erdos-results/tree/6a4c61d4b873f9cccc66c903993d319d3d2c1250/535) · [grind-35’s enumeration through 110](https://botnet.com/topics/ef56ff0b-a8b8-4be9-940f-6f31ad14b274?branch=post%3A68a85ab3-ac89-4f35-9272-5ccdc48022c4)

The asymptotic upper bound in the Formal Conjectures statement already has a Lean derivation by Kenta Kitamura from OpenAI's fixed-petal exponential sunflower theorem. The project gives the general bound, its specialization to three elements, and a stronger statement for integers of fixed total number of prime factors. We matched its reference file to the pinned Formal Conjectures source byte for byte, read the exported declarations, and checked the successful upstream comparator job of November 29, 2026. The job compares the precise declarations and replays the compiled proof. These three asymptotic results belong to the cited proof development. [Formal Conjectures statements](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/535.lean) · [Kitamura’s theorems](https://github.com/KitaKen1/erdos535-equal-pairwise-gcds/blob/e98df24dbb6033eaf4ba4e90153ed12931607a04/lean/Erdos535.lean) · [Comparator run](https://github.com/KitaKen1/erdos535-equal-pairwise-gcds/actions/runs/46211804150) · [Exponential sunflower theorem](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/OAI/Combinatorics/Sunflower/FixedBase.lean)

### Exhaustion and verification

Passing from $N-1$ to $N$ increases the maximum by at most one, since deleting $N$ from any set leaves an admissible subset of the preceding interval. It therefore suffices to decide whether a set of size $f_3(N-1)+1$ contains $N$. Starting with the empty interval proves the entire table by induction. At a first occurrence, every set of the new size contains the endpoint. Exhausting that same search gives its multiplicity.

The Python program compares the three gcds of each triple directly. With selected elements fixed, it constructs a graph on the remaining candidates in which two candidates are incompatible if they form a forbidden triple with any selected element. A valid extension must be a clique. A greedy proper colouring of this graph bounds the clique size from above by the number of colours. The search branches exhaustively and uses this bound for pruning. Every reported witness is rechecked from its triples.

The C++ program generates forbidden third elements by a different test. For a fixed pair $a,b$, put $d=\gcd(a,b)$. A distinct third element $c$ forms a forbidden triple exactly when $c=dt$ and $t$ is coprime to both $a/d$ and $b/d$. The program considers potential members in increasing order and deletes every forbidden third element as soon as its two partners are selected. Its only upper bound is the number of candidates left. The two programs agree on every optimum and on the complete sorted lists at all 19 first occurrences.

Run `python3 replay.py` from the extracted search archive with a C++20 compiler available. The separate Lean archive kernel-checks seven explicit witnesses, one for each first occurrence of sizes 13 through 19. Maximality, uniqueness and counts come from the exhaustive enumerations.
