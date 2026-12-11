import random

POP_SIZE = 100
GENERATIONS = 500
MUTATION_RATE = 0.05

classes = [
    ("CS101", "Alan", "A", 45),
    ("BIO202", "Sarah", "B", 40),
    ("CHEM301", "Mike", "C", 65),
    ("MATH101", "Alan", "D", 35)
]

rooms = [("R101", 50), ("R102", 50), ("Auditorium", 100)]
times = ["Mon 9AM", "Mon 11AM", "Tue 9AM", "Fri 6PM"]


def create_population():
    return [
        [(random.randrange(3), random.randrange(4))
         for _ in classes]
        for _ in range(POP_SIZE)
    ]


def fitness(schedule):
    score = 1000

    for i in range(len(classes)):
        for j in range(i + 1, len(classes)):
            if schedule[i][1] == schedule[j][1]:

                if schedule[i][0] == schedule[j][0]:
                    score -= 100

                if classes[i][1] == classes[j][1]:
                    score -= 100

                if classes[i][2] == classes[j][2]:
                    score -= 100

    for i, (room, time) in enumerate(schedule):
        if classes[i][3] > rooms[room][1]:
            score -= 50

        if times[time] == "Fri 6PM":
            score -= 5

    return max(0, score)


def crossover(p1, p2):
    mid = len(classes) // 2
    return p1[:mid] + p2[mid:]


def mutate(child):
    i = random.randrange(len(classes))
    child[i] = (random.randrange(3), random.randrange(4))
    return child


def genetic_algorithm():

    pop = create_population()

    for gen in range(GENERATIONS):

        scores = [fitness(s) for s in pop]

        if max(scores) == 1000:
            return pop[scores.index(1000)]

        best = sorted(
            zip(scores, pop), reverse=True,
            key=lambda x: x[0]
        )[:5]

        new_pop = [s[:] for score, s in best]

        while len(new_pop) < POP_SIZE:

            p1 = random.choice(best)[1]
            p2 = random.choice(best)[1]

            child = crossover(p1, p2)

            if random.random() < MUTATION_RATE:
                child = mutate(child)

            new_pop.append(child)

        pop = new_pop

    return max(pop, key=fitness)


best = genetic_algorithm()

print("Optimized Timetable")
print("Fitness Score:", fitness(best), "/1000")

for i, (room, time) in enumerate(best):
    print(classes[i][0], rooms[room][0], times[time])
