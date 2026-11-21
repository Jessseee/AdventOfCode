# Day 12 of Advent of Code 2021
# Passage Pathing

# With our submarine's subterranean subsystems subsisting suboptimally, the only way we're getting out of this
# cave anytime soon is by finding a path yourself. Not just any path - the only way to know if we've found the best
# path is to find all of them! Fortunately, the sensors are still mostly working, and so you build a rough map
# of the remaining caves.

# The map is in the format `start-A` or `A-c` indicating the connections between caverns. There are two types of caves:
# big caves (written in uppercase, like A) and small caves (written in lowercase, like b).

import unittest
from collections import Counter

from aoc.helpers import import_input, parse_input


def find_path(cave, visited, all_paths, visit_one_twice, all_caves):
    visited.append(cave)

    # Return all visited paths on reaching the 'end' cave
    if cave == "end":
        all_paths.append(visited)
        return all_paths

    # For each connection of the current cave continue searching
    for connection in all_caves[cave]:
        # Check if the connected cave is allowed to be visited (again)
        can_visit_twice = (
            visit_one_twice
            and not any([v > 1 for k, v in Counter(visited).items() if k.islower()])
            and connection != "start"
            or connection.isupper()
        )
        if connection not in visited or can_visit_twice:
            all_paths = find_path(connection, visited.copy(), all_paths, visit_one_twice, all_caves)

    # After searching through all the connected caves return the visited paths
    return all_paths


def parser(inputs):
    all_caves = {}

    # Let's create a (reverse) mapping of all the connected caves
    for con in inputs.split("\n"):
        cave, connected = con.split("-")
        if not all_caves.get(cave):
            all_caves[cave] = [connected]
        else:
            all_caves[cave].append(connected)
        if not all_caves.get(connected):
            all_caves[connected] = [cave]
        else:
            all_caves[connected].append(cave)
    return all_caves


@parse_input(parser)
def part1(all_caves):
    return len(find_path("start", [], [], False, all_caves))


@parse_input(parser)
def part2(all_caves):
    return len(find_path("start", [], [], True, all_caves))


class Tests202112(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(10, part1("start-A\nstart-b\nA-c\nA-b\nb-d\nA-end\nb-end"))

    def test_part2(self):
        self.assertEqual(36, part2("start-A\nstart-b\nA-c\nA-b\nb-d\nA-end\nb-end"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
