from fraocme import Solver
from fraocme.geometry import Position
from fraocme.grid import SOUTH, Direction, Grid


class Day3(Solver):
    tree_positions: list[Position] | None = None
    grid: Grid[str] | None = None

    def __init__(self, day: int = 3, **kwargs):
        super().__init__(day=day, **kwargs)

    def parse(self, raw: str) -> Grid[str]:
        if not self.grid:
            self.grid = Grid.from_chars(raw)
            self.__find_every_tree_positions(self.grid)

        return self.grid

    def __find_every_tree_positions(self, grid: Grid[str]) -> list[Position]:
        if not self.tree_positions:
            self.tree_positions = grid.find("#")

        return self.tree_positions

    def __find_trees_at_rights(self, pos: Position) -> list[Position]:
        return list(
            filter(
                lambda x: x[1] == pos[1] and x[0] > pos[0],
                self.tree_positions,
            )
        )

    def __find_tree(
        self, from_pos: Position, distance: int, direction: Direction
    ) -> Position | None:
        match direction.name:
            case SOUTH.name:
                pos = Position((from_pos[0], from_pos[1] + distance))
            case _:
                raise NotImplementedError

        try:
            cell = self.grid.at(pos)
        except IndexError:
            return None

        return pos if cell == "#" else None

    def __find_squares(
        self,
        top_left_pos: Position,
    ):
        found = 0
        rights = self.__find_trees_at_rights(top_left_pos)

        for right_pos in rights:
            distance = right_pos[0] - top_left_pos[0]
            bottom_pos = self.__find_tree(top_left_pos, distance, SOUTH)

            if not bottom_pos:
                continue

            bottom_right_pos = self.__find_tree(right_pos, distance, SOUTH)
            if not bottom_right_pos:
                continue

            found += 1

        return found

    def part1(self, data: Grid[str]):
        total: int = 0

        for pos in self.tree_positions:
            total += self.__find_squares(pos)

        return total

    def part2(self, data: Grid[str]): ...
