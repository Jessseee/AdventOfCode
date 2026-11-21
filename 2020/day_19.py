# Day 19 of Advent of Code 2020
# Here there be sea monsters
import re
import unittest

from aoc.helpers import import_input, parse_input
from aoc.library.display import c


def parse_rule(rule, rules, found):
    pattern = ""
    if rule[0] in ["a", "b"]:
        return rule[0]
    pattern += "("
    for i, rev in enumerate(rule):
        if rev == "|":
            pattern += "|"
        else:
            if rev in found:
                rev_pattern = found[rev]
            else:
                rev_pattern = parse_rule(rules.get(rev), rules, found)
                found[rev] = rev_pattern
                print(c(f"{rev}\t\t{rules.get(rev)}:\t", 37), rev_pattern)
            pattern += rev_pattern
    pattern += ")"
    return pattern


def apply_rule(rule_regex, messages):
    return sum([re.match(rule_regex, message) is not None for message in messages])


def parser(inputs):
    rules, messages = inputs.split("\n\n")
    rules = {
        index: nums.split(" ") for index, nums in [rule.split(": ") for rule in rules.replace('"', "").split("\n")]
    }
    return rules, messages


@parse_input(parser)
def part1(inputs):
    rules, messages = inputs
    rule_pattern = parse_rule(rules["0"], rules, {})
    rule_regex = re.compile(rule_pattern)
    return apply_rule(rule_regex, messages)


class Tests202019(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = '0: 1\n1: "a"\n\na\nb\na'
        expected = 2
        self.assertEqual(expected, part1(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
