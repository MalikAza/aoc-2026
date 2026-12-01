from fraocme import Solver


class Day1(Solver):
    def __init__(self, day: int = 1, **kwargs):
        super().__init__(day=day, **kwargs)

    def parse(self, raw: str):
        """Parse the input data."""
        return raw.strip().split("\n")

    def part1(self, data):
        """Solve part 1."""
        return None

    def part2(self, data):
        """Solve part 2."""
        return None
