# Day 10 of Advent of Code 2016
# Balance Bots

import re
import unittest
from collections import defaultdict
from dataclasses import dataclass, field
from math import prod

from aoc.helpers import import_input, parse_input


@dataclass
class Output:
    chips: list[int] = field(default_factory=list)


@dataclass
class Bot(Output):
    target_low: Output = None
    target_high: Output = None

    def move(self):
        self.target_low.chips.append(min(self.chips))
        self.target_high.chips.append(max(self.chips))
        self.chips = []


@parse_input(lambda x: x.split("\n"))
def solve(inputs, query_comparison=None):
    def parse_target(target):
        type, index = target.split(" ")
        return bots[int(index)] if type == "bot" else outputs[int(index)]

    bots = defaultdict(Bot)
    outputs = defaultdict(Output)
    for instruction in inputs:
        if assign := re.findall(r"value (\d+) .* bot (\d+)", instruction):
            chip, index = list(map(int, assign[0]))
            bots[index].chips.append(chip)
        if handover := re.findall(r"(bot \d+) .* ((?:bot|output) \d+) .* ((?:bot|output) \d+)", instruction):
            source, target_low, target_high = [parse_target(x) for x in handover[0]]
            source.target_low = target_low
            source.target_high = target_high
    while any(len(bot.chips) == 2 for bot in bots.values()):
        for index, bot in bots.items():
            if len(bot.chips) == 2:
                if query_comparison == bot.chips:
                    return index
                bot.move()
    return prod([output.chips[0] for output in outputs.values()])


def part1(inputs, query_comparison):
    return solve(inputs, query_comparison)


def part2(inputs):
    return solve(inputs)


class Tests201610(unittest.TestCase):
    inputs = (
        "value 5 goes to bot 2\n"
        "bot 2 gives low to bot 1 and high to bot 0\n"
        "value 3 goes to bot 1\n"
        "bot 1 gives low to output 1 and high to bot 0\n"
        "bot 0 gives low to output 2 and high to output 0\n"
        "value 2 goes to bot 2"
    )

    def test_part1(self):
        expected = 2
        self.assertEqual(expected, part1(self.inputs, [5, 2]))

    def test_part2(self):
        expected = 30
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs, [61, 17]))
    print("part 2:", part2(inputs))
