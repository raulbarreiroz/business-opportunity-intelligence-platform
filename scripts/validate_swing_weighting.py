"""Exact synthetic verification for the approved experimental founder profile."""
from fractions import Fraction as F
from itertools import product

RAW = (80, 80, 80, 100, 90, 80, 80, 80, 80)
A = (4, 3, 4, 3, 4, 5, 3, 4, 4)
B = (5, None, None, 3, 4, 5, 4, 3, 3)
FACTORS = (F(4, 5), F(6, 5))

def evaluate(raw, ratings):
    weights = [F(x) * 100 / sum(raw) for x in raw]
    lower = sum(w * F(r, 5) for w, r in zip(weights, ratings) if r is not None)
    coverage = sum(w for w, r in zip(weights, ratings) if r is not None)
    return lower, lower + 100 - coverage, coverage

def scenarios():
    individual = [tuple(x * (factor if i == j else 1) for i, x in enumerate(RAW))
                  for j in range(9) for factor in FACTORS]
    joint = [tuple(x * factor for x, factor in zip(RAW, factors))
             for factors in product(FACTORS, repeat=9)]
    return individual, joint

def verify():
    individual, joint = scenarios()
    assert sum(RAW) == 750 and len(individual) == 18 and len(joint) == 512
    assert evaluate(RAW, A) == (F(376, 5), F(376, 5), 100)
    assert evaluate(RAW, B) == (F(904, 15), F(408, 5), F(236, 3))
    assert sum(evaluate(w, A)[0] >= 75 for w in individual) == 14
    assert sum(evaluate(w, A)[0] >= 75 for w in joint) == 307
    for label, ratings in (("A", A), ("B", B)):
        print(label, "base", evaluate(RAW, ratings), "equal", evaluate((1,) * 9, ratings))
        for name, group in (("individual", individual), ("joint", joint)):
            rows = [evaluate(w, ratings) for w in group]
            print(name, [(round(float(min(col)), 2), round(float(max(col)), 2))
                         for col in zip(*rows)])
    assert evaluate(RAW, (None,) * 9) == (0, 100, 0)
    assert evaluate(RAW, (0,) * 9) == (0, 0, 100)
    assert evaluate(RAW, (5,) * 9) == (100, 100, 100)

if __name__ == "__main__":
    verify()
