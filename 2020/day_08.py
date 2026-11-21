# Day 08 of Advent of Code 2020
# GameBoy troubles
import unittest

from aoc.helpers import import_input, parse_input
from aoc.library.display import c


@parse_input(lambda x: x.split("\n"))
def part2(instructions):
    def rewrite_instruction(index, instruction, new_instruction, acc, visited):
        """
        :param index: The instruction to be rewritten
        :param instruction: The list of instructions
        :param new_instruction: The instruction to rewrite to
        :param acc: The current accumulator value
        :param visited: The current list of visited instructions
        :return: The rewritten instruction to be executed
        """
        print(c(f"\t{instruction[0]} -> {new_instruction}", 31))
        instructions[index] = f"{new_instruction} {instruction[1]}"
        return execute_instruction(index, acc, visited[:-1], True)

    def execute_instruction(index=0, acc=0, visited=[], changed=False):
        """
        :param index: The current instruction's index
        :param acc: The current accumulator value
        :param visited: The current list of visited instructions
        :param changed: If a instruction has been rewritten
        :return: The next instruction to be executed or if the instructions have been terminated
        """
        # If instruction is empty the program has terminated successfully
        if not instructions[index]:
            print(c("Terminated successfully!", 32))
            return True

        # If instruction is already visited it will end in an infinite loop
        if index not in visited:
            visited.append(index)
        else:
            print(c("\tInfinite loop!\n", 31))
            return False

        instruction = instructions[index].split(" ")

        if changed:
            print(c(f"\t{index}:   \t{instruction}   \t{acc}", 37))
        else:
            print(c(f"{index}:   \t{instruction}   \t{acc}", 38))

        if instruction[0] == "acc":
            return execute_instruction(index + 1, acc + int(instruction[1]), visited, changed)
        elif instruction[0] == "nop":
            if not changed and rewrite_instruction(index, instruction, "jmp", acc, visited):
                return
            return execute_instruction(index + 1, acc, visited, changed)
        elif instruction[0] == "jmp":
            if not changed and rewrite_instruction(index, instruction, "nop", acc, visited):
                return
            return execute_instruction(index + int(instruction[1]), acc, visited, changed)

    return execute_instruction()


class Tests202008(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = ""
        expected = True
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 2:", part2(inputs))
