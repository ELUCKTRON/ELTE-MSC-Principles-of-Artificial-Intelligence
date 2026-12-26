# 03 - Local Search: the Sliding Puzzle

> Summary of exercise sheet 03 of Principles of Artificial Intelligence. Not official material.

## The task
Solve the 8-puzzle with **local search**: implement two heuristics (misplaced tiles, Manhattan distance) and two algorithms (hill climbing, tabu search) inside a given GUI framework. The search functions are generators that `yield` every visited state so the GUI can animate them.

## State-space model of the puzzle
> **Definition (state).** A tuple of 9 integers: the 3x3 board read row by row, with `0` for the blank. The goal used here is `(1, 2, 3, 8, 0, 4, 7, 6, 5)` - the tiles run clockwise around the empty centre.

- **Operators:** slide the blank left, right, up or down, i.e. swap it with the neighbour at index offset $-1, +1, -3, +3$. Which offsets are legal depends on the blank's position (a corner allows 2, an edge 3, the centre 4).
- **Start state:** produced by applying a number of random legal moves to the goal, so it is always solvable.
- `next_states(s)` returns the set of states one move away; `is_goal_state(s)` compares with the goal.

## Heuristics
Local search ranks neighbours by a heuristic $h$ (lower is better, $h=0$ at the goal).

> **Formula (misplaced tiles).** $h_1(s) =$ number of tiles $1..8$ that are not on their goal square (the blank is not counted).

> **Formula (Manhattan distance).** $`h_2(s) = \sum_{t=1}^{8} |r_t - r_t^*| + |c_t - c_t^*|`$, where $(r_t, c_t)$ is the row/column of tile $t$ (index $i$ gives $`r = i \,//\, 3`$, $c = i \bmod 3$) and the star marks its goal position.

$h_2 \ge h_1$ always, because every misplaced tile is at least one step away; $h_2$ separates states better.

> **Pitfall.** Do not count the blank. When it is away from the centre it would add 1 to $h_1$ (and 1 or 2 to $h_2$), so one move before the goal the estimate would already be 2: too high. Skip value 0.

## Hill climbing
Always move to the best-looking neighbour; never look back further than one step. The skeleton keeps the current state and its parent, which suggests three cases per step:

1. No neighbours at all: fail (return `None`).
2. The only neighbour is the parent: step back to the parent.
3. Otherwise: move to the neighbour with the smallest $h$ among `next_states(current) - {parent}`, and the old current becomes the parent.

Repeat until the goal is reached, yielding each state.

> **Warning.** Hill climbing is greedy and memoryless: it can get stuck in local minima or loop between equally scored states. It is fast but incomplete.

## Tabu search
Like hill climbing, but with a short-term memory that forbids revisiting recent states, so it can walk *through* worse states to escape local minima.

1. `current` = start, `best` = start, tabu list $T$ empty, counter of steps without improvement = 0.
2. While `current` is not the goal and the counter is below `long_time`:
   - Candidates = `next_states(current) - T` (set difference). If the state has no neighbours, fail; if all of them are tabu, take the best neighbour anyway.
   - Move to the candidate with the smallest $h$ - even if it is worse than `current`.
   - Append the new `current` to $T$; drop the oldest entry when $|T| >$ `tabu_len` (FIFO).
   - If $h(\text{current}) < h(\text{best})$: update `best` and reset the counter; else increment it.
3. Yield every state along the way.

> **Rule.** Short tabu lists allow cycles; very long ones block useful moves. `long_time` is the stop criterion when the optimum stops improving.

## Worked example
State `(1, 2, 3, 8, 4, 0, 7, 6, 5)`: blank at index 5, tile 4 at index 4 instead of 5.
- $h_1 = 1$ (only tile 4 misplaced), $h_2 = 1$ (one column off).
- Legal blank offsets at index 5: $-1, -3, +3$, giving neighbours by swapping with index 4, 2 or 8.
- Swapping with index 4 gives the goal ($h = 0$); the other two neighbours misplace an extra tile ($h_1 = 2$). Hill climbing picks the goal in one step.

## Methods
- Encode the board as a flat tuple; legal moves via a per-position table of index offsets.
- Misplaced-tile count and Manhattan distance (index to row/column with `//` and `%`).
- Hill climbing with parent exclusion and three-case step rule.
- Tabu search with a FIFO tabu list, set difference for candidates, best-so-far and stagnation counter.
- Generators that `yield` each state for step-by-step visualisation.
