import random, math
from itertools import combinations

N = 8
State = tuple[int, ...]          # state[c] = row of the queen in column c

def conflicts(s: State) -> int:
    """f = number of attacking pairs (0 = solution). Smaller is better."""
    return sum(1 for a, b in combinations(range(N), 2)
               if s[a] == s[b] or abs(s[a] - s[b]) == b - a)

def neighbours(s: State) -> set[State]:
    """Move one queen to another row inside its own column: 8*7 = 56 children."""
    return {s[:c] + (r,) + s[c+1:] for c in range(N) for r in range(N) if r != s[c]}

def hill_climbing(start: State, f=conflicts, max_steps=500):
    current, parent = start, None
    for _ in range(max_steps):
        yield current
        if f(current) == 0:
            return
        children = neighbours(current)
        if not children:                       # branch 1: dead end
            return
        allowed = children - {parent}
        if not allowed:                        # branch 2: only the parent is left
            parent, current = current, parent
        else:                                  # branch 3: best child except parent
            parent, current = current, min(allowed, key=f)

def tabu_search(start: State, f=conflicts, tabu_len=10, long_time=100):
    current = opt = start
    tabu: list[State] = []
    unchanged = 0
    while f(opt) != 0 and unchanged < long_time:
        yield current
        children = neighbours(current)
        allowed = children - set(tabu) or children     # all tabu -> fall back to all
        current = min(allowed, key=f)
        tabu = (tabu + [current])[-tabu_len:]          # keep the last few current nodes
        if f(current) < f(opt):
            opt, unchanged = current, 0
        else:
            unchanged += 1
    yield opt

def simulated_annealing(start: State, f=conflicts, schedule=((1.0, 1000), (0.5, 1000), (0.2, 1000))):
    current = start
    for T, L in schedule:                              # (T_k, L_k) pairs
        for _ in range(L):
            yield current
            if f(current) == 0:
                return
            new = random.choice(tuple(neighbours(current)))
            delta = f(new) - f(current)
            if delta <= 0 or math.exp(-delta / T) > random.random():
                current = new
    yield current
