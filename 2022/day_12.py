# Day 12 of Advent of Code 2022
# Hill Climbing Algorithm

# Trying to find a decent signal for our communication device we are in search of the highest point in the local area.
# We ask the device for a heightmap, and it shows us a grid of lowercase letters. Where 'a' is the lowest elevation and
# 'z' is the highest point. It also marks our current location as 'S' and the point with the best signal as 'E'. Our job
# is to find the shortest route to our destination. However, we do not want to take out our climbing gear, so we can
# only go to places with an elevation of at most one higher than our current elevation. Although a quick path up is nice
# this area might also make a great hiking trail, so we will also want to find the shortest path from any starting point
# with the lowest elevation.

import string
import unittest

import matplotlib.pyplot as plt
import numpy as np

from aoc.helpers import import_input, parse_input


def parse_height_map(heightmap):
    start = target = None
    new_heightmap = np.zeros(heightmap.shape, int)
    for (x, y), height in np.ndenumerate(heightmap):
        if height == "S":
            start, height = (x, y), "a"
        elif height == "E":
            target, height = (x, y), "z"
        new_heightmap[x, y] = string.ascii_lowercase.index(height)
    return (
        new_heightmap,
        start,
        target,
    )


def find_path(heightmap, start, targets, check):
    x_max, y_max = (heightmap.shape[0] - 1, heightmap.shape[1] - 1)
    linked_nodes = {}
    visited = [start]
    to_visit = [start]
    while to_visit:
        current = to_visit.pop(0)
        if current in targets:
            return linked_nodes, current
        neighbours = [
            (max(current[0] - 1, 0), current[1]),
            (min(current[0] + 1, x_max), current[1]),
            (current[0], max(current[1] - 1, 0)),
            (current[0], min(current[1] + 1, y_max)),
        ]
        for neighbour in neighbours:
            if neighbour in visited or check(heightmap[current], heightmap[neighbour]):
                continue
            visited.append(neighbour)
            linked_nodes[neighbour] = current
            to_visit.append(neighbour)


def reconstruct_path(linked_nodes, destination):
    current = destination
    path_len = 0
    path = []
    while prev := linked_nodes.get(current):
        path.append(current)
        current = prev
        path_len += 1
    return path_len


def plot_map(heightmap):
    plt.matshow(heightmap)
    plt.set_cmap("hot")
    plt.colorbar()
    plt.axis("off")
    plt.show()


def parser(inputs):
    heightmap = np.array(list(map(list, inputs.split("\n"))))
    return parse_height_map(heightmap)


@parse_input(parser)
def part1(inputs):
    heightmap, start, target = inputs
    linked_nodes, destination = find_path(heightmap, start, [target], lambda a, b: b > a + 1)
    return reconstruct_path(linked_nodes, destination)


@parse_input(parser)
def part2(inputs):
    heightmap, start, target = inputs
    lowest_points = {i for i, height in np.ndenumerate(heightmap) if height == 0}
    linked_nodes, destination = find_path(heightmap, target, lowest_points, lambda a, b: b + 1 < a)
    return reconstruct_path(linked_nodes, destination)


class Tests202212(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(31, part1("Sabqponm\nabcryxxl\naccszExk\nacctuvwj\nabdefghi"))

    def test_part2(self):
        self.assertEqual(29, part2("Sabqponm\nabcryxxl\naccszExk\nacctuvwj\nabdefghi"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
