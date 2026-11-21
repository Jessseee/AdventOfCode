# Day 12 of Advent of Code 2017
# Digital Plumber
import unittest

from aoc.helpers import import_input, parse_input


class Network:
    def __init__(self, connections):
        self.nodes = {}
        for connection in connections:
            source, target = connection.split(" <-> ")
            self.nodes[int(source)] = list(map(int, target.split(", ")))

    def find_groups(self):
        nodes = self.nodes.copy()
        groups = []
        while len(nodes.keys()) > 0:
            node = list(nodes.keys())[0]
            group = self.find_group(node)
            groups.append(group)
            nodes = {k: v for k, v in nodes.items() if k not in group}
        return groups

    def find_group(self, id, group=None):
        group = group or []
        for node in self.nodes[id]:
            if node in group:
                continue
            group.append(node)
            self.find_group(node, group)
        return group


@parse_input(lambda x: Network(x.split("\n")))
def part1(network):
    return len(network.find_group(0))


@parse_input(lambda x: Network(x.split("\n")))
def part2(network):
    return len(network.find_groups())


class Tests201712(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(6, part1("0 <-> 2\n1 <-> 1\n2 <-> 0, 3, 4\n3 <-> 2, 4\n4 <-> 2, 3, 6\n5 <-> 6\n6 <-> 4, 5"))

    def test_part2(self):
        self.assertEqual(2, part2("0 <-> 0\n1 <-> 1"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
