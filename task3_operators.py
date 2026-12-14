# =====================================================================
# Task 3 - Crossover and mutation operators
# Owner: Member 3
# Pipeline step: 3 of 5 (depends on Task 1; runs in parallel with Task 2)
# =====================================================================
#
# Every operator must return a valid permutation of 1..8
# (plain one-point crossover cannot guarantee this).
#
# class Crossover
#   __init__(method, rate)          method: "ox" | "pmx"
#   __call__(parent1, parent2)      with probability 1 - rate, children = copies of parents
#   order_crossover(p1, p2)         Order Crossover (OX)
#   pmx(p1, p2)                     Partially Mapped Crossover (PMX)
#
# class Mutation
#   __init__(method, rate)          method: "swap" | "inversion" | "scramble"
#   __call__(individual)            apply with probability rate (per individual)
#   swap(genes)                     exchange two genes
#   inversion(genes)                reverse a random segment
#   scramble(genes)                 shuffle a random segment
#
# Unit tests
#   thousands of random parents: every child is a permutation of 1..8
#
# Report section: crossover and mutation (why they must preserve permutations)
