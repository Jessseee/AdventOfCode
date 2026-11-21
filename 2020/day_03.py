# Day 03 of Advent of Code 2020
# Toboggan plane trajectory
import unittest

import numpy as np

from aoc.helpers import import_input, parse_input
from aoc.library.display import c


def check_trajectory_for_trees(lines, right, down, print_trajectory=False):
    """
    :param int right: Number of steps to the right
    :param int down: Number of steps down

    :param bool print_trajectory: Print the trajectory to console
    :return: Number of trees encountered on the given trajectory
    """

    x = 0
    y = 0
    tree_count = 0

    for line in lines:
        # for some reason Python doesn't print all the dots, so replace them with underscores
        line = line.replace(".", "_")

        if y != down and print_trajectory:
            print(line)
        else:
            # keep the x position within the width of the given lines
            x = (x + right) % (len(line) - 1)

            if line[x] == "#":
                tree_count += 1
                if print_trajectory:
                    print(f'{line[:x]}{c("X", 31)}{line[x + 1:]}')
            elif print_trajectory:
                print(f"{line[:x]}O{line[x + 1:]}")
            y = 0
        y += 1

    print(f"number of trees in trajectory {right, down}: {c(tree_count, 31)}")
    return tree_count


@parse_input(lambda x: x.splitlines(keepends=True))
def part1(lines):
    return check_trajectory_for_trees(lines, 3, 1)


@parse_input(lambda x: x.splitlines(keepends=True))
def part2(lines):
    return np.prod(
        (
            check_trajectory_for_trees(lines, 1, 1, True),
            check_trajectory_for_trees(lines, 3, 1),
            check_trajectory_for_trees(lines, 5, 1),
            check_trajectory_for_trees(lines, 7, 1),
            check_trajectory_for_trees(lines, 1, 2),
        )
    )


class Tests202003(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "..##.......\n#...#...#..\n.#....#..#.\n..#.#...#.#\n.#...##..#.\n..#.##.....\n.#.#.#....#\n.#........#\n#.##...#...\n#...##....#\n.#..#...#.#\n"
        expected = 0
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
