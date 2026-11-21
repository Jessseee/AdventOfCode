# Day 06 of Advent of Code 2020
# Check customs declaration forms
import unittest

from aoc.helpers import import_input, parse_input


def count_group_unique_answers(group):
    """
    :param group: Group of customs forms
    :return: Number of unique answers filled in by group
    """
    group = group.replace("\n", "")
    return len(set(group))


def count_group_matching_answers(group):
    """
    :param group: Group of customs forms
    :return: Number of matching answers given on all forms in group
    """
    forms = group.split("\n")
    matching_answers = set(forms[0])
    for form in forms:
        matching_answers = matching_answers.intersection(set(form))
    return len(matching_answers)


@parse_input(lambda x: x.split("\n\n"))
def part1(groups):
    return sum(map(count_group_unique_answers, groups))


@parse_input(lambda x: x.split("\n\n"))
def part2(groups):
    return sum(map(count_group_matching_answers, groups))


class Tests202006(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(11, part1("abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb"))

    def test_part2(self):
        self.assertEqual(6, part2("abc\n\na\nb\nc\n\nab\nac\n\na\na\na\na\n\nb"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
