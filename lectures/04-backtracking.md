# 04 - Backtracking

> Summary of lecture 04 of Principles of Artificial Intelligence. Not official material.

## The backtracking search system
Backtracking is a *tentative* strategy: it can undo choices.

> **Definition (backtracking).** *Workspace:* one path from the start to the current node, together with the not-yet-tried outgoing arcs of every node on it (initially just the start node). *Rules:* (a) extend the path by an untried arc of the current node; (b) drop the last arc of the path (step back). *Control:* step back only when forced. It stops at a goal node or when every arc of the start node has been tried (failure).

> **Rule (when to step back).** (1) *Dead end:* the current node has no outgoing arcs. (2) *Exhausted crossroads:* every outgoing arc has been tried and failed. (3) *Cycle:* the current node already appears earlier on the path. (4) *Depth bound:* the path has reached a fixed maximum length.

Secondary strategies refine the general control. They can be model-dependent or heuristic, and are of two kinds:

- **Ordering strategy:** ranks the untried arcs and tries the best first.
- **Cutting strategy:** discards some untried arcs altogether.

## BT1: the simple version
BT1 checks only dead ends and exhausted crossroads.

> **Theorem (BT1).** On a *finite, acyclic* directed graph BT1 always halts, and it finds a solution path whenever one exists.

```
BT1(current):
  if goal(current): return []
  for each child new of current:
     sol := BT1(new)
     if sol != fail: return [(current,new)] + sol
  return fail
```
Started as `BT1(start)`. On graphs with cycles it may run forever.

> **Example (4-queens, row-by-row model).** Trying columns left to right, BT1 needs 48 steps with 22 step-backs. Since a board state already encodes the whole path, storing just the current state is enough here.

## Heuristic ordering for n-queens
Rank the squares of the next row before trying them:

- **Diagonal:** prefer squares on short diagonals (score = length of the longest diagonal through the square; lower is better), since they attack fewer squares.
- **Odd-even:** number the squares 1..n left to right in odd rows and right to left in even rows.
- **Attacked squares:** prefer the square that puts the fewest free squares of later rows under attack.

> **Example.** For $n=4$: no heuristic needs 48 steps (22 back); diagonal + left-to-right needs 8 (2 back); diagonal + odd-even solves it in 4 steps with no backtrack.

## Cutting: looking ahead
Keep for each later row $i$ a domain $D_i$ of still-free squares. After placing the $k$-th queen, `Remove(i,k)` deletes from every $D_i$ ($i>k$) the squares attacked by it.

| Algorithm | Extra work after placing queen $k$ | Step back when |
|---|---|---|
| BT1 | none beyond Remove | the current row's domain is empty |
| Forward checking (FC) | Remove for all later rows | some later $D_i$ is empty |
| Partial look forward (PLF) | FC + `Filter(i,j)` for all $k<i<j$ | some later $D_i$ is empty |
| Look forward (LF) | FC + `Filter(i,j)` for all later $i \ne j$ | some later $D_i$ is empty |
| AC1 | repeat LF's filtering until nothing changes | some later $D_i$ is empty |

> **Definition (Filter(i,j)).** Remove a value $e$ from $D_i$ if *no* value in $D_j$ is compatible with it. One pass of filtering can enable further removals, which is why AC1 repeats until a fixed point (arc consistency).

Each step up the table spends more per node but detects dead ends earlier, so fewer nodes are visited.

## Constraint satisfaction model
> **Definition (binary CSP).** Find $(x_1,\dots,x_n) \in D_1\times\dots\times D_n$ with finite domains such that every given binary constraint $C_{ij}\subseteq D_i\times D_j$ holds for $(x_i,x_j)$.

> **Example (n-queens as CSP).** $x_i$ = column of the queen in row $i$, $`D_i=\{1..n\}`$, and $C_{ij}(x_i,x_j)$: $x_i\ne x_j$ and $|x_i-x_j| \ne |i-j|$.

Other examples: assigning distinct horses to riders ($x_i\ne x_j$ for all pairs), and graph colouring ($x_i\ne x_j$ for every edge).

> **Formula (generic cutting).** $`\text{Remove}(i,k): D_i := D_i\setminus\{e \mid \neg C_{ik}(e,x_k)\}`$; $`\text{Filter}(i,j): D_i := D_i\setminus\{e \mid \forall f\in D_j: \neg C_{ij}(e,f)\}`$.

Because these rules never use the meaning of the constraints, they are *model-dependent* strategies, not heuristics. Useful model-dependent orderings: fill next the variable with the *smallest domain*, and fill constrained variables right after each other.

## BT2: the full version
BT2 checks all four conditions: dead end, exhausted crossroads, cycle and depth bound.

> **Theorem (BT2).** On a $\delta$-graph BT2 always halts, and if a solution path no longer than the depth bound exists, it finds one.

```
BT2(path):
  current := last(path)
  if goal(current): return []
  if len(path) >= limit: return fail
  if current occurs earlier in path: return fail
  for each child new of current except its parent:
     sol := BT2(path + [new])
     if sol != fail: return [(current,new)] + sol
  return fail
```

Here `len` counts the arcs of the path, not its nodes.

> **Tip (depth bound).** The depth bound alone guarantees termination, so the cycle test may be dropped when the graph has no short cycles; 2-cycles are still cut by skipping the parent. Then only the current node, its parent and the path length need to be passed.

> **Example (8-puzzle with bound 5).** Combine the bound with a heuristic cut: abandon a node when (path length + misplaced tiles $W$) exceeds the bound, since at least $W$ more moves are needed. Ordering children by Manhattan distance $P$ instead reaches the goal with fewer steps.

> **Mistake.** Setting the depth bound too low: BT2 then reports failure even though a longer solution exists.

## Pros and cons
- Pros: halts and finds a solution within the bound; simple; needs little memory (one path).
- Cons: no guarantee of optimality; an early bad choice is undone only after many steps; the same subgraph may be explored many times.

## In one minute
- Workspace = one path with its untried arcs; extend, or step back when stuck.
- Step back on dead end, exhausted node, cycle or depth bound.
- BT1 (first two conditions) is complete on finite acyclic graphs; BT2 (all four) on $\delta$-graphs within the bound.
- Ordering heuristics (diagonal, odd-even) and cutting (FC, PLF, LF, AC1) reduce the search drastically.
- Binary CSP: variables, finite domains, pairwise constraints; Remove and Filter work for any CSP.
- Fill the variable with the smallest domain first.
- Backtracking is memory-cheap but not optimal and may repeat work.
