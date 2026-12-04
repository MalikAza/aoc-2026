from fraocme import Solver, parse


class Day4(Solver):
    def __init__(self, day: int = 4, **kwargs):
        super().__init__(day=day, **kwargs)

    def parse(self, raw: str) -> list[str]:
        return parse.lines(raw)

    def __is_valid_pattern(self, size: int, barcode: list[str]) -> bool:
        for start in range(size):
            colors = set(barcode[start::size])
            colors.discard("?")

            if len(colors) > 1:
                return False

        return True

    def __calculate_minimal_pattern_length(self, barcode: list[str]) -> int:
        unique_colors = set(barcode)
        unique_colors.discard("?")

        for i in range(len(unique_colors) or 1, len(barcode) + 1):
            if self.__is_valid_pattern(i, barcode):
                return i

        return 0

    def part1(self, data: list[str]):
        total = 0

        for barcode in data:
            total += self.__calculate_minimal_pattern_length([c for c in barcode])

        return total

    def part2(self, data: list[str]):
        one_big_barcode = []

        for barcode in data:
            one_big_barcode.extend(barcode)

        return self.__calculate_minimal_pattern_length([c for c in one_big_barcode])
