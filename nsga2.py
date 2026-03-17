# nsga2.py

import random
from objectives import evaluate_population
from utils import fast_non_dominated_sort, crowding_distance

POP_SIZE = 50
GENERATIONS = 100
MUTATION_RATE = 0.1


def init_population():
    return [random.uniform(-10, 10) for _ in range(POP_SIZE)]


def tournament_selection(pop):
    a, b = random.sample(pop, 2)
    return a if sum(a[1:]) < sum(b[1:]) else b


def crossover(p1, p2):
    return (p1 + p2) / 2


def mutate(x):
    if random.random() < MUTATION_RATE:
        return x + random.uniform(-1, 1)
    return x


def create_offspring(pop):
    offspring = []
    while len(offspring) < POP_SIZE:
        p1 = tournament_selection(pop)
        p2 = tournament_selection(pop)
        child = crossover(p1[0], p2[0])
        child = mutate(child)
        offspring.append(child)
    return offspring


def nsga2():
    population = init_population()

    for _ in range(GENERATIONS):
        evaluated = evaluate_population(population)

        offspring = create_offspring(evaluated)
        combined = evaluate_population(population + offspring)

        fronts = fast_non_dominated_sort(combined)

        new_population = []

        for front in fronts:
            if len(new_population) + len(front) > POP_SIZE:
                distances = crowding_distance(front)
                front.sort(key=lambda x: distances[x], reverse=True)
                new_population.extend(
                    [x[0] for x in front[:POP_SIZE - len(new_population)]]
                )
                break
            else:
                new_population.extend([x[0] for x in front])

        population = new_population

    final_eval = evaluate_population(population)
    final_fronts = fast_non_dominated_sort(final_eval)

    return final_fronts[0]


if __name__ == "__main__":
    pareto_front = nsga2()

    print("\nPareto Front:\n")
    for sol in pareto_front:
        print(sol)
