# Day 06 of Advent of Code 2017
# Memory Reallocation
import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


def reallocate_till_known_state(init_state):
    cycles = 0
    cur_state = init_state
    prev_states = []
    while tuple(cur_state) not in prev_states:
        prev_states.append(tuple(cur_state))
        cur_state = reallocate(cur_state)
        cycles += 1
    return cycles, cur_state


def reallocate(init_state):
    overloaded = np.argmax(init_state)
    to_reallocate = init_state[overloaded]

    new_state = init_state.copy()
    new_state[overloaded] = 0
    i = overloaded
    while to_reallocate > 0:
        i = (i + 1) % len(new_state)
        new_state[i] += 1
        to_reallocate -= 1
    return new_state


def parser(inputs):
    return np.array(list(map(int, inputs.split("\t"))))


@parse_input(parser)
def part1(init_state):
    cycles, state = reallocate_till_known_state(init_state)
    return cycles


@parse_input(parser)
def part2(init_state):
    cycles, state = reallocate_till_known_state(init_state)
    cycles, state = reallocate_till_known_state(state)
    return cycles


class Tests201706(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(5, part1("0\t2\t7\t0"))

    def test_part2(self):
        self.assertEqual(4, part2("0\t2\t7\t0"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
