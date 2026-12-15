import random
from task1_chromosome import Individual


class Selection:

    def __init__(self,tournament_size=3, elitism_rate=0.10):
         
         self.tournament_size = tournament_size
         self.elitism_rate = elitism_rate

    #select the individual with the highest fitness value
    def tournament_selection(self,population):

        if not population:
            raise ValueError("population can not by empty")
        k=min(self.tournament_size, len(population))

        candidates=random.sample(population,k)
        winner = max(candidates, key=lambda individual: individual.fitness)

        return winner

    # chose 2 parents
    def select_parents(self, population):
        if len(population) < 2:
            raise ValueError("At least two individuals are required.")

        parent1 = self.tournament_selection(population)

        remaining_population = [
            individual for individual in population
            if individual is not parent1
        ]

        parent2 = self.tournament_selection(remaining_population)

        return parent1.copy(), parent2.copy()
    
    #select the required number of pairs 
    def select_parent_pairs(self,population,num_pairs):

        parent_pairs = []

        for _ in range(num_pairs):
            parent1, parent2 = self.select_parents(population)
            parent_pairs.append((parent1, parent2))

        return parent_pairs     
              
    #list the most fit individuals in the population, up to elite_count
    def get_elites(self,population,elite_count=None):

        if not population:
            raise ValueError("population can not by empty")

        if elite_count is None:
            elite_count = max(
                1,
                int(len(population) * self.elitism_rate)
            )

        elite_count = min(elite_count, len(population))

        sorted_population = sorted(
            population,
            key=lambda individual: individual.fitness,
            reverse=True
        )

        elites = [
            individual.copy()
            for individual in sorted_population[:elite_count]
        ]

        return elites


    #create the next generation by keeping the elites and filling the rest with the best offspring
    
    def replacement(
        self,
        current_population,
        offspring,
        population_size=None,
        elite_count=None
    ):
    

        if not current_population:
            raise ValueError("Current population cannot be empty.")

        if population_size is None:
            population_size = len(current_population)

        if population_size <= 0:
            raise ValueError("Population size must be positive.")

        if elite_count is None:
            elite_count = max(
                1,
                int(population_size * self.elitism_rate)
            )

        elite_count = min(elite_count, population_size)

        #preserve the best individuals
        elites = self.get_elites(current_population, elite_count)

        next_generation = elites.copy()

        # remember which original individuals were preserved
        elite_ids = {
            id(individual)
            for individual in sorted(
                current_population,
                key=lambda individual: individual.fitness,
                reverse=True
            )[:elite_count]
        }

        # add the best offspring
        sorted_offspring = sorted(
            offspring,
            key=lambda individual: individual.fitness,
            reverse=True
        )

        for individual in sorted_offspring:
            if len(next_generation) >= population_size:
                break

            next_generation.append(individual.copy())

        #if offspring are insufficient, fill from old population
        if len(next_generation) < population_size:

            remaining_old = [
                individual
                for individual in current_population
                if id(individual) not in elite_ids
            ]

            remaining_old.sort(
                key=lambda individual: individual.fitness,
                reverse=True
            )

            for individual in remaining_old:
                if len(next_generation) >= population_size:
                    break

                next_generation.append(individual.copy())

        return next_generation
