# Day 6 of Advent of Code 2015
# Probably a Fire Hazard

import re

import numpy as np

from aoc.helpers import import_input, parse_input


def parser(inputs):
    instructions = []
    for instruction in inputs.split("\n"):
        state, start, end = re.findall(r".*(toggle|on|off).*( [0-9]+,[0-9]+).*( [0-9]+,[0-9]+)", instruction)[0]
        instructions.append([state, tuple(map(int, start.split(","))), tuple(map(int, end.split(",")))])
    return instructions


@parse_input(parser)
def part1(inputs):
    lights = np.zeros((1000, 1000), dtype=int)
    for instruction in inputs:
        state, start, end = instruction
        if state == "off":
            lights[start[0]:end[0] + 1, start[1]:end[1] + 1] = 0
        if state == "on":
            lights[start[0]:end[0] + 1, start[1]:end[1] + 1] = 1
        if state == "toggle":
            to_toggle = lights[start[0]:end[0] + 1, start[1]:end[1] + 1].copy()
            for (x, y), v in np.ndenumerate(to_toggle):
                to_toggle[x, y] = not v
            lights[start[0]:end[0] + 1, start[1]:end[1] + 1] = to_toggle
    return sum(sum(lights))


@parse_input(parser)
def part2(inputs):
    lights = np.zeros((1000, 1000), dtype=int)
    for instruction in inputs:
        state, start, end = instruction
        area = lights[start[0]:end[0] + 1, start[1]:end[1] + 1]
        states = {"off": -1, "on": 1, "toggle": 2}
        lights[start[0]:end[0] + 1, start[1]:end[1] + 1] += states[state]
        lights[start[0]:end[0] + 1, start[1]:end[1] + 1] = (area > 0) * area
    return sum(sum(lights))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
