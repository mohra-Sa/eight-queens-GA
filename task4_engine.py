# =====================================================================
# Task 4 - GeneticAlgorithm engine and main program
# Owner: Member 4
# Pipeline step: 4 of 5 (joins Tasks 1, 2 and 3)
# =====================================================================
#
# class GeneticAlgorithm
#   __init__(population_size, crossover_rate, mutation_rate, elitism_count,
#            max_generations, selection, crossover, mutation)
#   run()                       initialise -> evaluate -> select -> crossover -> mutate -> replace
#   step(population)            build one new generation
#   should_stop()               fitness == 28, max generations, or no improvement for X generations
#   handle_stagnation()         raise mutation rate (adaptive) or inject random individuals
#   record_stats(population)    best and average fitness per generation
#   plot()                      best and average fitness vs generation (matplotlib)
#   report()                    board, best chromosome, fitness, generations, runtime
#
# Also owns main.py
#
# Report section: GA workflow, parameters, class diagram, 8-queens results and fitness plot
