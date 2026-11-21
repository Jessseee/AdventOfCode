# Day 18 of Advent of Code 2020
# Weird maths
import unittest

import regex

from aoc.helpers import import_input, parse_input


def solve_exp_with_parens(exp, solve_exp):
    solved_blocks = {}
    print(exp, "\n")
    blocks = regex.findall(r"\((?:[^()]++|(?0))++\)", exp)
    for i, block in enumerate(blocks):
        if "(" in block[1:-1]:
            solved_blocks[block] = solve_exp_with_parens(block[1:-1], solve_exp)
        else:
            solved_blocks[block] = solve_exp(block[1:-1])
        print()
    for block, solution in solved_blocks.items():
        exp = exp.replace(block, solution)
    return solve_exp(exp)


def solve_exp_ltr(exp):
    prev_result = regex.findall(r"\d+", exp)[0]
    for opr in regex.findall(r" [*+] \d+", exp):
        opr = prev_result + opr
        prev_result = str(eval(opr))
    return prev_result


def solve_exp_addition_first(exp):
    print(exp)
    if "*" not in exp or "+" not in exp:
        print(eval(exp))
        return str(eval(exp))

    opr = regex.search(r"(\d+ \+ \d+)", exp)
    result = str(eval(opr.group()))
    exp = replace_chrs(opr.span(), result, exp)

    return solve_exp_addition_first(exp)


def replace_chrs(span, char, string):
    return string[: span[0]] + char + string[span[1] :]


@parse_input(lambda x: x.split("\n"))
def solve(inputs, solve_exp):
    results = []
    for expression in inputs:
        results.append(solve_exp_with_parens(expression, solve_exp))
    return sum(list(map(int, results)))


def part1(inputs):
    return solve(inputs, solve_exp_ltr)


def part2(inputs):
    return solve(inputs, solve_exp_addition_first)


class Tests202018(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(71, part1("1 + 2 * 3 + 4 * 5 + 6"))

    def test_part2(self):
        self.assertEqual(231, part2("1 + 2 * 3 + 4 * 5 + 6"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
