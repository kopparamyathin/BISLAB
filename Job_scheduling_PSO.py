import copy
import random


class Particle:

  def __init__(self, num_jobs, num_machines):
    self.position = [
        random.uniform(0, num_machines - 1) for _ in range(num_jobs)
    ]
    self.velocity = [random.uniform(-1, 1) for _ in range(num_jobs)]
    self.pbest = list(self.position)
    self.fitness = float("inf")  # Lower makespan = better fitness
    self.pbest_fitness = float("inf")


def get_schedule(position, num_machines):
  """Converts continuous positions into discrete 0-based machine indices."""
  return [
      max(0, min(num_machines - 1, int(round(pos)))) for pos in position
  ]


def calculate_makespan(position, proc_matrix, num_machines):
  """Calculates the maximum load (makespan) across all machines."""
  schedule = get_schedule(position, num_machines)
  machine_loads = [0] * num_machines
  for job_idx, machine_idx in enumerate(schedule):
    machine_loads[machine_idx] += proc_matrix[job_idx][machine_idx]
  return max(machine_loads)


# --- User Inputs ---
num_jobs = int(input("Enter total No of Jobs: "))
num_machines = int(input("Enter No of Machine: "))

print("Enter the processing time row by row")
proc_matrix = []
for j in range(num_jobs):
  row = list(map(int, input(f"Job {j} processing time: ").split()))
  proc_matrix.append(row)

# --- PSO Parameters ---
swarm_size = 20
iterations = 50
w, c1, c2 = 0.5, 1.5, 1.5

random.seed(42)
swarm = [Particle(num_jobs, num_machines) for _ in range(swarm_size)]

for particle in swarm:
  particle.fitness = calculate_makespan(
      particle.position, proc_matrix, num_machines
  )
  particle.pbest = list(particle.position)
  particle.pbest_fitness = particle.fitness

gbest = copy.deepcopy(min(swarm, key=lambda x: x.pbest_fitness))

# --- Main PSO Loop ---
for _ in range(iterations):
  for particle in swarm:
    for d in range(num_jobs):
      r1, r2 = random.random(), random.random()
      particle.velocity[d] = (
          w * particle.velocity[d]
          + c1 * r1 * (particle.pbest[d] - particle.position[d])
          + c2 * r2 * (gbest.pbest[d] - particle.position[d])
      )
      particle.position[d] += particle.velocity[d]
      particle.position[d] = max(
          0.0, min(float(num_machines - 1), particle.position[d])
      )

    particle.fitness = calculate_makespan(
        particle.position, proc_matrix, num_machines
    )

    if particle.fitness < particle.pbest_fitness:
      particle.pbest = list(particle.position)
      particle.pbest_fitness = particle.fitness

    if particle.fitness < gbest.pbest_fitness:
      gbest = copy.deepcopy(particle)

# --- Prepare Final Schedule & Load Balance ---
best_schedule = get_schedule(gbest.pbest, num_machines)
optimal_time = gbest.pbest_fitness
machine_loads = [0] * num_machines

# --- Output Matching Handwritten Notes ---
print(f"\nOptimal Execution time: {optimal_time} time units")
for j, m in enumerate(best_schedule):
  duration = proc_matrix[j][m]
  machine_loads[m] += duration
  print(f"Job {j} -> Assigned to Machine {m}   Duration {duration}")

print("\nFind Load balance")
for m in range(num_machines):
  print(f"Machine {m} -> Total Load {machine_loads[m]}")
