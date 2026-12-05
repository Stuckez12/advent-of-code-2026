NUMERICAL_MAPPING = {
    "r": 1,
    "o": 2,
    "y": 3,
    "g": 4,
    "b": 5,
    "v": 6,
}

def solution(steps: str):
    current_position = "r"
    has_moved = 0

    number_of_waypoints = len(NUMERICAL_MAPPING)

    for _, step in enumerate(steps):
        if step == current_position:
            has_moved += number_of_waypoints

            continue

        current_number = NUMERICAL_MAPPING[current_position]
        next_pos_number = NUMERICAL_MAPPING[step]

        moved = next_pos_number - current_number

        if moved < 1:
            moved += number_of_waypoints

        has_moved += moved
        current_position = step

    print(has_moved)

def remapping_instructions(instructions: str) -> str:
    instruction_list = {}

    for _, step in enumerate(instructions):
        if step in instruction_list:
            instruction_list[step] += step

        else:
            instruction_list[step] = step

    final_instructions = instruction_list.pop("r")

    sorted_instructions= {k: v for k, v in sorted(instruction_list.items(), key=lambda item: len(item[1]), reverse=False)}

    for step in sorted_instructions.values():
        final_instructions += step

    return final_instructions


if "__main__" == __name__:
    with open("2/input.txt") as f:
        instructions = f.readline()

    steps = remapping_instructions(instructions)

    solution(instructions)
    solution(steps)
