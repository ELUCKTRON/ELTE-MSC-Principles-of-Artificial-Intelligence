# 04 - Backtracking: the N-Queens Puzzle

> Summary of exercise sheet 04 of Principles of Artificial Intelligence. Not official material.

## The task
Place $n$ queens on an $n \times n$ board so that no two attack each other. The sheet asks for:
1. the basic recursive backtracking algorithm **BT1**, able to return either only the solution path or every state it visited;
2. two better state spaces (`next_states` methods) for the same problem, to compare how much search each one needs.

The state is the whole board (with queen and "under attack" marks per square); the row-by-row variant adds the index of the next row.

## Backtracking (BT1)
> **Definition.** Backtracking is depth-first search that keeps only the current path. It extends the path with the first untried successor and, when a branch fails, returns to the previous state and tries the next one.

Recursive scheme:
1. Record the current state in the list of visited states (for step-by-step display).
2. If it is a goal state, return a path containing just this state.
3. For each successor: call BT1 on it; if the call returns a path, prepend the current state and return it.
4. If no successor led to a solution, return `None` (failure) - this is the "backtrack".

> **Rule.** BT1 has no cycle check and no depth limit, so it is only safe on finite, acyclic state spaces. N-queens qualifies: each step adds a queen and never removes one.

> **Pitfall.** Use `None` for failure and a list for success. An empty list is also falsy, so a test like `if result:` must not confuse "solved with an empty path" with failure - here the goal path always has at least one state.

## Three state spaces, same problem
| State space | Successors of a board | Effect |
|---|---|---|
| No attack check (given) | put a queen on any empty square, while fewer than $n$ queens | huge tree, many dead branches, repeated boards |
| Check attacks | put a queen on an empty square that is **not under attack** | prunes conflicts early |
| Row by row | state = (board, row); put a queen only in row `row`, on a non-attacked square; next row = `row + 1` | each queen has its own row, the tree has depth $n$ and few branches |

- In the attack-checking spaces each successor is a deep copy of the board with the new queen and recomputed attack marks.
- Row-by-row goal test: the row index has reached $n$ (all rows filled, all placements were safe).

> **Rule (attack).** Squares $(r_1,c_1)$ and $(r_2,c_2)$ attack each other if $r_1=r_2$, $c_1=c_2$ or $|r_1-r_2|=|c_1-c_2|$.

The key lesson: the **model** of the problem matters more than the algorithm. The same BT1 is hopeless on the first space for $n=8$ and instant on the row-by-row one.

## Worked example: 4 queens, row by row
Columns are numbered 0-3; the list shows the queen column per filled row.
1. `[0]` then `[0, 2]`: row 2 has no safe square, backtrack.
2. `[0, 3]` then `[0, 3, 1]`: row 3 has no safe square and rows 2 and 1 have nothing left to try, so backtrack to row 0.
3. `[1]`, `[1, 3]`, `[1, 3, 0]`, `[1, 3, 0, 2]`: row index 4 = $n$, goal.

> **Example.** Returning the visited list instead of the result path shows all the dead ends above - the step-by-step mode of the GUI.

## Methods
- Recursive backtracking with an inner function that appends to an outer `path` list.
- Failure signalled with `None`, success with the path built while returning.
- Successor generators (`yield`) over squares, filtered by "empty" and "not under attack".
- Extending the state with a row counter to shrink the branching factor.
- `copy.deepcopy` so successors do not share the parent's board.
