# =====================================================================
# Task 1 - Chromosome, fitness function and population
# Owner: Member 1
# Pipeline step: 1 of 5 (depends on nobody; needed by Tasks 2-5)
# =====================================================================
#
# Chromosome: 8 genes, gene i = row (1-8) of the queen in column i,
# a permutation of 1..8 (no repeats). Example: [4, 2, 7, 3, 6, 8, 5, 1]
# Fitness = 28 - number of diagonal conflicts
#
# class Individual
#   __init__(genes=None)        random permutation of 1..8 if no genes given
#   is_permutation()            genes contain 1..8 exactly once
#   conflicts()                 count pairs with |row_i - row_j| == |i - j|
#   fitness                     28 - conflicts, cached; recompute after any gene change
#   invalidate()                clear the cached fitness
#   is_solution()               check rows, columns and diagonals (not only fitness == 28)
#   copy()
#   print_board()               draw the 8x8 board with the queens
#   __str__()
#
# class Population
#   __init__(size)              create P random individuals
#   evaluate()                  compute fitness of every individual
#   sort()                      best first
#   best()                      best individual
#   average_fitness()
#   diversity()                 number of unique chromosomes
#
# Unit tests
#   fitness of [4, 2, 7, 3, 6, 8, 5, 1]
#   boards with a known number of conflicts
#
# Report section: problem description, chromosome, fitness function, population
