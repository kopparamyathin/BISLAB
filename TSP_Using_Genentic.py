import random


def calculate_total_distance(route, cities, distance_matrix):
  """Calculates total round-trip distance for a given route."""
  total_dist = 0
  num_cities = len(route)
  for i in range(num_cities):
    from_city = cities.index(route[i])
    to_city = cities.index(route[(i + 1) % num_cities])
    total_dist += distance_matrix[from_city][to_city]
  return total_dist


def tournament_selection(population, cities, distance_matrix, k=3):
  """Selects the best route from k randomly chosen candidates."""
  candidates = random.sample(population, min(k, len(population)))
  return min(
      candidates,
      key=lambda r: calculate_total_distance(r, cities, distance_matrix),
  )


def order_crossover(parent1, parent2):
  """Performs Order Crossover (OX1) to produce a valid child route."""
  size = len(parent1)
  start, end = sorted(random.sample(range(size), 2))
  child = [None] * size
  child[start : end + 1] = parent1[start : end + 1]

  p2_filtered = [city for city in parent2 if city not in child]
  idx = 0
  for i in range(size):
    if child[i] is None:
      child[i] = p2_filtered[idx]
      idx += 1
  return child


def swap_mutation(route):
  """Swaps two randomly chosen cities in the route."""
  mutated = list(route)
  i, j = random.sample(range(len(mutated)), 2)
  mutated[i], mutated[j] = mutated[j], mutated[i]
  return mutated


# --- User Inputs ---
cities_input = input("Enter Cities List (space-separated, e.g., A B C D E): ")
cities = cities_input.split()
num_cities = len(cities)

print("Enter the Distance Matrix row by row:")
distance_matrix = []
for i in range(num_cities):
  row = list(map(int, input(f"Distances from {cities[i]}: ").split()))
  distance_matrix.append(row)

population_size = int(input("Enter Population Size: "))
generations = int(input("Enter Generations: "))
crossover_rate = float(input("Enter Crossover Rate (e.g., 0.8): "))
mutation_rate = float(input("Enter Mutation Rate (e.g., 0.2): "))

# --- Initialize Population (Matching Pseudocode) ---
random.seed(42)
population = []
for _ in range(population_size):
  random_route = list(cities)
  random.shuffle(random_route)
  population.append(random_route)

best_route = None
best_distance = float("inf")

print("\nOutput")

# --- Main Genetic Algorithm Loop ---
for generation in range(1, generations + 1):
  for route in population:
    current_distance = calculate_total_distance(route, cities, distance_matrix)
    if current_distance < best_distance:
      best_distance = current_distance
      best_route = list(route)

  # Print progress for first 2 generations and final generation (matching notes)
  if generation in (1, 2, generations):
    print(f"Generation : {generation}   Best Route : {best_route}")
    print(f"Distance : {best_distance}")
    if generation == 2 and generations > 3:
      print(".\n.\n.")

  new_population = []
  while len(new_population) < population_size:
    parent1 = tournament_selection(population, cities, distance_matrix)
    parent2 = tournament_selection(population, cities, distance_matrix)

    if random.random() < crossover_rate:
      child = order_crossover(parent1, parent2)
    else:
      child = list(parent1)

    if random.random() < mutation_rate:
      child = swap_mutation(child)

    new_population.append(child)

  population = new_population

# --- Final Result (Matching Handwritten Notes) ---
round_trip_str = " -> ".join(best_route + [best_route[0]])
print("\nFinal Result")
print(f"Best Route   {round_trip_str}")
print(f"Shortest Distance   {best_distance}")
