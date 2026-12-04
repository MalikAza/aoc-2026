from itertools import permutations

from fraocme import Solver
from fraocme.geometry import Position
from fraocme.grid import Grid


class Day3(Solver):
    tree_positions: list[Position] | None = None
    grid: Grid[str] | None = None

    def __init__(self, day: int = 3, **kwargs):
        super().__init__(day=day, **kwargs)

    def parse(self, raw: str) -> Grid[str]:
        if not self.grid:
            self.grid = Grid.from_chars(raw)
            self.tree_positions = self.grid.find("#")

        return self.grid

    def __get_vector(self, a: Position, b: Position) -> tuple[int, int]:
        dx = b[0] - a[0]
        dy = b[1] - a[1]

        return (dx, dy)

    def __count_squares(self, aligned_only: bool) -> int:
        trees = set(self.tree_positions)
        total = 0

        for a, b in permutations(self.tree_positions, 2):
            dx, dy = self.__get_vector(a, b)

            if aligned_only and dx != 0 and dy != 0:
                continue

            """
            Vector Pattern:
            (dx, dy), (-dy, dx), (-dx, -dy), (dy, -dx)
            """
            c = (b[0] - dy, b[1] + dx)
            d = (c[0] - dx, c[1] - dy)

            if c in trees and d in trees:
                total += 1

        return total // 4

    def part1(self, data: Grid[str]):
        return self.__count_squares(aligned_only=True)

    def part2(self, data: Grid[str]):
        return self.__count_squares(aligned_only=False)
