def solution():
    with open("2/input.txt") as f:
        steps = f.readline()

    current_position = "r"
    has_moved = 0

    numerical_mapping = {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    }

    number_of_waypoints = len(numerical_mapping)

    for i, v in enumerate(steps):
        step = v

        print(f"Step: {step}")

        if step == current_position:
            has_moved += number_of_waypoints
            print(f"Moved: {number_of_waypoints}")

            continue

        current_number = numerical_mapping[current_position]
        next_pos_number = numerical_mapping[step]

        moved = next_pos_number - current_number

        if moved < 1:
            moved += number_of_waypoints

        has_moved += moved

        current_position = step

    print(has_moved)


if "__main__" == __name__:
    solution()
