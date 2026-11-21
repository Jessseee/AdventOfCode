# Day 08 of Advent of Code 2017
# I Heard You Like Registers
import operator
import unittest
from collections import defaultdict

from aoc.helpers import import_input, parse_input

ops = {
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
    "inc": operator.add,
    "dec": operator.sub,
}


class Operator:
    def __init__(self, register, operator, value):
        self.register = register
        self.operator = ops[operator]
        self.value = int(value)


class Action(Operator):
    def __call__(self, memory):
        memory[self.register] = self.operator(memory[self.register], self.value)
        return memory


class Condition(Operator):
    def __call__(self, memory):
        return self.operator(memory[self.register], self.value)


class Instruction:
    def __init__(self, instruction, memory):
        action, condition = instruction.split("if")
        self.action = Action(*action.strip().split(" "))
        self.condition = Condition(*condition.strip().split(" "))
        self.memory = memory

    def execute(self):
        if self.condition(self.memory):
            self.memory = self.action(self.memory)


@parse_input(lambda x: x.split("\n"))
def solve(inputs):
    memory = defaultdict(lambda: 0)
    highest = 0
    for line in inputs:
        Instruction(line, memory).execute()
        highest = max(highest, max(memory.values()))
    return max(memory.values()), highest


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests201708(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(1, part1("b inc 5 if a > 1\na inc 1 if b < 5\nc dec -10 if a >= 1\nc inc -20 if c == 10"))

    def test_part2(self):
        self.assertEqual(10, part2("b inc 5 if a > 1\na inc 1 if b < 5\nc dec -10 if a >= 1\nc inc -20 if c == 10"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
