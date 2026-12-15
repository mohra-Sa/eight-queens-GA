import random


class Individual:
    N = 8  # board size

    def __init__(self, genes=None):
        if genes is None:
            genes = random.sample(range(1, self.N + 1), self.N)
        self.genes = genes  

    @property
    def genes(self):
        return self._genes

    @genes.setter
    def genes(self, values):
        values = list(values)
        if len(values) != self.N:
            raise ValueError(f"chromosome needs {self.N} genes, got {len(values)}")
        self._genes = values
        self._fitness = None  

    def set_gene(self, index, value):
        self._genes[index] = value
        self._fitness = None

    def invalidate(self):
        self._fitness = None

    @classmethod
    def random(cls):
        return cls()

    def is_permutation(self):
        #True when the genes are exactly the numbers 1..N, each used once.
        return sorted(self._genes) == list(range(1, self.N + 1))

    @classmethod
    def max_fitness(cls):
        return cls.N * (cls.N - 1) // 2

    def conflicts(self):
        g = self._genes
        count = 0
        for i in range(self.N):
            for j in range(i + 1, self.N):
                if abs(g[i] - g[j]) == j - i:
                    count += 1
        return count

    @property
    def fitness(self):
        if self._fitness is None:
            self._fitness = self.max_fitness() - self.conflicts()
        return self._fitness

    def is_solution(self):
        g = self._genes
        if len(g) != self.N or any(not 1 <= r <= self.N for r in g):
            return False  # columns / board bounds
        if len(set(g)) != self.N:
            return False  # rows
        for i in range(self.N):
            for j in range(i + 1, self.N):
                if abs(g[i] - g[j]) == j - i:
                    return False  # diagonals
        return True

    def copy(self):
        clone = self.__class__(list(self._genes))
        clone._fitness = self._fitness
        return clone

    def print_board(self):
        print(self.board_string())

    def board_string(self):
        n = self.N
        header = "    " + " ".join(f"{c:>2}" for c in range(1, n + 1))
        lines = [header, "   +" + "---" * n + "+"]
        for row in range(1, n + 1):
            cells = " ".join(" Q" if self._genes[col] == row else " ." for col in range(n))
            lines.append(f"{row:>2} |{cells} |")
        lines.append("   +" + "---" * n + "+")
        return "\n".join(lines)

    def __eq__(self, other):
        return isinstance(other, Individual) and self._genes == other._genes

    def __hash__(self):
        return hash(tuple(self._genes))

    def __lt__(self, other):
        return self.fitness < other.fitness

    def __str__(self):
        return f"{self._genes}  fitness = {self.fitness}/{self.max_fitness()}"

    def __repr__(self):
        return f"{self.__class__.__name__}({self._genes})"
