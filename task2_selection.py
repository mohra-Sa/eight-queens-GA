# =====================================================================
# Task 2 - Parent selection, elitism and survivor replacement
# Owner: Member 2
# Pipeline step: 2 of 5 (depends on Task 1; runs in parallel with Task 3)
# =====================================================================
#
# class Selection
#   __init__(method, tournament_size)   method: "tournament" | "roulette" | "rank"
#   select(individuals)                 return one parent using the chosen method
#   tournament(individuals)             pick k at random, return the fittest
#   roulette(individuals)               fitness-proportionate, safe when all fitness values are equal
#   rank(individuals)                   probability by rank
#   parent_pairs(individuals, n_pairs)  list of (parent1, parent2) to fill one generation
#
# elitism(population, e)                copy the best e individuals unchanged
# replace(population, elites, offspring, remove_duplicates=False)
#                                       build the next generation, keep size constant,
#                                       optionally drop duplicate chromosomes
#
# Unit tests
#   fitter individuals are selected more often
#   population size never changes
#
# Report section: selection, elitism and replacement (methods and why)
