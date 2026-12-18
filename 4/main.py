import math


INSTRUCTIONS = ["r","o","y","g","b","v"]


def required_instructions(instructions: str) -> int:
    total_instructions = len(instructions)

    for instruction_len in range(1, total_instructions+1):
        instruction_list = list(instructions[:instruction_len])
        instruction_iter = math.ceil(total_instructions / instruction_len)
            
        failed = False

        for iter in range(instruction_iter):
            instruction_pos = iter * instruction_len

            instruction_part = list(instructions[instruction_pos:instruction_pos+instruction_len])

            for pos in range(len(instruction_part)):
                instruction_list_char = instruction_list[pos]
                instruction_current_char = instruction_part[pos]

                if instruction_list_char != instruction_current_char and "?" not in [instruction_list_char, instruction_current_char]:
                    failed = True

                    break

                elif instruction_list_char != instruction_current_char and "?" in [instruction_list_char, instruction_current_char]:
                    if instruction_list_char == "?" and instruction_current_char != "?":
                        instruction_list[pos] = instruction_current_char

            if failed:
                break

        if failed:
            continue

        return instruction_len

    raise ValueError(f"no length of instructions valid: {instructions}")


def solution(input: list[str]):
    count = 0

    for instructions in input:

        count += required_instructions(instructions[:-1])

    print(count)


def solution_2(input: list[str]):
    total_instructions = ""

    for instructions in input:
        total_instructions += instructions[:-1]

    print(required_instructions(total_instructions))


if "__main__" == __name__:
    with open("4/input.txt") as f:
        input = f.readlines()

    solution(input)
    solution_2(input)

