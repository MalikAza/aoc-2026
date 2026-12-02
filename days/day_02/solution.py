from typing import Literal, get_args

from fraocme import Solver

Instruction = Literal["r", "o", "y", "g", "b", "v"]
PATTERN_STR = "".join(get_args(Instruction))


class Day2(Solver):
    def __init__(self, day: int = 2, **kwargs):
        super().__init__(day=day, **kwargs)
        self.__pattern = {c: i for i, c in enumerate(PATTERN_STR)}

    def parse(self, raw: str) -> list[str]:
        return [c for c in raw.strip()]

    def __calculate__next_distance(
        self, current: Instruction, target: Instruction
    ) -> int:
        target_i = self.__pattern.get(target)
        current_i = self.__pattern.get(current)

        diff = target_i - current_i

        if diff <= 0:
            diff += 6

        return diff

    def __sort_input(self, data: list[str]) -> list[str]:
        sort_order = PATTERN_STR[0] + PATTERN_STR[:0:-1]

        return sorted(data, key=sort_order.index)

    def part1(self, data: list[str]):
        current: Instruction = "r"
        total_distance = 0

        for c in data:
            total_distance += self.__calculate__next_distance(current, c)
            current = c

        return total_distance

    def part2(self, data: list[str]):
        sorted_data = self.__sort_input(data)

        return self.part1(sorted_data)
