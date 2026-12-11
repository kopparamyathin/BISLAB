import copy
import random


class Gene:

  def __init__(self, genes):
    self.genes = genes  # List mapping each task to a server index (0 to num_servers - 1)
    self.fitness = 0.0


def calculate_exec_time(genes, task_times, num_servers):
  """Calculates total execution time (makespan) across all servers."""
  server_loads = [0.0] * num_servers
  for task_idx, server_idx in enumerate(genes):
    server_loads[server_idx] += task_times[task_idx]
  return max(server_loads)


def fitness(gene, task_times, num_servers):
  """Returns inverse of execution time as fitness."""
  time = calculate_exec_time(gene.genes, task_times, num_servers)
  return 1.0 / time if time > 0 else 0.0


def random_genes(population_size, total_tasks, num_servers):
  """Creates an initial population of random task-to-server assignments."""
  population = []
  for _ in range(population_size):
    assignment = [random.randint(0, num_servers - 1) for _ in range(total_tasks)]
    population.append(Gene(assignment))
  return population


def select_best(population):
  """Selects top half of the population as parents."""
  sorted_pop = sorted(population, key=lambda x: x.fitness, reverse=True)
  return sorted_pop[: max(2, len(population) // 2)]


def crossover(parents, population_size):
  """Generates offspring via single-point crossover."""
  offspring = []
  while len(offspring) < population_size:
    p1, p2 = random.sample(parents, 2)
    point = random.randint(1, len(p1.genes) - 1)
    child_genes = p1.genes[:point] + p2.genes[point:]
    offspring.append(child_genes)
  return offspring


def mutate(offspring, mutation_rate, num_servers):
  """Randomly reassigns tasks to different servers based on mutation rate."""
  for child in offspring:
    for i in range(len(child)):
      if random.random() < mutation_rate:
        child[i] = random.randint(0, num_servers - 1)
  return offspring


def express_genes(offspring):
  """Converts raw gene sequences into expressed Gene objects."""
  return [Gene(seq) for seq in offspring]


# --- User Inputs ---
num_servers = int(input("Enter Cloud Servers: "))
total_tasks = int(input("Enter Total tasks: "))
population_size = int(input("Enter Population Size: "))
generations = int(input("Enter No of Generation: "))
mutation_rate = 0.1

# Generate execution time for each task (e.g., ~1.5s average per task)
random.seed(42)
task_times = [round(random.uniform(1.0, 2.0), 1) for _ in range(total_tasks)]

# --- Main Gene Expression Algorithm (Matching Pseudocode) ---
population = random_genes(population_size, total_tasks, num_servers)

for gene in population:
  gene.fitness = fitness(gene, task_times, num_servers)

best = copy.deepcopy(max(population, key=lambda x: x.fitness))

for i in range(generations):
  parents = select_best(population)
  offspring = crossover(parents, population_size)
  offspring = mutate(offspring, mutation_rate, num_servers)
  new_population = express_genes(offspring)

  for gene in new_population:
    gene.fitness = fitness(gene, task_times, num_servers)

  population = new_population
  curr = max(population, key=lambda x: x.fitness)

  if curr.fitness > best.fitness:
    best = copy.deepcopy(curr)

# --- Calculate Output Summary ---
min_exec_time = round(1.0 / best.fitness, 1)
server_task_counts = [best.genes.count(s) for s in range(num_servers)]

# --- Output Matching Handwritten Notes ---
print("\nOutput:")
print(f"Cloud Servers : {num_servers}")
print(f"Total tasks : {total_tasks}")
print(f"Population Size : {population_size}")
print(f"No of Generation : {generations}")
print("Best Resource Allocation:")
for idx, count in enumerate(server_task_counts, start=1):
  print(f"Server {idx} : {count} Tasks")
print(f"Minimum Execution Time : {min_exec_time} seconds")
print("Resource Allocation completed successfully.")
