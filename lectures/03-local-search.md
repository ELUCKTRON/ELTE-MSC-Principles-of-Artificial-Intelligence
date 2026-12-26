# 03 - Local Search

> Summary of lecture 03 of Principles of Artificial Intelligence. Not official material.

## Levels of control
Every search system runs the same loop: keep some data, pick an applicable rule, apply it, repeat until a stop condition holds. The *control strategy* that picks the rule has three layers:

- **General:** independent of the problem and of how it was modelled.
- **Model-dependent:** uses the structure of the model (e.g. the order in which operators are tried).
- **Heuristic:** extra problem knowledge built into the algorithm itself, not into the model.

> **Definition (irrevocable vs tentative).** An *irrevocable* strategy never undoes a step (local search, evolutionary algorithms, resolution). A *tentative* one can go back and try another option (backtracking, graph search, rule-based reasoning).

## Local search
The workspace holds only *one current node* plus a small neighbourhood. It starts at the start node and in each step replaces the current node with a better child. It stops at a goal or when no step is possible.

> **Definition (evaluation function).** A function $f$ (also called objective, fitness or heuristic function) estimating how promising a node is; here smaller is better.

### How the search "sees" the graph
A search with little memory forgets nodes, so when it reaches one again it treats it as new. Effectively it walks the *straightened* graph: a tree containing every path from the start. Cycles disappear, but a node can appear many (even infinitely many) times. Two-way arcs blow this tree up, so it helps to forbid stepping straight back to the parent - which costs only one extra stored node.

## Hill climbing
Keep the current node and its parent; always move to the best child other than the parent.

> **Method (hill climbing).** `current := start; while current not in T: current := argmin_f(children(current) - parent(current)); return current`.
> If there are no children, report failure; if the parent is the only child, step back to it.

The pure version never moves to a worse node, so it halts when no child improves.

> **Mistake.** Expecting hill climbing to work without a strong heuristic. One bad choice leads into a dead end, and on plateaus (neighbours with equal $f$) or near local optima it can circle forever, because it cannot detect cycles.

Fixes: several current nodes (*local beam search*), several runs from different starts (*random-restart*), dropping greediness (*simulated annealing*), remembering recent nodes (*tabu search*).

## Tabu search
Besides `current`, store the best node so far `opt` and a *tabu set* of the last few current nodes.

> **Method (tabu search).** Each step: move to the best child not in the tabu set; add it to the tabu set (dropping the oldest); if $f(\text{current}) < f(\text{opt})$, set opt := current. Stop when opt is a goal or opt has not improved for a long time. If every child is tabu, take the best child anyway.

Advantage: cycles shorter than the tabu list are recognised, so it can escape local optima and plateaus. Drawbacks: the right tabu size is only found by experiment, and a weak heuristic still leads astray.

## Simulated annealing
Pick a *random* child instead of the best one.

> **Rule (acceptance).** If $f(\text{new}) \le f(\text{current})$, accept. Otherwise accept with probability $P = e^{-(f(\text{new}) - f(\text{current}))/T_k}$, i.e. accept when this value exceeds a uniform random number in $[0,1]$.

The bigger the worsening, the less likely it is accepted. The *temperature* $T$ follows an *annealing schedule* $(T_k, L_k)$: use $T_1$ for $L_1$ steps, then $T_2$ for $L_2$ steps, and so on, with $T_k$ decreasing.

> **Example.** Current value 107, new value 120, so the worsening is 13. At $T=50$: $e^{-0.26}\approx 0.77$; at $T=10$: $e^{-1.3}\approx 0.27$; at $T=1$: about $2\cdot 10^{-6}$. Early on bad moves are often taken (exploration); late, almost never (pure descent).

## When is local search worth it?
Only with a strong heuristic, because one wrong irrevocable step can be fatal. A good evaluation function steers away from dead ends and cycles. A *strongly connected* graph has no dead ends, which suits local search; in a directed tree nearly every branch is a dead end, so only a perfect evaluation function would succeed.

## Heuristics
> **Definition (heuristic).** Problem-specific extra knowledge built into the algorithm to find a (better) solution or to cut computing cost - with no guarantee that it does.

Trade-off: more heuristic information makes each rule choice more expensive but cuts the number of iterations; the total cost is lowest somewhere in between.

> **Example (8-puzzle heuristics).** *Misplaced tiles* $W$: count of tiles not in their goal square. *Manhattan* $P$: sum over tiles of horizontal plus vertical distance to the goal square. *Frame* $F$: penalty 1 for each edge tile not followed clockwise by its correct successor, and 2 for each corner holding the wrong tile. With $W$ hill climbing can get stuck on ties; $P$ separates the children better and reaches the goal in a few steps.

> **Example (black & white stones).** Use the inversion count $I$ = number of (black, white) pairs still in the wrong order. A refined version $2I$ minus a small bonus breaks ties between states with equal $I$.

## In one minute
- Control = general + model-dependent + heuristic; strategies are irrevocable or tentative.
- Local search keeps one node and greedily moves to a better neighbour using $f$.
- Hill climbing: simple, but stuck at dead ends, local optima and plateaus.
- Tabu search remembers recent nodes to break short cycles and tracks the best node.
- Simulated annealing accepts worse moves with probability $e^{-\Delta f/T}$, with $T$ falling over time.
- Local search needs a strong heuristic and suits strongly connected graphs.
- 8-puzzle heuristics: misplaced tiles, Manhattan distance, frame penalty.
