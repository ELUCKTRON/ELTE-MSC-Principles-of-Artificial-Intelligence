# 05 - Graph Search

> Summary of lecture 05 of Principles of Artificial Intelligence. Not official material.

## The graph-search system
Unlike backtracking, graph search remembers *every* path it has discovered, so it can switch to any promising branch at any time.

> **Definition (graph search).** *Workspace:* the *search graph* $G$ (the explored part of the representation graph, made of initial segments of paths from the start) and the set *OPEN* of nodes whose children are not yet (well) known. Initially $G$ and OPEN contain only the start. *Rule:* expand an open node (generate its children). *Control:* pick the open node with the best value of an evaluation function $f: \text{OPEN}\to\mathbb{R}$. It stops when a goal node is *chosen for expansion* or OPEN is empty.

## Bookkeeping: parent pointers and costs
> **Definition (parent pointer and cost).** $\pi(m)$ is one parent of $m$ in $G$ ($\pi(\text{start})=\text{nil}$); the pointers form a spanning tree from which the solution path is read off at the end. $g(m)$ is the cost of the path to $m$ found so far ($g(\text{start})=0$).

> **Definition (correct node / graph).** Node $m$ is *correct* if $g(m)$ equals the cost of the path given by the $\pi$ pointers, and that path is a cheapest path to $m$ within $G$. $G$ is correct if all its nodes are.

> **Rule (updating a child m of the expanded node n).** (1) $m$ is new: set $\pi(m):=n$, $g(m):=g(n)+c(n,m)$, add $m$ to OPEN. (2) $m$ is known but $g(n)+c(n,m)<g(m)$: redirect $\pi(m):=n$, lower $g(m)$, and put $m$ back into OPEN. (3) Otherwise do nothing.

> **Pitfall.** After case (2), the descendants of $m$ still carry the old, too-high costs, so $G$ is temporarily incorrect. Options: walk the subtree and fix it; avoid the situation with a good $f$; or simply reopen $m$ and let the search fix things - at the price of expanding some nodes several times.

```
G := {start}; OPEN := {start}; pi(start) := nil; g(start) := 0
loop
  if OPEN empty: return no solution
  n := node in OPEN with minimal f
  if goal(n): return path via pi
  remove n from OPEN
  for each child m of n (except pi(n)):
     if m not in G or g(n)+c(n,m) < g(m):
        pi(m) := n; g(m) := g(n)+c(n,m); add m to OPEN
  add n's arcs to G
```

> **Theorem (general graph search).** In a $\delta$-graph every node is expanded only finitely often. In a *finite* $\delta$-graph the search always halts and finds a solution if one exists.

> **Definition (decreasing evaluation function).** $f$ never grows, and strictly drops, for a node whenever a cheaper path to it is found ($g$ itself is an example). With such an $f$ the search graph becomes correct again at certain *threshold* expansions, and incorrect nodes are never expanded.

## Uninformed strategies
| Algorithm | $f$ | Result |
|---|---|---|
| Depth-first | deeper first ($f=-g$ with unit costs) | nothing guaranteed; needs a depth bound on infinite graphs |
| Breadth-first | $f=g$ with all $c=1$ | finds a *shortest* (fewest arcs) solution, even on infinite $\delta$-graphs; each node expanded at most once |
| Uniform-cost | $f=g$ | finds a *cheapest* solution, even on infinite $\delta$-graphs; each node expanded at most once; like Dijkstra |

Tie-breaking rules between equal $f$ values can still use heuristics.

> **Mistake.** Depth-first *graph* search is not the same thing as backtracking, even though both are often called "depth-first search": graph search keeps the whole explored graph.

## Heuristic functions
> **Definition (heuristic).** $h(n)$ estimates the remaining optimal cost $`h^*(n)=c^*(n,T)`$, the cheapest cost from $n$ to any goal node.

> **Definition (properties of h).** *Non-negative:* $h(n)\ge 0$. *Admissible:* $`h(n)\le h^*(n)`$ for all $n$ (never overestimates). *Monotone (consistent):* $h(n)-h(m)\le c(n,m)$ for every arc $(n,m)$.

> **Property.** A monotone $h$ that is 0 on goal nodes is admissible. For the 8-puzzle, misplaced tiles $W$ and Manhattan distance $P$ are non-negative, admissible and monotone; so is the zero function (a "fake" heuristic).

## Informed strategies
| Algorithm | $f$ and condition | Result |
|---|---|---|
| Look-ahead (greedy) | $f=h$ | nothing guaranteed |
| A | $f=g+h$, $h\ge 0$ | finds a solution if one exists, even on infinite $\delta$-graphs |
| A* | A with admissible $h$ | finds an *optimal* solution |
| $A^c$ | A* with monotone $h$ | optimal, and every node expanded at most once |

Why A* is optimal: with $`h\le h^*`$, $f=g+h$ never overestimates the cost of the best solution through a node, so the search cannot close on a goal while a cheaper route is still open.

> **Example.** Arcs: $S\to A$ cost 1, $S\to B$ cost 4, $A\to B$ cost 2, $A\to G$ cost 6, $B\to G$ cost 2. Heuristic: $h(S)=4, h(A)=3, h(B)=2, h(G)=0$ (admissible). Expand $S$: $f(A)=1+3=4$, $f(B)=4+2=6$. Expand $A$: $B$ is reached more cheaply ($g=3$, $f=5$), $G$ gets $f=7$. Expand $B$: $G$ improves to $g=5$, $f=5$. Expand $G$: done, path $S\to A\to B\to G$ with cost 5.

> **Example (8-puzzle).** Greedy search with $f=W$ may reach a goal quickly, but without any optimality guarantee; A* with $f=g+W$ or $f=g+P$ guarantees a shortest solution, and $P$, being better informed, expands fewer nodes.

## In one minute
- Graph search stores the explored graph $G$ and the frontier OPEN, always expanding the open node with the lowest $f$.
- $\pi$ pointers and $g$ costs are updated when a cheaper path is found; improved nodes are reopened.
- Breadth-first finds shortest, uniform-cost finds cheapest solutions.
- $h$ estimates remaining cost: admissible means never overestimating; monotone means consistent across arcs.
- A: $f=g+h$; A* adds admissibility (optimal); $A^c$ adds monotonicity (each node expanded once).
- Stop only when a goal is *selected for expansion*, not when it is first generated.
