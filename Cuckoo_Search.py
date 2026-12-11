import numpy as np
import matplotlib.pyplot as plt
import math

N = 25
Pa = 0.25
max_iter = 100
dimensions = 3

lb = np.array([18, 0, 0])
ub = np.array([30, 100, 100])

def fitness(x):
    ac, light, fan = x
    energy = (30 - ac) * 10 + light * 0.3 + fan * 0.2
    comfort = (ac - 24)**2 * 5
    comfort += (light - 70)**2 * 0.05
    comfort += (fan - 40)**2 * 0.05
    return energy + comfort

def levy_flight():
    beta = 1.5
    sigma = (
        math.gamma(1 + beta) *
        np.sin(np.pi * beta / 2) /
        (math.gamma((1 + beta) / 2) *
         beta * 2**((beta - 1) / 2))
    ) ** (1 / beta)

    u = np.random.normal(0, sigma, dimensions)
    v = np.random.normal(0, 1, dimensions)
    return u / (np.abs(v)**(1 / beta) + 1e-10)

nests = np.random.uniform(lb, ub, (N, dimensions))
scores = np.array([fitness(x) for x in nests])

best_index = np.argmin(scores)
best_nest = nests[best_index].copy()
best_score = scores[best_index]

for iteration in range(max_iter):

    for i in range(N):
        new_nest = nests[i] + 0.01 * levy_flight() * (
            nests[i] - best_nest
        )

        new_nest = np.clip(new_nest, lb, ub)
        new_score = fitness(new_nest)

        j = np.random.randint(N)

        if new_score < scores[j]:
            nests[j] = new_nest
            scores[j] = new_score

    abandon_count = int(Pa * N)
    worst_indices = np.argsort(scores)[-abandon_count:]

    for j in worst_indices:
        nests[j] = np.random.uniform(lb, ub, dimensions)
        scores[j] = fitness(nests[j])

    best_index = np.argmin(scores)

    if scores[best_index] < best_score:
        best_score = scores[best_index]
        best_nest = nests[best_index].copy()

print("Optimal AC Temperature:", round(best_nest[0], 2))
print("Optimal Light Intensity:", round(best_nest[1], 2))
print("Optimal Fan Speed:", round(best_nest[2], 2))
print("Minimum Energy Consumption:", round(best_score, 2))
