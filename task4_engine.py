# Also owns main.py
#
# Report section: GA workflow, parameters, class diagram, 8-queens results and fitness plot

import random
import time
import math
import matplotlib.pyplot as plt

from task1_chromosome import Individual
from task2_selection import Selection
from task3_operators import Crossover, Mutation

class GeneticAlgorithm:

    def __init__(
        self,
        population_size=100,
        crossover_rate=0.8,
        mutation_rate=0.2,
        elitism_count=2,
        max_generations=1000,
        selection=None,
        crossover=None,
        mutation=None,
        stagnation_limit=100,
        stagnation_strategy="adaptive",
        injection_rate=0.2
    ):


        self.population_size = population_size
        self.crossover_rate = crossover_rate
        self.mutation_rate = mutation_rate
        self.elitism_count = elitism_count
        self.max_generations = max_generations

        self.selection = selection or Selection()

        self.crossover = crossover or Crossover(method="ox", rate=crossover_rate)
        

        self.mutation = (
            mutation or Mutation(method="swap", rate=mutation_rate)
        )

        self.stagnation_limit = stagnation_limit
        self.stagnation_strategy = stagnation_strategy
        self.injection_rate = injection_rate

        # Statistics
        self.population = []
        self.generation = 0

        self.best_fitness_history = []
        self.average_fitness_history = []

        self.best_individual = None
        self.best_fitness = -1

        self.generations_without_improvement = 0
        self.runtime = 0

        self.start_time = None

        # Keep original mutation rate for adaptive mutation
        self.original_mutation_rate = mutation_rate


    def initialize_population(self):

        self.population = [
            Individual.random()
            for _ in range(self.population_size)
        ]

        return self.population

   
    def evaluate(self, population):

        for individual in population:
            _ = individual.fitness

        return population

    # --------------------------------------------------
    # 3. BUILD ONE NEW GENERATION
    # --------------------------------------------------

    def step(self, population):

        offspring = []

        # Number of individuals that must be created
        offspring_count = self.population_size - self.elitism_count

        # Number of parent pairs required
        number_of_pairs = math.ceil(offspring_count / 2)

        # Select parent pairs
        parent_pairs = self.selection.select_parent_pairs(
            population,
            number_of_pairs
        )

        # Crossover and mutation
        for parent1, parent2 in parent_pairs:

            child1, child2 = self.crossover(parent1, parent2)

            child1 = self.mutation(child1)
            child2 = self.mutation(child2)

            offspring.append(child1)
            offspring.append(child2)

        # Keep only the required number of children
        offspring = offspring[:offspring_count]

        # Evaluate offspring
        self.evaluate(offspring)

        # Replace old population with new generation
        new_population = self.selection.replacement(
            current_population=population,
            offspring=offspring,
            population_size=self.population_size,
            elite_count=self.elitism_count
        )

        return new_population

    def record_stats(self, population):

        fitness_values = [
            individual.fitness
            for individual in population
        ]

        current_best = max(
            population,
            key=lambda individual: individual.fitness
        )

        average_fitness = sum(fitness_values) / len(fitness_values)

        current_best_fitness = current_best.fitness

        # Check improvement
        if current_best_fitness > self.best_fitness:

            self.best_fitness = current_best_fitness
            self.best_individual = current_best.copy()

            self.generations_without_improvement = 0

        else:

            self.generations_without_improvement += 1

        # Save history
        self.best_fitness_history.append(
            self.best_fitness
        )

        self.average_fitness_history.append(
            average_fitness
        )

        return {
            "generation": self.generation,
            "best_fitness": self.best_fitness,
            "average_fitness": average_fitness
        }

   
    def should_stop(self):

        # Condition 1: Solution found
        if self.best_fitness == Individual.max_fitness():
            return True

        # Condition 2: Maximum generations reached
        if self.generation >= self.max_generations:
            return True

        # Condition 3: No improvement for too long
        if self.generations_without_improvement >= self.stagnation_limit:
            return True

        return False

   
    def handle_stagnation(self, population):

        if self.stagnation_strategy == "adaptive":

            # Increase mutation rate gradually
            new_rate = min(
                max(self.mutation_rate * 1.5, 0.05),
                0.8
            )

            self.mutation_rate = new_rate

            # Update mutation operator
            self.mutation.rate = new_rate

            print(
                f"Stagnation detected! "
                f"Mutation rate increased to {new_rate:.2f}"
            )

        elif self.stagnation_strategy == "injection":

            # Calculate number of random individuals
            number_to_replace = max(
                1,
                int(self.population_size * self.injection_rate)
            )

            number_to_replace = min(
                number_to_replace,
                self.population_size - self.elitism_count
            )

            # Preserve the best individuals
            sorted_population = sorted(
                population,
                key=lambda individual: individual.fitness,
                reverse=True
            )

            new_population = [
                individual.copy()
                for individual in sorted_population[
                    :self.population_size - number_to_replace
                ]
            ]

            # Add random individuals
            for _ in range(number_to_replace):
                new_population.append(Individual.random())

            self.population = new_population

            print(
                f"Stagnation detected! "
                f"{number_to_replace} random individuals injected."
            )

    def run(self):

        self.start_time = time.time()

        # Initialize population
        self.initialize_population()

        # Evaluate initial population
        self.evaluate(self.population)

        # Record generation 0
        self.record_stats(self.population)

        # Run generations
        while not self.should_stop():

            # Create next generation
            self.population = self.step(self.population)

            self.generation += 1

            # Record statistics
            stats = self.record_stats(self.population)

            print(
                f"Generation: {self.generation:4d} | "
                f"Best Fitness: {stats['best_fitness']:2d}/28 | "
                f"Average Fitness: {stats['average_fitness']:.2f}"
            )

            # Handle stagnation periodically, before termination
            if (
                self.generations_without_improvement > 0
                and self.generations_without_improvement
                % max(1, self.stagnation_limit // 2) == 0
                and not self.should_stop()
            ):

                self.handle_stagnation(self.population)

        self.runtime = time.time() - self.start_time

        return self.best_individual

    def plot(self):

        generations = range(
            len(self.best_fitness_history)
        )

        plt.figure(figsize=(10, 6))

        plt.plot(
            generations,
            self.best_fitness_history,
            label="Best Fitness",
            linewidth=2
        )

        plt.plot(
            generations,
            self.average_fitness_history,
            label="Average Fitness",
            linewidth=2
        )

        plt.xlabel("Generation")
        plt.ylabel("Fitness")

        plt.title("Genetic Algorithm - 8 Queens")

        plt.ylim(0, Individual.max_fitness() + 1)

        plt.legend()
        plt.grid(True)

        plt.tight_layout()
        plt.show()

    def report(self):

        if self.best_individual is None:
            print("Please run the Genetic Algorithm first.")
            return

        print("\n" + "=" * 45)
        print("       GENETIC ALGORITHM REPORT")
        print("=" * 45)

        print("\nBest Board:")

        self.best_individual.print_board()

        print("\nBest Chromosome:")
        print(self.best_individual.genes)

        print(
            f"\nBest Fitness: "
            f"{self.best_individual.fitness}/"
            f"{Individual.max_fitness()}"
        )

        print(
            f"Is Solution: "
            f"{self.best_individual.is_solution()}"
        )

        print(f"Generations: {self.generation}")

        print(f"Runtime: {self.runtime:.4f} seconds")

        print("=" * 45)