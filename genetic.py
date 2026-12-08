import random
import matplotlib.pyplot as plt

def fitness(x):
    return x * x

# Fixed initial population
pop = [2, 5, 8, 10, 15, 18, 20, 22, 25, 28]

best_fitness = []

for i in range(10):

    # Selection
    pop.sort(key=fitness, reverse=True)
    p1, p2 = pop[0], pop[1]

    # Crossover
    child = (p1 + p2) // 2

    # Mutation
    if random.random() < 0.2:
        child = 30

    # Replacement
    pop[-1] = child

    # Best fitness
    best = max(pop, key=fitness)
    best_fitness.append(fitness(best))

# Final result
best = max(pop, key=fitness)

print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))

# Graph
plt.plot(range(1, 11), best_fitness,
         marker='o', label='Best Fitness')

plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.title("Genetic Algorithm")
plt.legend()
plt.grid()
plt.show()
