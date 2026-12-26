"""Worked example for Lecture 7: a genetic algorithm for SAT.
Individual = bit string (truth assignment). Fitness = number of satisfied clauses."""
import random

def make_instance(n=30, m=120, seed=0):
    rnd = random.Random(seed)
    hidden = [rnd.random() < 0.5 for _ in range(n)]          # plant a solution -> satisfiable
    clauses = []
    while len(clauses) < m:
        vars_ = rnd.sample(range(n), 3)
        lits = [(v, rnd.random() < 0.5) for v in vars_]       # (variable, is_positive)
        if any(hidden[v] == pos for v, pos in lits):
            clauses.append(lits)
    return n, clauses

def fitness(x, clauses):
    return sum(any(x[v] == pos for v, pos in c) for c in clauses)

def roulette(pop, fits, k):                                    # selection ∝ fitness
    return random.choices(pop, weights=fits, k=k)

def one_point(a, b):                                           # crossover for bit strings
    i = random.randrange(1, len(a))
    return a[:i] + b[i:], b[:i] + a[i:]

def bit_flip(x, p):                                            # mutation: each bit flips w.p. p
    return [(not bit) if random.random() < p else bit for bit in x]

def ga(n, clauses, size=40, gens=500, p_mut=None, seed=1):
    random.seed(seed)
    p_mut = p_mut or 2 / n
    f = lambda x: fitness(x, clauses)
    pop = [[random.random() < 0.5 for _ in range(n)] for _ in range(size)]
    history = []
    for gen in range(gens):
        fits = [f(x) for x in pop]
        history.append((max(fits), sum(fits) / size))
        if max(fits) == len(clauses):
            break                                              # goal individual appeared
        parents = roulette(pop, fits, size)
        offspring = []
        for a, b in zip(parents[::2], parents[1::2]):
            offspring += one_point(a, b)
        offspring = [bit_flip(x, p_mut) for x in offspring]
        # replacement: keep the better half of the old population + the best offspring
        pop = sorted(pop, key=f)[size // 2:] + sorted(offspring, key=f)[-(size - size // 2):]
    best = max(pop, key=f)
    return best, history

if __name__ == "__main__":
    n, clauses = make_instance()
    best, hist = ga(n, clauses)
    print(f"generations: {len(hist)}, best fitness {fitness(best, clauses)}/{len(clauses)}")
