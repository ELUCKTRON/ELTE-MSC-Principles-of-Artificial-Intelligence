"""Worked example for Lecture 4: map colouring as backtracking.
State = dict region -> colour for the regions coloured so far (a partial assignment).
Children = colour the next uncoloured region with a colour no coloured neighbour uses."""
from typing import Optional

NEIGHBOURS = {                       # a small map (Australia's states)
    "WA": ["NT", "SA"], "NT": ["WA", "SA", "Q"], "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"], "NSW": ["Q", "SA", "V"], "V": ["SA", "NSW"], "T": [],
}
ORDER = ["WA", "NSW", "NT", "Q", "V", "SA", "T"]   # a deliberately bad order -> backtracking happens
COLOURS = ["red", "green", "blue"]
State = dict[str, str]

def is_goal(s: State) -> bool:
    return len(s) == len(ORDER)

def next_states(s: State):
    region = ORDER[len(s)]                              # fill regions in a fixed order
    for c in COLOURS:                                   # ordinal strategy: colour order
        if all(s.get(nb) != c for nb in NEIGHBOURS[region]):
            yield {**s, region: c}

def bt1(start: State, step_by_step=False):
    visited: list[State] = []
    def rec(current: State) -> Optional[list[State]]:
        visited.append(current)
        if is_goal(current):
            return []                                   # nil: empty path
        for new in next_states(current):
            sol = rec(new)
            if sol is not None:                         # not fail
                return [new] + sol
        return None                                     # fail
    sol = rec(start)
    if sol is None:
        return None
    return iter(visited) if step_by_step else iter([start] + sol)

def forward_check(s: State) -> bool:
    """FC cutting rule: every uncoloured region must still have at least one allowed colour."""
    for r in ORDER[len(s):]:
        if not any(all(s.get(nb) != c for nb in NEIGHBOURS[r]) for c in COLOURS):
            return False
    return True

def bt1_fc(start: State):
    visited: list[State] = []
    def rec(current):
        visited.append(current)
        if is_goal(current):
            return []
        for new in next_states(current):
            if not forward_check(new):                  # cut this arc
                continue
            sol = rec(new)
            if sol is not None:
                return [new] + sol
        return None
    return rec(start), visited

if __name__ == "__main__":
    path = list(bt1({}))
    print("solution:", path[-1])
    print("BT1 visited", len(list(bt1({}, step_by_step=True))), "states")
    sol, vis = bt1_fc({})
    print("BT1+FC visited", len(vis), "states")
