# 07 - Evolutionary Algorithms

> Summary of lecture 07 of Principles of Artificial Intelligence. Not official material.

## The idea
An evolutionary algorithm (EA) works on a whole *population* of candidate answers at once and keeps changing it so that it improves over time, until a solution (or the best individual found) shows up. Replacing the population cannot be undone, so the control strategy is *irrevocable*.

> **Definition (fitness function).** A function measuring how close an individual is to a correct answer; it is the heuristic of an EA.

> **Method (EA loop).** Start from a mostly random population. In each generation: pick parents from the current population, breed children from them, mutate the children, then build the next population from the old one plus the children. Stop when a goal individual appears or the overall fitness stops changing.

The four operators:
- **Selection:** favour better individuals as parents.
- **Recombination / crossover:** combine pairs of parents into children.
- **Mutation:** change children slightly at random.
- **Replacement:** form the next population from the old one and the children.

Designing an EA means choosing: the individuals and their encoding, the fitness function, the four operators, the initial population and stop condition, and the *strategy parameters* (population size, mutation probability, offspring rate, replacement rate). A showcase application is neuroevolution, e.g. evolving networks that play a platform video game.

## Example encodings
| Problem | Individual and code | Fitness |
|---|---|---|
| n-queens, v1 | row of the queen in each column (repeats allowed) | number of non-attacking queen pairs (max 28 for $n=8$) |
| n-queens, v2 | permutation of rows, so no shared rows or columns | same |
| SAT | bit string, one bit per variable | number of satisfied clauses |
| TSP | permutation of the cities except home | tour cost (minimise) |
| Graph colouring, direct | colour of each vertex | number of correctly coloured edges |
| Graph colouring, indirect | order in which vertices are coloured greedily with the lowest allowed colour | number of vertices that could be coloured |
| Rock-paper-scissors strategy | one reply (0,1,2) for each of the $3^4=81$ histories of the last two rounds; $3^{81}$ strategies | score over test games: +1 win, 0 draw, -1 loss |

> **Pitfall.** When the code must be a permutation, ordinary crossover produces duplicates. Either *repair* the children afterwards or use permutation-preserving operators.

## Representation
An individual is encoded as a *chromosome*, usually a sequence of signals; a *gene* is a signal (or block of signals) at a fixed position describing one property. A good code changes the individual only a little when one signal changes. Common forms: fixed-length arrays of numbers, bit strings, permutations.

## Selection
Good individuals should be preferred, but weak ones still need some chance, so selection is random.

- **Roulette wheel:** probability proportional to fitness.
- **Ranking:** probability proportional to the rank in the fitness order.
- **Tournament:** draw random groups and take the best of each.
- **Culling:** drop everyone below a threshold, then pick randomly among the rest.

> **Example (roulette wheel).** Fitness values 4, 3, 2, 1 (total 10) give selection probabilities 0.4, 0.3, 0.2, 0.1.

## Recombination
Children should inherit properties of both parents, and any invariant of the code (e.g. being a permutation) must survive.

- **k-point crossover:** choose random cut points and swap every second segment.
- **Uniform crossover:** swap the signals at randomly chosen positions only.
- **Partially matched crossover (permutations):** swap one random segment, then fix duplicates outside it by exchanging them according to the pairs the swap created.
- **Cycle crossover (permutations):** pick a position and swap the values there; find the other position in the same child that now holds the duplicated value and swap there too; continue until no duplicate remains.
- **Real vectors:** *general* recombination $u_i=c_i a_i+(1-c_i)b_i$ with a separate random $c_i\in[-h,1+h]$ per coordinate (child near the box spanned by the parents); *linear* recombination uses one $c$ for all coordinates (child on the line through the parents).

> **Example (one-point crossover).** Parents `00101` and `11110`, cut after position 2: children `00110` and `11101`.

## Mutation
Every position changes independently with a small probability $p$.

- Real numbers: add a small random amount scaled to the domain.
- Bits: flip the bit ($z_i = 1-x_i$) when a random number is below $p$.
- Permutations: swap two signals, rotate a segment, or reverse/shuffle a segment.

## Replacement
Selected members of the old population are swapped for selected children. Let $u$ = offspring rate (children inserted) and $v$ = replacement rate (individuals removed), both divided by the population size.

> **Rule.** $u=v$: straight exchange. $u<v$: some children must be inserted more than once. $u>v$: some children must be discarded. Two selections are always involved (who leaves, who enters); $u\ne v$ needs one more, to decide which children are repeated or dropped.

> **Mistake.** Mutation rate too high turns the EA into random search; too low and the population loses diversity and stalls in a local optimum.

## In one minute
- EA = population-based, irrevocable search guided by a fitness function.
- Loop: select, recombine, mutate, replace; stop at a goal or when fitness stagnates.
- The encoding (array, bits, permutation; direct or indirect) is the key design choice.
- Selection: roulette, ranking, tournament, culling - always random with a bias.
- Permutation codes need repair or special crossovers (partially matched, cycle).
- Mutation flips or perturbs signals with small probability; replacement mixes old and new.
