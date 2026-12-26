# 05 - Graph Search: the Cat in the Labyrinth

> Summary of exercise sheet 05 of Principles of Artificial Intelligence. Not official material.

## The task
A cat moves N/E/S/W through a grid labyrinth with walls. Two problems:
1. **Cat to door:** reach a door square.
2. **Eat the donuts, then exit:** visit every donut square, then reach a door.

The sheet asks for the general graph-search loop, four evaluation functions (depth-first, breadth-first, look-forward, A*), the Manhattan heuristic, and the state space of the donut problem. The GUI shades the expanded nodes so the search effort of each algorithm is visible.

## General graph search
One loop serves every algorithm; only the evaluation function $f$ that picks the next node changes.

> **Notation.** $G$: nodes discovered so far. OPEN: discovered but not yet expanded. $g(n)$: cost of the best known path from the start to $n$. $\pi(n)$: parent of $n$ on that path. Every move costs 1 here.

1. Initialise $G =$ OPEN $`= \{s\}`$, $g(s) = 0$, $\pi(s) =$ none.
2. If OPEN is empty, fail.
3. Pick $n \in$ OPEN with the smallest $f(n)$; add it to the expanded list.
4. If $n$ is a goal, stop and return it.
5. Remove $n$ from OPEN. For each successor $m$: if $m \notin G$ or $g(n) + 1 < g(m)$, set $g(m) = g(n) + 1$, $\pi(m) = n$ and put $m$ into OPEN (and into $G$).
6. Go to step 2.

The path is rebuilt backwards from the goal by following $\pi$ until the start; the action of each step comes from the position difference.

> **Pitfall.** Test for the goal when a node is **selected** for expansion, not when it is generated; otherwise A* loses its optimality guarantee.

## Evaluation functions
| Algorithm | $f(n)$ | Behaviour |
|---|---|---|
| Depth-first | $-g(n)$ | deepest node first; finds *a* path, often long |
| Breadth-first | $g(n)$ | level by level; shortest path when all steps cost 1 |
| Look-forward (greedy) | $h(n)$ | heads straight for the target; fast, not optimal |
| A* | $g(n) + h(n)$ | optimal if $h$ never overestimates |

> **Definition (admissible heuristic).** $h$ is admissible if $`h(n) \le h^*(n)`$, the true remaining cost, for every $n$. With an admissible $h$, A* returns a cheapest path.

## Heuristics
> **Formula (straight line).** $h_E(n) = \sum_{t \in T} \sqrt{(r - r_t)^2 + (c - c_t)^2}$.

> **Formula (Manhattan).** $h_M(n) = \sum_{t \in T} |r - r_t| + |c - c_t|$.

$T$ is the set of target positions. With a single target and 4-direction moves, Manhattan is admissible and tighter than the straight line. Summing over **several** targets can overestimate (one route may pass near several donuts), so A* is then no longer guaranteed optimal - but it usually expands far fewer nodes.

## The donut problem's state space
> **Definition (state).** Position of the cat **plus** the tuple of donut positions not yet eaten. Position alone is not enough: the same square with different donuts left is a different situation.

- **Start:** cat position and all donut positions from the board.
- **Successors:** each legal move (inside the grid, not a wall); if the new square holds a remaining donut, drop it from the tuple.
- **Targets for $h$:** the remaining donuts if any, otherwise the doors.
- **Goal:** no donuts left and the cat stands on a door.
- States must be hashable (frozen dataclasses with tuples) so they can live in sets and dicts.

## Worked example
Open 3x3 grid, cat at $(1,0)$, door at $(1,2)$, no walls; the shortest path has length 2.
- BFS expands by increasing $g$: the start, then its three neighbours $(0,0)$, $(2,0)$, $(1,1)$, and so on until the door is selected at $g = 2$.
- A* with Manhattan: $f(1,0) = 0 + 2$, $f(1,1) = 1 + 1 = 2$, $f(1,2) = 2 + 0 = 2$, while the detour squares $(0,0)$ and $(2,0)$ get $f = 1 + 3 = 4$. A* expands only the three squares of the shortest path.
- Greedy also goes straight here, but a wall between cat and door could lure it into a dead end that A* would abandon once $g$ grows.

## Methods
- One graph-search loop with OPEN, $g$, parent map and set difference for bookkeeping.
- Evaluation functions as callable classes that read the shared $g$ table.
- Straight-line and Manhattan distance summed over target positions.
- Path reconstruction from the parent map.
- Enlarging the state (position + remaining donuts) to model a multi-goal task.
