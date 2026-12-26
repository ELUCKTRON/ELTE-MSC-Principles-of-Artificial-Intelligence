# 06 - Two-Player Games

> Summary of lecture 06 of Principles of Artificial Intelligence. Not official material.

## Which games
The lecture covers games that are:

- **two-player and turn-based** - players alternate moves by fixed rules;
- **perfect information** - both see the full state and all past and possible moves;
- **finite** - finitely many moves per state, or plays of bounded length;
- **deterministic** - no dice, every move has a predictable effect;
- **zero-sum** - the two payoffs at the end always add up to 0 (win/lose, sometimes draw).

> **Definition (game as a state-space model).** State = board configuration + whose turn it is. Operator = a legal move. Initial state = start position + first player. Final states = terminal positions. Payoff functions $p_A, p_B$ on final states with $p_A(t)+p_B(t)=0$; often values $+1$ (win), $-1$ (loss), $0$ (draw). A *play* is one move sequence from the initial to a terminal state.

> **Example (Grundy's game).** A pile of tokens; a move splits one pile into two piles of *different* sizes; the player who cannot move loses. From a pile of 7, the states are partitions like (6,1), (5,2), (4,3), (5,1,1), ... until only piles of size 1 and 2 remain. With 7 tokens the second player can always win.

## Game tree and strategies
> **Definition (game tree).** Nodes are positions (the same position may appear in many nodes), levels alternate between the players, arcs are moves, the root is the start, leaves are terminal positions, and each root-to-leaf branch is one play.

Finding one winning play for B is useless: A chooses its own replies. B needs an answer to *every* move of A.

> **Definition (winning strategy).** A plan that tells a player how to move so that they win whatever the opponent does. It is a bundle of plays, not a single one. If draws exist, a *non-losing strategy* guarantees at least a draw.

Each player can view the tree as an *AND/OR tree*: at their own nodes they need only *one* good move (OR), at the opponent's nodes *all* moves must be handled (AND). A winning strategy is a hyperpath from the root to winning leaves in that player's AND/OR tree, so finding one is a hyperpath search.

> **Theorem.** In a two-player, perfect-information, finite, deterministic game with only win/lose outcomes, exactly one of the players has a winning strategy. If draws are possible, one of them has a non-losing strategy.

## Partial search with an evaluation function
For real games the full tree is far too big. Instead, build a few levels from the *current* position, score the leaves with a heuristic, and use the scores to choose the next move.

> **Definition (evaluation function).** $f:\text{States}\to[-1000,1000]$ measures how good a position is for us against the opponent.

> **Example.** Chess (for white): number of white queens minus number of black queens (a crude version of material count). Tic-tac-toe: $f(s)=M(s)-O(s)$, where $M$ and $O$ count the lines still open for me and for the opponent.

## Minimax
> **Method (minimax).** (1) Expand the tree from the current state to a depth allowed by time/memory. (2) Score the leaves with $f$. (3) Going up: on our (MAX) levels take the *maximum* of the children, on the opponent's (MIN) levels the *minimum*. (4) Move to the child of the root with the largest value.

> **Example.** MAX root with two MIN children. Left MIN child has leaves 3 and 5, so its value is 3; right MIN child has leaves 2 and 9, so its value is 2. Root value $\max(3,2)=3$: move left.

> **Mistake.** Planning several of our moves ahead from one minimax run. The opponent may use another depth, another evaluation function, another algorithm, or simply err, so minimax must be rerun at every turn.

## Refinements
- **Selective evaluation:** expand only the moves judged essential (needs a heuristic); saves memory.
- **(m,n)-average:** on MAX levels take the average of the $m$ largest child values, on MIN levels the average of the $n$ smallest. This dampens errors of the evaluation function.
- **Variable depth:** expand everything to `min_depth`; between `min_depth` and `max_depth` keep expanding only nodes whose value jumps a lot compared with their parent ($|f(\text{parent})-f(\text{node})|>K$, the *stationarity test*), because such values are unreliable.
- **Negamax:** an easier-to-code form. Negate the leaf values on MIN levels, then every inner node takes $`\max(-\text{child}_1,\dots,-\text{child}_n)`$, so one rule replaces max and min.

## Alpha-beta pruning
Alpha-beta gives the *same* result as minimax while evaluating fewer leaves. It walks the tree depth-first (like backtracking) and stores temporary bounds on the current path.

> **Rule (alpha-beta).** MAX nodes keep $\alpha$, a lower bound (start $-\infty$); MIN nodes keep $\beta$, an upper bound (start $+\infty$). When a child returns: $\alpha:=\max(\alpha,\text{child})$ or $\beta:=\min(\beta,\text{child})$. *Cut:* stop exploring a node as soon as some $\alpha$ on the path is $\ge$ some $\beta$ on the path.

> **Example (same tree).** After the left subtree the root has $\alpha=3$. In the right MIN node the first leaf gives $\beta=2\le 3$: MAX will never choose this branch, so leaf 9 is skipped.

> **Property.** Memory: one path. Cuts happen on average after examining about 2 branches. With the best move ordering only about $\sqrt{b^d}=b^{d/2}$ leaves are evaluated instead of $b^d$ (branching factor $b$, depth $d$), so the same effort searches roughly twice as deep. On ties take the leftmost move to match minimax.

## In one minute
- Games here: two players, turns, full information, finite, deterministic, zero-sum.
- A winning strategy answers every opponent move; it is a hyperpath in an AND/OR tree.
- In finite win/lose games exactly one player has a winning strategy.
- Real play: search a few levels, score leaves with a heuristic, back values up with minimax.
- Rerun the search each turn; refinements: selective, (m,n)-average, variable depth, negamax.
- Alpha-beta = minimax with cuts when $\alpha\ge\beta$; same answer, far fewer leaves.
