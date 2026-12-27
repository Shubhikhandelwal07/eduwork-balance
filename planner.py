"""A plan is a tuple of whole weekly hours, one per gig type."""

from random import Random


def earnings(plan, rates):
    return sum(h * r for h, r in zip(plan, rates)) * 4


def solve(rates, caps, budget, target, seed=42):
    if not (
        1 <= len(rates) == len(caps) <= 20
        and 0 <= budget <= 25
        and min(caps) >= 0
        and max(caps) <= 25
        and min(rates) > 0
        and target >= 0
    ):
        raise ValueError("Check rates, limits and target.")
    rng = Random(seed)
    indices = range(len(rates))

    def score(plan):
        value = earnings(plan, rates)
        # First close the gap. Once the goal is reached, protect study time.
        return min(value, target), -sum(plan), value

    def neighbours(plan):
        for i in indices:
            for delta in (-1, 1):
                altered = list(plan)
                altered[i] += delta
                if 0 <= altered[i] <= caps[i] and sum(altered) <= budget:
                    yield tuple(altered)

    hill = (0,) * len(rates)
    while True:
        candidate = max(neighbours(hill), key=score, default=hill)
        if score(candidate) <= score(hill):
            break
        hill = candidate

    def repair(plan):
        while sum(plan) > budget:
            plan[rng.choice([i for i in indices if plan[i]])] -= 1
        return tuple(plan)

    population = [repair([rng.randint(0, c) for c in caps]) for _ in range(32)]
    for _ in range(25):
        parents = sorted(population, key=score, reverse=True)[:8]
        population = parents[:2]
        while len(population) < 32:
            a, b = rng.sample(parents, 2)
            child = [rng.choice((a[i], b[i])) for i in indices]
            if rng.random() < 0.45:
                i = rng.choice(indices)
                child[i] = rng.randint(0, caps[i])
            population.append(repair(child))
    genetic = max(population, key=score)

    # Each additional hour has constant value. The k highest paying
    # feasible hours maximise income for every k, including the minimum
    # number needed to reach the target.
    allocation = [0] * len(rates)
    for i in sorted(indices, key=lambda i: -rates[i]):
        while (
            allocation[i] < caps[i]
            and sum(allocation) < budget
            and earnings(allocation, rates) < target
        ):
            allocation[i] += 1
    exact = tuple(allocation)
    return {"Hill climbing": hill, "Genetic algorithm": genetic, "Exact check": exact}
