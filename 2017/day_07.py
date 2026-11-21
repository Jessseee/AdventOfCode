# Day 07 of Advent of Code 2017
# Recursive Circus
import re
import unittest
from dataclasses import dataclass, field
from typing import List

from aoc.helpers import import_input, parse_input


@dataclass
class Node:
    name: str
    weight: int
    children: List["Node"] = field(default_factory=list)
    parent: "Node" = None

    def __repr__(self):
        parent = f"<{self.parent.name}> " if self.parent else ""
        children = f" -> {self.children}" if self.children else ""
        return f"{parent}{self.name}({self.weight}){children}"

    def cumulative_weight(self):
        weight = self.weight
        if self.children:
            weight += sum([child.cumulative_weight() for child in self.children])
        return weight

    def balanced(self):
        if not self.children:
            return True, None
        weights = []
        for child in self.children:
            balanced, correction = child.balanced()
            if balanced:
                weights.append(child.cumulative_weight())
            else:
                return False, correction
        for i in range(len(weights)):
            if weights[i] != weights[0]:
                unbalanced_node = self.children[i]
                return False, (unbalanced_node.name, unbalanced_node.weight - (weights[i] - weights[0]))
        return True, None


class Tree:
    def __init__(self, inputs):
        self.nodes = dict()
        for node in inputs:
            name, weight, _ = node
            self.nodes[name] = Node(name, int(weight))

        for node in inputs:
            parent_name, weight, child_names = node
            if child_names != "":
                for child_name in child_names.split(", "):
                    self.nodes[child_name].parent = self.nodes[parent_name]
                    self.nodes[parent_name].children.append(self.nodes[child_name])

        for node in self.nodes.values():
            if node.parent is None:
                self.base_node = node


def parser(inputs):
    pattern = re.compile(r"(\w+) \((\d+)\)(?: -> (.+))?")
    return Tree(re.findall(pattern, inputs))


@parse_input(parser)
def part1(tree):
    return tree.base_node.name


@parse_input(parser)
def part2(tree):
    return tree.base_node.balanced()


class Tests201707(unittest.TestCase):
    def test_part1(self):
        self.assertEqual("root", part1("root (1) -> leaf\nleaf (2)"))

    def test_part2(self):
        self.assertEqual((True, None), part2("root (1) -> leaf\nleaf (2)"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
