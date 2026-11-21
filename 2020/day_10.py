# Day 10 of Advent of Code 2020
# Matching adapters
import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: list(map(int, x.split("\n"))))
def part1(adapters):
    def compare_joltage(index=0, diffs={}):
        if index + 1 < len(adapters):
            diff = adapters[index + 1] - adapters[index]
            if diff in diffs:
                diffs[diff] += 1
            else:
                diffs[diff] = 1
            compare_joltage(index + 1)
        return diffs[1] * diffs[3]

    adapters.sort()
    adapters.insert(0, 0)
    adapters.append(max(adapters) + 3)
    return compare_joltage()


class Tests202010(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(35, part1("16\n10\n15\n5\n1\n11\n7\n19\n6\n12\n4"))

    def test_repeated_calls(self):
        inputs = "16\n10\n15\n5\n1\n11\n7\n19\n6\n12\n4"
        self.assertEqual(35, part1(inputs))
        self.assertEqual(35, part1(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
