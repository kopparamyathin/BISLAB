import numpy as np
import matplotlib.pyplot as plt

income = 100000
LB = np.array([35000, 5000, 15000, 5000])
UB = np.array([55000, 35000, 45000, 25000])

N = 30
iterations = 150
D = 4

def fitness(x):
    needs, wants, invest, savings = x

    utility = (needs + 0.8*20000*np.log(1+wants/10000)
               + 1.5*invest + 2*savings)

    penalty = 50 * abs(income - sum(x))
    return utility - penalty

# Initialize wolves
wolves = np.random.uniform(LB, UB, (N, D))
wolves = wolves / wolves.sum(axis=1)[:, None] * income

alpha = beta = delta = None
scores = [-np.inf, -np.inf, -np.inf]
history = []

# Main GWO loop
for t in range(iterations):

    for w in wolves:
        w = np.clip(w, LB, UB)
        f = fitness(w)

        if f > scores[0]:
            delta, beta = beta, alpha
            alpha, scores[0] = w.copy(), f
        elif f > scores[1]:
            delta = beta
            beta, scores[1] = w.copy(), f
        elif f > scores[2]:
            delta, scores[2] = w.copy(), f

    a = 2 - 2*t/iterations

    for i in range(N):
        for j, leader in enumerate([alpha, beta, delta]):
            A = 2*a*np.random.rand(D)-a
            C = 2*np.random.rand(D)
            X = leader - A*abs(C*leader-wolves[i])

            if j == 0:
                x1 = X
            elif j == 1:
                x2 = X
            else:
                x3 = X

        wolves[i] = np.clip((x1+x2+x3)/3, LB, UB)

    history.append(scores[0])

# Display output
print("Optimal Budget Allocation")
categories = ["Needs", "Wants", "Investment", "Savings"]

for i in range(D):
    print(categories[i], ":", round(alpha[i], 2))

print("Total:", round(sum(alpha), 2))
print("Fitness Score:", round(scores[0], 2))

# Graph 1: Convergence Graph
plt.plot(history)
plt.xlabel("Iterations")
plt.ylabel("Fitness Score")
plt.title("GWO Convergence Graph")
plt.grid()
plt.show()

# Graph 2: Budget Allocation
plt.bar(categories, alpha)
plt.xlabel("Categories")
plt.ylabel("Amount")
plt.title("Optimized Monthly Budget")
plt.show()
