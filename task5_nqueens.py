# =====================================================================
# Task 5 - N-Queens extension (separate class)
# Owner: Member 5
# Pipeline step: 5 of 5 (extends Tasks 1-4)
# =====================================================================
#
# class NQueensIndividual(Individual)
#   __init__(n, genes=None)     genes = permutation of 1..N
#   max_fitness()               N(N-1)/2
#   conflicts()                 O(N): count queens on each diagonal (r - c and r + c),
#                               sum k(k-1)/2 per diagonal
#   fitness                     max_fitness - conflicts
#
# class NQueensGA(GeneticAlgorithm)
#   __init__(n, ...)            set target fitness for N, scale population size
#                               and max generations with N
#
# read_n()                      ask the user for N; reject non-integers and N = 2 or 3
# verify(genes)                 independent check of rows, columns and diagonals
# print_board(genes)            draw an N x N board
#
# Unit tests
#   N = 4, 8, 10, 12, 20, record the generations each needs
#
# Report section: N-Queens extension, fast fitness, results for different N
