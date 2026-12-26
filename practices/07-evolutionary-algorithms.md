# 07 - Evolutionary Algorithms: 8 Queens by Evolution

> Summary of exercise sheet 07 of Principles of Artificial Intelligence. Not official material.

## The task
Solve 8-queens with a genetic algorithm. Population initialisation, the fitness function, threshold selection and replacement are given; the sheet asks for **roulette-wheel selection**, **recombination** (crossover), **repair** and **mutation**. One generation runs: selection, recombination, repair, mutation, replacement - until a population member is a solution or the iteration limit is hit.

## Encoding
> **Definition (individual).** A list of 8 distinct integers 0-7: entry $i$ is the row of the queen in column $i$. Being a permutation, it already rules out two queens in one row or one column; only diagonal clashes remain.

> **Formula (fitness).** $`f(s) = 28 - \#\{\text{queen pairs on a common diagonal}\}`$, where $28 = \binom{8}{2}$ is the number of queen pairs. Queens $(x_a, y_a)$ and $(x_b, y_b)$ share a diagonal if $x_a + y_a = x_b + y_b$ or $y_a - x_a = y_b - x_b$. A solution has $f = 28$.

> **Example.** `[0, 1, 2, 3, 4, 5, 6, 7]` puts all queens on one diagonal: all 28 pairs clash, $f = 0$.

## Selection
- **Threshold (given):** keep individuals with $f >$ a minimum, then refill to the original size by drawing random survivors (oversampling).
- **Roulette wheel (to implement):** draw $N$ individuals with replacement, each with probability proportional to fitness:

> **Formula.** $P(i) = \dfrac{f(s_i)}{\sum_j f(s_j)}$ - in Python `random.choices(pop, weights=[f(s) for s in pop], k=len(pop))`.

Fitter individuals are copied more often, but weak ones still have a chance, which keeps diversity.

## Recombination (two-point crossover)
Pair up consecutive individuals. Draw two cut positions $i < j$ and swap the segment between them; the parts outside stay with their own parent. Two parents give two children.

> **Pitfall.** Swapping segments between permutations usually creates duplicates and missing rows, so children are not valid permutations. That is why a repair step follows.

## Repair
For each child, a value that now appears twice must be replaced by a value that is missing. A clean way (as in partially mapped crossover): the swapped segments define a mapping between values; replace each duplicate *outside* the segment by its partner, repeating until no clash is left.

## Mutation
With probability $p$ (the mutation chance), pick two random positions and swap them. A swap keeps the permutation valid and moves two queens to different rows.

## Replacement (given)
Drop the $k$ weakest of the old population and add the $k$ best of the evolved one ($k = N/2$), so good solutions are never lost (elitism).

## Worked example: crossover and repair
Parents `A = [0,1,2,3,4,5,6,7]`, `B = [7,6,5,4,3,2,1,0]`, cut segment = positions 2-3.
1. Swap segments: `A' = [0,1,5,4,4,5,6,7]`, `B' = [7,6,2,3,3,2,1,0]`.
2. Mapping from the segments: $5 \leftrightarrow 2$, $4 \leftrightarrow 3$.
3. Repair duplicates outside the segment: in `A'`, 4 becomes 3 and 5 becomes 2, giving `[0,1,5,4,3,2,6,7]`; in `B'`, 3 becomes 4 and 2 becomes 5, giving `[7,6,2,3,4,5,1,0]`.
4. Both are valid permutations again; mutation may then swap two entries.

## Parameters and behaviour
- Population size, mutation probability, selection type, threshold and iteration limit are set in the GUI.
- Too little mutation: the population converges to copies of one individual and stalls. Too much: the search becomes random.
- A threshold that is too high can leave nobody selected; roulette avoids this but has weaker pressure.

## Methods
- Permutation encoding to remove row/column conflicts by construction.
- Fitness = non-attacking pairs, checked via diagonal sums and differences.
- Fitness-proportional (roulette) selection with `random.choices`.
- Two-point crossover, followed by repair with a value mapping.
- Swap mutation applied with a given probability.
- Elitist replacement mixing old and new generations.
