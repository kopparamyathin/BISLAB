import copy
import math
import random


def levy_flight(beta=1.5):
  """Generates a step size using Mantegna's algorithm for Lévy flight."""
  sigma_u = (
      math.gamma(1 + beta)
      * math.sin(math.pi * beta / 2)
      / (math.gamma((1 + beta) / 2) * beta * (2 ** ((beta - 1) / 2)))
  ) ** (1 / beta)
  u = random.gauss(0, sigma_u)
  v = random.gauss(0, 1)
  return u / (abs(v) ** (1 / beta))


def fitness(solution):
  """Calculates total energy consumption + comfort penalty for [ac_temp, light_intensity, fan_speed]."""
  ac_temp, light_intensity, fan_speed = solution

  # Energy consumption model (lower AC temp = more cooling power; higher light/fan = more power)
  ac_energy = (30.0 - ac_temp) * 2.5
  light_energy = (light_intensity / 100.0) * 10.0
  fan_energy = fan_speed * 2.0
  total_energy = ac_energy + light_energy + fan_energy

  # Classroom comfort targets (e.g., ideal temp ~24.5°C, ideal brightness ~70%, ideal fan ~1.5)
  classroom_temp = ac_temp - (fan_speed * 0.5)
  classroom_brightness = light_intensity

  comfort_penalty = 0.0
  if classroom_temp < 23.0 or classroom_temp > 25.5:
    comfort_penalty += abs(classroom_temp - 24.5) * 4.0
  if classroom_brightness < 65.0 or classroom_brightness > 85.0:
    comfort_penalty += abs(classroom_brightness - 70.0) * 0.3

  return total_energy + comfort_penalty


def check_boundaries(solution):
  """Clamps [ac_temp, light_intensity, fan_speed] within valid operating ranges."""
  bounds = [
      (18.0, 28.0),  # AC temperature (°C)
      (30.0, 100.0),  # Light intensity (%)
      (1.0, 5.0),  # Fan speed level
  ]
  return [
      max(low, min(high, val)) for val, (low, high) in zip(solution, bounds)
  ]


def random_nest():
  """Generates a random valid nest [ac_temp, light_intensity, fan_speed]."""
  return [
      random.uniform(18.0, 28.0),
      random.uniform(30.0, 100.0),
      random.uniform(1.0, 5.0),
  ]


# --- User Inputs ---
N = int(input("Enter number of nests (N): "))
pa = float(input("Enter discovery probability (Pa, e.g., 0.25): "))
max_iterations = int(input("Enter max iterations: "))

# --- Initialize Nests ---
random.seed(42)
nests = [random_nest() for _ in range(N)]
fitness_vals = [fitness(nest) for nest in nests]

best_idx = fitness_vals.index(min(fitness_vals))
best_nest = copy.deepcopy(nests[best_idx])
best_fitness = fitness_vals[best_idx]

print("\nOutput")

# --- Main Cuckoo Search Loop (Matching Pseudocode) ---
for iteration in range(1, max_iterations + 1):
  # Generate new solutions via Lévy flights
  for i in range(N):
    step = levy_flight()
    new_sol = [
        nests[i][d] + 0.1 * step * (nests[i][d] - best_nest[d])
        for d in range(3)
    ]
    new_sol = check_boundaries(new_sol)
    new_fit = fitness(new_sol)

    # Randomly select a host nest
    j = random.randint(0, N - 1)
    if new_fit < fitness_vals[j]:
      nests[j] = new_sol
      fitness_vals[j] = new_fit

  # Sort nests based on fitness (ascending, since lower energy + penalty is better)
  paired = sorted(zip(fitness_vals, nests), key=lambda x: x[0])
  fitness_vals = [p[0] for p in paired]
  nests = [p[1] for p in paired]

  # Abandon Pa fraction of worst nests and replace with new random solutions
  num_abandon = int(pa * N)
  for k in range(N - num_abandon, N):
    nests[k] = random_nest()
    fitness_vals[k] = fitness(nests[k])

  # Find current best solution
  curr_idx = fitness_vals.index(min(fitness_vals))
  if fitness_vals[curr_idx] < best_fitness:
    best_fitness = fitness_vals[curr_idx]
    best_nest = copy.deepcopy(nests[curr_idx])

  print(f"Iteration {iteration:<2} : {best_fitness:.2f}")

# --- Display Optimal Results (Matching Handwritten Notes) ---
print(f"\nOptimal AC Temperature : {best_nest[0]:.2f}°C")
print(f"Optimal Light intensity : {best_nest[1]:.0f}%")
print(f"Optimal fan speed : {best_nest[2]:.2f}")
print(f"Minimum Energy Consumption : {best_fitness:.2f}")
