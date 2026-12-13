from typing import cast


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

                if down_row[pos] != "#":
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


def solution_2(mappings: list[list[str]]):
    col_length = len(mappings)
    row_length = len(mappings[0])
    f = 0
    p = 0
    e = 0

    a = 0

    count = 0

    for y_pos, row in enumerate(mappings[:-1]):
        for x_pos, col in enumerate(row[:-1]):  # Need not check outerbound for square
            
            # if a >= 1:
            #     continue

            # a += 1

            len_x_pos = row_length - x_pos - 1
            len_y_pos = row_length - y_pos - 1

            len_pos = min(len_x_pos, len_y_pos)  # TODO: Somehow change this into a for loop that checks for all positional rotational squares from coordinates



            actual_len_x_pos = x_pos + len_pos

            top_x_list = []
            bottom_x_list = []
            left_y_list = []
            right_y_list = []

            e += 1

            # print(f"X:Y --- {x_pos}:{y_pos}")

            try:
                # print("1")
                top_x_list = row[x_pos:actual_len_x_pos]
                # print("2")
                bottom_x_list = mappings[y_pos+len_pos][x_pos+1:actual_len_x_pos+1]

                # print("3")
                right_y_list = [mappings[get_y_pos+y_pos][actual_len_x_pos] for get_y_pos in range(0, len_pos)]

                # print("4")
                # for len_y_pos in range(0, len_x_pos):
                #     print(f"{len_y_pos-actual_len_x_pos} --- {actual_len_x_pos}")

                left_y_list = [mappings[get_y_pos+y_pos+1][x_pos] for get_y_pos in range(0, len_pos)]

                # print("5")

            except Exception as err:
                # print(err)
                continue

            
            # print(f"X:Y --- {x_pos}:{y_pos}")

            
            bottom_x_list = list(reversed(bottom_x_list))
            left_y_list = list(reversed(left_y_list))

            # print("")
            # print(f"len_pos: {len_pos}")
            # print(f"X - {x_pos}")
            # print(top_x_list)
            # print(bottom_x_list)
            # print(f"Y - {y_pos}")
            # print(right_y_list)
            # print(left_y_list)

            # print(f"TX: {len(top_x_list)} | BX: {len(bottom_x_list)} | TY: {len(right_y_list)} | BY: {len(left_y_list)}")


            p+= 1
            if len(top_x_list) == len(bottom_x_list) == len(right_y_list) == len(left_y_list):
                pass

            else:
                f+= 1
                # print(f"TX: {len(top_x_list)} | BX: {len(bottom_x_list)} | RY: {len(right_y_list)} | LY: {len(left_y_list)}")


            # Calculating the squares that exist

            list_len = len(top_x_list)

            x = 0

            for pos in range(list_len):
                tx = top_x_list[pos]
                bx = bottom_x_list[pos]
                ly = left_y_list[pos]
                ry = right_y_list[pos]

                if tx != "#":
                    continue

                if tx == bx == ly == ry:
                    count += 1
                    x += 1

            if x > 0:
                print(f"X:Y --- {x_pos}:{y_pos} --- Added: {x}")

    # print(f"Exist: {e}")
    # print(f"Processed: {p}")
    # print(f"Failed: {f}")


    print(f"Squares Rotated Included Counted: {count}")
        


if "__main__" == __name__:
    with open("3/test.txt") as f:
        input = f.readlines()

    maps = mapping(input)
    
    solution_2(maps)








# x_pos = 0
# y_pos = 5
# row_length = 5

# len_x_pos = 6

# actual_len_x_pos = 6

# top_x_list = []
# bottom_x_list = []
# left_y_list = []
# right_y_list = []


# try:

#     top_x_list = row[0:6]

#     bottom_x_list = mappings[6][1:7]

#     right_y_list = [mappings[get_y_pos+5][6] for get_y_pos in range(0, 6)]

#     left_y_list = [mappings[len_y_pos+6][0] for len_y_pos in range(0, 6)]

# except Exception as err:
#     # print(err)
#     continue