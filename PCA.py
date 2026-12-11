import copy
import random
from sklearn.datasets import make_classification
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


class Cell:

  def __init__(self, features):
    self.features = features
    self.fitness = 0.0


def evaluate_model(selected_features, X_train, X_test, y_train, y_test):
  """Trains a classifier using the selected 0-based feature indices and returns accuracy %."""
  model = RandomForestClassifier(n_estimators=50, random_state=42)
  model.fit(X_train[:, selected_features], y_train)
  predictions = model.predict(X_test[:, selected_features])
  return round(accuracy_score(y_test, predictions) * 100, 1)


def fitness(features, X_train, X_test, y_train, y_test):
  return evaluate_model(features, X_train, X_test, y_train, y_test)


def random_features_set(num_cells, total_features, subset_size):
  """Initializes cells with random subsets from the initial features."""
  population = []
  for _ in range(num_cells):
    chosen = random.sample(range(total_features), subset_size)
    population.append(Cell(chosen))
  return population


def get_neighbors(index, population):
  n = len(population)
  left = population[(index - 1) % n]
  right = population[(index + 1) % n]
  return [left, right]


def update_features(current_features, best_neigh, total_features, subset_size):
  combined = list(set(current_features + best_neigh.features))

  if random.random() < 0.3:
    new_feat = random.randint(0, total_features - 1)
    if new_feat not in combined:
      combined.append(new_feat)

  if len(combined) >= subset_size:
    return random.sample(combined, subset_size)
  else:
    while len(combined) < subset_size:
      extra = random.randint(0, total_features - 1)
      if extra not in combined:
        combined.append(extra)
    return combined


# --- User Inputs ---
initial_features = int(input("Enter Initial features: "))
cells = int(input("Enter No of cells: "))
iterations = int(input("Enter No of iterations: "))
subset_size = int(
    input(f"Enter number of features to select (1 to {initial_features - 1}): ")
)

# Generate synthetic dataset matching user's Initial features count
informative = max(1, initial_features // 2)
redundant = max(0, initial_features - informative)
X, y = make_classification(
    n_samples=200,
    n_features=initial_features,
    n_informative=informative,
    n_redundant=redundant,
    random_state=42,
)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# --- Main Algorithm ---
population = random_features_set(cells, initial_features, subset_size)

for cell in population:
  cell.fitness = fitness(cell.features, X_train, X_test, y_train, y_test)

best = copy.deepcopy(max(population, key=lambda x: x.fitness))

for i in range(iterations):
  for idx, cell in enumerate(population):
    neigh = get_neighbors(idx, population)
    best_neigh = max(neigh, key=lambda x: x.fitness)

    cell.features = update_features(
        cell.features, best_neigh, initial_features, subset_size
    )
    cell.fitness = fitness(cell.features, X_train, X_test, y_train, y_test)

    if cell.fitness > best.fitness:
      best = copy.deepcopy(cell)

# Convert 0-based indices to 1-based feature numbers
all_features = list(range(1, initial_features + 1))
selected_features = sorted([f + 1 for f in best.features])
unselected_features = [f for f in all_features if f not in selected_features]

# --- Output ---
print("\nOutput")
print(f"Initial features : {initial_features}")
print(f"No of cells : {cells}")
print(f"No of iterations = {iterations}")
print(f"Selected features = {selected_features}")
print(f"Best accuracy = {best.fitness}")
print(f"Unselected features = {unselected_features}")
print("Feature selection completed successfully")
