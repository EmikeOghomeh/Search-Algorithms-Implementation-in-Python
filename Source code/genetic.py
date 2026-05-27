import random
import time

MOVES = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1)
]

POPULATION_SIZE = 50
CHROMOSOME_LENGTH = 200
GENERATIONS = 100
MUTATION_RATE = 0.1


def random_chromosome():

    return [
        random.choice(MOVES)
        for _ in range(CHROMOSOME_LENGTH)
    ]


def simulate_path(environment, chromosome):

    position = environment.start

    path = [position]

    collisions = 0

    for move in chromosome:

        new_position = (
            position[0] + move[0],
            position[1] + move[1]
        )

        if environment.is_valid(new_position):

            position = new_position
            path.append(position)

        else:
            collisions += 1

    return path, collisions, position


def fitness(environment, chromosome):

    path, collisions, final_position = simulate_path(
        environment,
        chromosome
    )

    goal = environment.goal

    distance = abs(final_position[0] - goal[0]) + abs(final_position[1] - goal[1])

    score = (
        distance * 5 +
        collisions * 20 +
        len(path)
    )

    return score


def selection(population, scores):

    tournament_size = 5

    candidates = random.sample(
        list(zip(population, scores)),
        tournament_size
    )

    candidates.sort(key=lambda x: x[1])

    return candidates[0][0]


def crossover(parent1, parent2):

    point = random.randint(1, CHROMOSOME_LENGTH - 1)

    child = (
        parent1[:point] +
        parent2[point:]
    )

    return child


def mutate(chromosome):

    for i in range(len(chromosome)):

        if random.random() < MUTATION_RATE:

            chromosome[i] = random.choice(MOVES)

    return chromosome


def genetic_algorithm(environment):

    start_time = time.time()

    population = [
        random_chromosome()
        for _ in range(POPULATION_SIZE)
    ]

    best_path = None
    best_score = float("inf")

    fitness_history = []

    for generation in range(GENERATIONS):

        scores = [
            fitness(environment, chromosome)
            for chromosome in population
        ]

        generation_best = min(scores)

        fitness_history.append(generation_best)

        best_index = scores.index(generation_best)

        if generation_best < best_score:

            best_score = generation_best

            best_path, _, _ = simulate_path(
                environment,
                population[best_index]
            )

        new_population = []

        for _ in range(POPULATION_SIZE):

            parent1 = selection(population, scores)
            parent2 = selection(population, scores)

            child = crossover(parent1, parent2)

            child = mutate(child)

            new_population.append(child)

        population = new_population

        print(
            f"Generation {generation + 1} | Best Fitness: {generation_best}"
        )

    end_time = time.time()

    return {
        "path": best_path,
        "best_score": best_score,
        "execution_time": end_time - start_time,
        "fitness_history": fitness_history
    }