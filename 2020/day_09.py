# Day 09 of Advent of Code 2020
# Cracking the XMAS cypher
import itertools as itr
import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: list(map(int, x.split("\n"))))
def solve(sequence, preamble_len=25):
    def compare_to_preamble(index):
        preamble = sequence[index - preamble_len : index]
        for number, other in itr.combinations(preamble, 2):
            if number + other == sequence[index]:
                return compare_to_preamble(index + 1)
        return sequence[index]

    def find_weakness(invalid_number):
        for number in sequence:
            contiguous_set = []
            for other in sequence[number:]:
                contiguous_set.append(other)
                sum_set = sum(contiguous_set)
                if sum_set > invalid_number:
                    break
                elif sum_set == invalid_number:
                    return min(contiguous_set) + max(contiguous_set)

    invalid_nr = compare_to_preamble(preamble_len)
    weak_nr = find_weakness(invalid_nr)
    return invalid_nr, weak_nr


def part1(inputs, preamble_len=25):
    return solve(inputs, preamble_len)[0]


def part2(inputs, preamble_len=25):
    return solve(inputs, preamble_len)[1]


class Tests202009(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "1\n2\n3\n4\n5\n6\n7\n8\n9\n10\n11\n12\n13\n14\n15\n16\n17\n18\n19\n20\n21\n22\n23\n24\n25\n100"
        expected = (100, 25)
        self.assertEqual(expected, solve(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
