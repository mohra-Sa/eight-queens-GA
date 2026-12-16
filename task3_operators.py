import random


def random_segment(n):
    # two cut points start <= end (both included), different when n >= 2
    if n < 2:
        return 0, n - 1
    start, end = sorted(random.sample(range(n), 2))
    return start, end


class Crossover:

    def __init__(self, method="ox", rate=0.8):
        methods = {"ox": self.order_crossover, "pmx": self.pmx}
        if method not in methods:
            raise ValueError(f"unknown crossover method: {method}")
        if not 0 <= rate <= 1:
            raise ValueError("crossover rate must be between 0 and 1")
        self.method = method
        self.rate = rate
        self._operator = methods[method]

    # takes two Individuals, returns two new Individuals (parents are not changed)
    def __call__(self, parent1, parent2):
        child1, child2 = parent1.copy(), parent2.copy()
        if random.random() < self.rate:
            # assigning .genes also clears the cached fitness
            child1.genes, child2.genes = self._operator(parent1.genes, parent2.genes)
        return child1, child2

    # Order Crossover: works on two lists of genes, returns two lists
    def order_crossover(self, p1, p2):
        start, end = random_segment(len(p1))
        return self._ox_child(p1, p2, start, end), self._ox_child(p2, p1, start, end)

    # Partially Mapped Crossover: works on two lists of genes, returns two lists
    def pmx(self, p1, p2):
        start, end = random_segment(len(p1))
        return self._pmx_child(p1, p2, start, end), self._pmx_child(p2, p1, start, end)

    @staticmethod
    def _ox_child(p1, p2, start, end):
        n = len(p1)
        child = [None] * n
        child[start:end + 1] = p1[start:end + 1]
        used = set(p1[start:end + 1])

        # read p2 starting after the segment (wrapping around), skip used genes
        rest = [p2[(end + 1 + i) % n] for i in range(n)]
        rest = [gene for gene in rest if gene not in used]

        # fill the empty positions, also starting after the segment
        for i, gene in enumerate(rest):
            child[(end + 1 + i) % n] = gene
        return child

    @staticmethod
    def _pmx_child(p1, p2, start, end):
        child = list(p2)
        child[start:end + 1] = p1[start:end + 1]
        mapping = {p1[i]: p2[i] for i in range(start, end + 1)}

        # outside the segment keep p2's gene; if the segment already has it,
        # follow the mapping until we reach a gene that is free
        for i in range(len(p1)):
            if start <= i <= end:
                continue
            gene = p2[i]
            while gene in mapping:
                gene = mapping[gene]
            child[i] = gene
        return child


class Mutation:

    def __init__(self, method="swap", rate=0.2):
        methods = {
            "swap": self.swap,
            "inversion": self.inversion,
            "scramble": self.scramble,
        }
        if method not in methods:
            raise ValueError(f"unknown mutation method: {method}")
        if not 0 <= rate <= 1:
            raise ValueError("mutation rate must be between 0 and 1")
        self.method = method
        self.rate = rate  # the engine can change this for adaptive mutation
        self._operator = methods[method]

    # takes an Individual, returns a new Individual (the original is not changed)
    def __call__(self, individual):
        mutant = individual.copy()
        if random.random() < self.rate:
            # assigning .genes also clears the cached fitness
            mutant.genes = self._operator(individual.genes)
        return mutant

    # exchange two genes
    def swap(self, genes):
        genes = list(genes)
        i, j = random_segment(len(genes))
        genes[i], genes[j] = genes[j], genes[i]
        return genes

    # reverse a random segment
    def inversion(self, genes):
        genes = list(genes)
        start, end = random_segment(len(genes))
        genes[start:end + 1] = genes[start:end + 1][::-1]
        return genes

    # shuffle a random segment
    def scramble(self, genes):
        genes = list(genes)
        start, end = random_segment(len(genes))
        segment = genes[start:end + 1]
        random.shuffle(segment)
        genes[start:end + 1] = segment
        return genes
