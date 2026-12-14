# Eight Queens – Genetic Algorithm

Solve the Eight Queens puzzle (and the N-Queens extension) with a Genetic
Algorithm built from scratch in Python using OOP.

A chromosome is 8 genes; gene *i* is the row (1–8) of the queen in column *i*,
with no repeats (e.g. `[4, 2, 7, 3, 6, 8, 5, 1]`).
**Fitness = 28 − number of diagonal conflicts** (28 = a valid solution).

## Parts, owners and order

The files are numbered in pipeline order. Each member owns one file, its tests
and its section of the report.

| # | File | Owner | What it contains | Depends on |
|---|------|-------|------------------|------------|
| 1 | `task1_chromosome.py` | Member 1 | `Individual`, `Population`, fitness (28 − conflicts), `is_solution()`, `print_board()` | — |
| 2 | `task2_selection.py` | Member 2 | `Selection` (tournament, roulette, rank), parent pairing, elitism, replacement | 1 |
| 3 | `task3_operators.py` | Member 3 | `Crossover` (OX, PMX, rate), `Mutation` (swap, inversion, scramble, rate) | 1 |
| 4 | `task4_engine.py` | Member 4 | `GeneticAlgorithm`: evolution loop, termination, adaptive mutation, statistics, fitness plot | 1, 2, 3 |
| 5 | `task5_nqueens.py` | Member 5 | `NQueensIndividual` (O(N) fitness), `NQueensGA`, input of N, verifier, N×N board | 1–4 |
| — | `main.py` | Member 4 | Runs the parts in order: 8-queens by default, `--nqueens` for N-Queens | all |

**Order of work:** 1 → 2 and 3 in parallel → 4 integrates → 5 extends → everyone writes the report.

Tasks 2 and 3 can start right away using the names listed in `task1_chromosome.py`.
Don't rename them without telling the team.

## How to use this repo

Each file lists the classes and functions its owner has to write, as comments.
Replace the comments with your code; keep the names so the parts fit together.
Each member also writes unit tests for their part (listed at the bottom of each file).

## Report (PDF)

| Section | Writer |
|---------|--------|
| Problem description, chromosome, fitness function, population | Member 1 |
| Selection, elitism and replacement | Member 2 |
| Crossover and mutation (why they must preserve permutations) | Member 3 |
| GA workflow, parameters, class diagram, 8-queens results and plot | Member 4 |
| N-Queens extension, fast fitness, results for different N | Member 5 |

Everyone reviews the whole report and reads all the code before the discussion.

## Deadline

Submit **two days before the discussion day** (otherwise −1 mark). Internal
deadline: about 4 days before the discussion.

## Suggested workflow

Each member works on a branch named after their part (e.g. `task2-selection`)
and opens a pull request into `main`.
