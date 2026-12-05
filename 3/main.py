def solution(mappings: list[list[str]]):
    square_count = 0

    for col_pos, row in enumerate(mappings[:-1]):
        for pos, col in enumerate(row[:-1]):  # Need not check outerbound for square
            if col != "#":
                continue

            for top_pos, top_corner in enumerate(row[pos+1:]):
                if top_corner != "#":
                    continue

                top_pos_real = top_pos + pos+1

                down_pos = top_pos_real - pos

                try:
                    down_row = mappings[col_pos + down_pos]

                except IndexError:
                    continue

                if down_row[pos+1] != "#":
                    continue

                if down_row[top_pos_real] != "#":
                    continue

                print(f"({pos}, {top_pos_real})({pos+down_pos}, {top_pos_real+down_pos})")

                square_count += 1

    print(square_count)


def mapping(input: list[str]):
    mappings = []
    for row in input:
        mappings.append(list(row)[:-1])

    return mappings


if "__main__" == __name__:
    with open("3/input.txt") as f:
        input = f.readlines()

    maps = mapping(input)
    

    solution(maps)
