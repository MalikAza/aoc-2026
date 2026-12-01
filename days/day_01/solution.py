from functools import reduce
from operator import mul
from typing import Literal

import fraocme.common.parser as Parser
import fraocme.common.utils as Utils
from fraocme import Solver


class Day1(Solver):
    __freqs: dict[int, int] | None

    def __init__(self, day: int = 1, **kwargs):
        super().__init__(day=day, **kwargs)
        self.__freqs = None

    def parse(self, raw: str):
        return Parser.ints(raw)

    def __sort_frequencies(self, data: list[int], reverse: bool):
        if not self.__freqs:
            self.__freqs = Utils.frequencies(data)

        return sorted(self.__freqs.items(), key=lambda x: x[1], reverse=reverse)

    def __three_firsts(
        self, data: list[int], option: Literal["most", "least"] = "most"
    ):
        sorted_freqs = self.__sort_frequencies(data, reverse=(option == "most"))

        return [x[0] for x in sorted_freqs[:3]]

    def part1(self, data: list[int]):
        most_commons = self.__three_firsts(data, "most")

        return reduce(mul, most_commons)

    def part2(self, data: list[int]):
        least_commons = self.__three_firsts(data, "least")

        return reduce(mul, least_commons)
