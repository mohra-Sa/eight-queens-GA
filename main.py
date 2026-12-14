# =====================================================================
# main.py - runs the parts in order
# Owner: Member 4
# =====================================================================
#
# Order:
#   1. task1_chromosome   Individual, Population
#   2. task2_selection    Selection, elitism, replace
#   3. task3_operators    Crossover, Mutation
#   4. task4_engine       GeneticAlgorithm
#   5. task5_nqueens      NQueensGA
#
# run_eight_queens()      run GeneticAlgorithm, show board, best chromosome,
#                         fitness, generation count and fitness plot
# run_n_queens()          read N, run NQueensGA, show board and verify result
#
# Default: run_eight_queens(); with --nqueens: run_n_queens()
