# 02 - State-Space Model

> Summary of lecture 02 of Principles of Artificial Intelligence. Not official material.

## Modelling before searching
Solving a problem with AI has two stages: first *model* the task (state-space, problem reduction, decomposition, constraint or logical model), then run a *search* algorithm (local search, backtracking, graph search, evolutionary algorithm, resolution, rule-based reasoning) on the model's graph.

> **Definition (problem space).** The set of all candidate answers; the solutions are the correct ones among them.

What helps the search: shrink the problem space to plausible answers, pick a starting item, define *neighbours* so the space can be walked systematically, and rank the items met during the walk.

> **Example (travelling salesman).** With $n$ cities and known pairwise costs, a tour starting at home is a permutation of the other cities, so there are $(n-1)!$ tours: 24 for 5 cities, about $6\cdot 10^{62}$ for 50. Reversed tours have the same cost, so half are redundant.

## Path-finding problems and $\delta$-graphs
Many problems become: find a goal node, or a (cheapest) path to one, in a directed, arc-weighted graph.

> **Definition ($\delta$-graph).** A directed graph $R=(N,A,c)$ where every node has finitely many outgoing arcs and every arc cost is at least some constant $\delta>0$. The graph itself may be infinite.

> **Notation.** Children of $n$: $`\Gamma(n)=\{m \mid (n,m)\in A\}`$. Path cost: $c(\alpha)=\sum_i c(n_{i-1},n_i)$. Optimal cost $`c^*(n,m)`$ is the minimum over all paths $n \to m$ ($\infty$ if none).

The $\delta$-property is what makes the optimum well defined even with infinitely many paths: long paths become arbitrarily expensive.

> **Definition (graph representation).** A triple $(R,s,T)$: a $\delta$-graph $R$, a start node $s$ and a set of goal nodes $T\subseteq N$. A solution is a goal node, a path $s \to T$, or an optimal path $`s \to^* T`$.

## Search systems
A path-finding algorithm starts at $s$, repeatedly picks a new current node among the children of nodes already reached, may remember part of the explored graph, and stops at a goal.

> **Method (search system).** `DATA := initial; while not done(DATA): pick an applicable rule R; DATA := R(DATA)`. Three parts: the *global workspace* (what is remembered), the *search rules* (precondition + effect) and the *control strategy* (chooses the rule using general principles plus heuristics).

> **Definition (evaluation criteria).** *Sound*: if it stops, the answer is right. *Complete*: finds a solution whenever one exists. *Optimal*: finds the best solution. Plus time complexity (iterations times cost per iteration) and space complexity (workspace size).

## The state-space model
> **Definition (state-space model).** (1) A *state space*: all value combinations of the data describing the problem, often a subset of a base set cut out by an *invariant*. (2) *Operators* mapping states to states, each with a precondition and an effect. (3) Initial state(s). (4) Goal state(s) or a goal condition.

| State-space model | State graph |
|---|---|
| state | node |
| operator applied to a state | directed arc |
| operator cost | arc cost |
| initial / goal state | start / goal node |
| operator sequence | directed path |

A solution is a path from the start to a goal node. The state space is *not* the problem space: usually the problem space consists of operator sequences (paths from the start), and even when the answer is a single state, a path is needed to reach it.

> **Example (Tower of Hanoi).** State: array in $`\{1,2,3\}^n`$ giving the peg of each disc. Operator `Move(from,to)`: allowed if the pegs differ, `from` has a disc, and `to` is empty or its top disc is larger; effect: that disc's entry becomes `to`. Start $[3,\dots,3]$, goal $[1,\dots,1]$.

## Graph complexity and better models
How hard the search is depends on the number of nodes and arcs, the *branching factor* (average number of outgoing arcs), and how many cycles of which lengths exist.

> **Rule.** Of several models for the same problem, prefer the one with the smallest problem space - typically by lowering the branching factor through stricter preconditions.

> **Example (n-queens, three models).** (1) Board with exactly $n$ queens, operator swaps a queen with an empty square: branching factor $n(n^2-n)$ - huge.
> (2) Allow fewer queens, start from an empty board, place queens *row by row* and only while the board has no attack (the new queen itself is not checked): branching factor at most $n$, fewer than $n^n$ candidate solutions.
> (3) Like (2), but the state also stores `next_row` and marks attacked squares, and a queen goes only on a free square. The precondition becomes a constant-time lookup, the effect marks the new attacks in later rows in linear time, and the goal test is just `next_row = n+1`.

> **Tip.** Adding redundant bookkeeping to the state (next free row, attacked squares, count of satisfied clauses) makes operators and goal tests cheap.

## More example models
- **8-puzzle:** a 3x3 permutation of 0..8 plus the blank's position; `Move(dir)` swaps the blank with its neighbour in one of four directions if it stays on the board.
- **Black & white stones:** $n$ black, $m$ white stones and one gap in a row; a stone slides into the gap or jumps over one stone into it; goal: all whites before all blacks.
- **TSP as states:** sequences of visited cities (home excluded); `Goto(city)` appends a city not yet in the sequence; goal: length $n-1$.
- **SAT:** state is a truth vector; `Change(i)` flips variable $i$; goal: the CNF formula is true. A better model assigns variables one by one (true/false) and keeps a counter of satisfied clauses; goal: counter equals the number of clauses.
- **Blocks world:** state is a consistent set of facts like `on(C,B)`, `clear(A)`, `handempty`; operators `pickup`, `putdown`, `stack`, `unstack` each require some facts and replace them with others.

> **Mistake.** Confusing the size of the state graph with the size of the problem space: one state graph can contain many more paths than nodes, and the paths are what the search really explores.

## In one minute
- AI problem solving = modelling + searching.
- A path-finding problem is a graph representation $(R,s,T)$ on a $\delta$-graph.
- Search systems consist of workspace, rules and control strategy; judge them by soundness, completeness, optimality, time and space.
- State-space model = states (with invariant), operators (precondition + effect), initial and goal states.
- States become nodes, operators become arcs, solutions become paths.
- Good models keep the branching factor small; extra fields in the state make operators cheap.
