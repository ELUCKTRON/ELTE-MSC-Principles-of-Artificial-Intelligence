# 06 - Two-Player Games: Minimax and Alpha-Beta

> Summary of exercise sheet 06 of Principles of Artificial Intelligence. Not official material.

## The task
Write the computer player for Gomoku ("k in a row"), played here on a 3x3 board with 3 in a row needed - i.e. tic-tac-toe. The human plays X (value 1), the AI plays O (value 2) and is the **maximising** player. The sheet asks for:
1. full-depth **minimax**, returning a value and the sequence of boards that realises it;
2. the same search with **alpha-beta pruning**.

The board is a NumPy array (0 empty, 1 X, 2 O). Helpers are given: `winner()` returns 1, 2, 0 (draw) or `None` (game still running), `next_boards(player)` lists all boards after one move, and `3 - player` switches players.

## Minimax
> **Definition.** In a two-player, zero-sum game with perfect information, the minimax value of a position is the outcome reached when both sides play optimally: MAX picks the child with the largest value, MIN the child with the smallest.

Mutual recursion:
- `value(board, player)`: call `maximize` if it is O's turn, else `minimize`.
- **Terminal test first:** if `winner()` is not `None`, return a score - positive if O won, negative if X won, 0 for a draw - and an empty continuation.
- `maximize`: for each child board, get `value(child, other player)`; keep the child with the largest value and return `(value, [child] + its continuation)`.
- `minimize`: the same with the smallest value.

The AI then plays the first board of the returned list.

> **Tip.** Scoring wins as $+(\text{empty squares} + 1)$ instead of a flat $+1$ makes the AI prefer faster wins and slower losses.

> **Pitfall.** Forgetting the draw case (full board, no winner) leaves `next_boards` empty and the max over nothing crashes or returns `None`.

## Alpha-beta pruning
Same result as minimax, but branches that cannot change the decision are skipped.

> **Definition.** $\alpha$ = best value MAX can already guarantee on the current path; $\beta$ = best value MIN can already guarantee. Start with $\alpha = -\infty$, $\beta = +\infty$.

- In `maximize`: after each child, update $\alpha = \max(\alpha, v)$; if $\alpha \ge \beta$, stop looping (MIN above would never allow this branch).
- In `minimize`: update $\beta = \min(\beta, v)$; if $\alpha \ge \beta$, stop.
- Pass the current $\alpha, \beta$ down to every recursive call.

> **Rule.** Alpha-beta never changes the root value. With good move ordering it searches about $O(b^{d/2})$ nodes instead of $O(b^d)$, so the same time budget reaches roughly twice the depth.

## Worked example
MAX to move, two options A and B; MIN then picks a leaf.
- A leads to leaves 3 and 5: MIN takes 3, so after A, $\alpha = 3$.
- B's first leaf is 2: MIN can force at most 2 there, so $\beta = 2 \le \alpha = 3$. B's remaining leaves are pruned without being looked at.
- Root value 3, move A - exactly what plain minimax gives.

## Why full depth works here
Tic-tac-toe has at most $9! \approx 3.6 \times 10^5$ move sequences, so exact minimax is feasible; alpha-beta cuts the work a lot. On a real Gomoku board (15x15, 5 in a row) the tree is far too large, and one would limit the depth and score non-terminal boards with a heuristic evaluation (e.g. counting open lines).

## Methods
- Mutually recursive `maximize` / `minimize` with a terminal test via `winner()`.
- Returning `(value, path)` tuples so the chosen move is the first board of the path.
- Alpha-beta bounds passed down the recursion, cut-off when $\alpha \ge \beta$.
- Player switching with `3 - player`; successor boards via board copies.
