import sys
from typing import Literal, cast


def solution(data: dict):
    mapped_numbers: dict[int, list[int]] = data["map"]
    numbered_connections: dict[int, int] = data["conn"]

    # Get corner
    corner_number = 0

    for key, value in numbered_connections.items():
        if value == 2:
            corner_number = key

    # Calculate grid size

    grid = flood_fill(mapped_numbers, numbered_connections, corner_number, wh_orientation='normal')

    # Grid mapped out completely

    middle_x = round(len(grid) / 2)
    middle_y = round(len(grid[0]) / 2)

    print(grid[middle_x][middle_y])  # Part 1


def solution_2(data: dict):
    mapped_numbers: dict[int, list[int]] = data["map"]
    numbered_connections: dict[int, int] = data["conn"]

    corners = []

    for key, value in numbered_connections.items():
        if value == 2:
            corners.append(key)

    assert len(corners) == 4, "You no longer have a square"

    orientation_mappings = {
        1: (47,30),
        2: (29,59),
        3: (56,35),
    }

    for corner in corners:
        for orientation in ["normal", "flipped"]:
            grid = flood_fill(mapped_numbers, numbered_connections, corner, wh_orientation=orientation)

            this_orientation_failed = False

            for x, row in enumerate(grid):
                for y, node in enumerate(row):
                    if node != 1:
                        continue

                    # Main stuff here
                    real_x, real_y = orientation_mappings[1]

                    diff_x = real_x - x
                    diff_y = real_y - y

                    try:
                        x2, y2 = orientation_mappings[2]

                        if grid[x2-diff_x][y2-diff_y] != 2:
                            this_orientation_failed = True

                            break

                        x3, y3 = orientation_mappings[3]

                        if grid[x3-diff_x][y3-diff_y] != 3:
                            this_orientation_failed = True

                            break

                        # Valid orientation found from input
                        for xx, row in enumerate(grid):
                            for yy, node in enumerate(row):
                                if node != 2026:
                                    continue

                                print(f"Coords for light 2026: {xx},{yy}")

                                sys.exit(0)

                    except IndexError:
                        this_orientation_failed = True
                        
                        break

                if this_orientation_failed:
                    break


def flood_fill(mapped_numbers: dict[int, list[int]], numbered_connections: dict[int, int], corner_number: int, wh_orientation: str) -> list[list[int]]:
    has_got_lists = True

    width_list = []
    height_list = []

    match wh_orientation:
        case "normal":
            width_list = grid_size_calc_length(mapped_numbers, numbered_connections, corner_number, 0)
            height_list = grid_size_calc_length(mapped_numbers, numbered_connections, corner_number, 1)

        case "flipped":
            width_list = grid_size_calc_length(mapped_numbers, numbered_connections, corner_number, 1)
            height_list = grid_size_calc_length(mapped_numbers, numbered_connections, corner_number, 0)

        case _:
            has_got_lists = False
    
    if not has_got_lists:
        raise ValueError("Invalid wh_orientation text")

    # Prepare grid
    grid = [[0 for _ in range(len(width_list))] for _ in range(len(height_list))]
    grid[0] = width_list

    for i, _ in enumerate(grid):
        grid[i][0] = height_list[i]

    # flood fill algo time
    solved_numbers = list(set(width_list + height_list))
    unsolved_coords_to_check = [(1,1)]

    while len(unsolved_coords_to_check) > 0:
        x_coord, y_coord = unsolved_coords_to_check.pop(0)

        x_node = grid[x_coord - 1][y_coord]
        y_node = grid[x_coord][y_coord - 1]

        unsolved_node_found = find_unsolved_node_with_specified_connections(mapped_numbers, solved_numbers, x_node, y_node)

        if unsolved_node_found != 0:
            grid[x_coord][y_coord] = unsolved_node_found
            unsolved_coords_to_check = add_new_coords(unsolved_coords_to_check, grid, x_coord, y_coord)

        solved_numbers.append(unsolved_node_found)

    return grid


def add_new_coords(unsolved_coords_to_check: list[tuple[int,int]], grid: list[list[int]], x: int, y: int):
    try:  # X pos
        _ = grid[x+1][y]
        unsolved_coords_to_check.append((x+1,y))

    except IndexError:
        pass
    
    try:  # y pos
        _ = grid[x][y+1]
        unsolved_coords_to_check.append((x,y+1))

    except IndexError:
        pass

    return unsolved_coords_to_check


def find_unsolved_node_with_specified_connections(mapped_numbers: dict[int, list[int]], solved_numbers: list[int], connection_1: int, connection_2: int):
    nodes_found = []

    for key, value in mapped_numbers.items():
        if connection_1 in value and connection_2 in value:
            nodes_found.append(key)

    for node in nodes_found:
        if node not in solved_numbers:
            return node

    return 0


def grid_size_calc_length(mapped_numbers: dict[int, list[int]], numbered_connections: dict[int, int], corner: int, direction: int = 0) -> list[int]:
    assert numbered_connections[corner] == 2, f"Corner provided was not a corner. It had {numbered_connections[corner]} connections, expected 2"

    prev_selected_edge = corner
    selected_node_edge = mapped_numbers[corner][direction]

    ordered_connected_numbers = [prev_selected_edge, selected_node_edge]

    while numbered_connections[selected_node_edge] > 2:
        connected_nodes = mapped_numbers[selected_node_edge]

        new_node = 0

        for node in connected_nodes:
            if prev_selected_edge == node:
                continue

            if numbered_connections[node] < 4:
                new_node = node

                break

        if new_node == 0:
            raise IndexError("Could not find new edge node from current node")

        prev_selected_edge = selected_node_edge
        selected_node_edge = new_node

        ordered_connected_numbers.append(selected_node_edge)

    return ordered_connected_numbers


def append_number_to_map(mapped_numbers: dict[int, list[int]], numbered_connections: dict[int, int], target: int, additional_number: int) -> tuple[dict[int, list[int]], dict[int, int]]:
    if target == additional_number:
        return mapped_numbers, numbered_connections

    current_map: list[int] = mapped_numbers.get(target, [])

    current_map.append(additional_number)
    conn_num = numbered_connections.get(target, 0)

    # Update Mapping Record
    numbered_connections[target] = min(conn_num + 1, 4)
    mapped_numbers[target] = current_map

    return mapped_numbers, numbered_connections


def format_input(input: list[str]):
    mapped_numbers = {}  # All numbers each number is connected to
    numbered_connections = {}  # How many connections per number

    for connection in input:
        numbers = connection[:-1].split(",")

        initial_conn = numbers[0].split("-")

        targeted_number = initial_conn[0]

        connecting_numbers = [initial_conn[1]] + numbers[1:]


        for connecting_num in connecting_numbers:
            mapped_numbers, numbered_connections = append_number_to_map(mapped_numbers, numbered_connections, int(targeted_number), int(connecting_num))
            mapped_numbers, numbered_connections = append_number_to_map(mapped_numbers, numbered_connections, int(connecting_num), int(targeted_number))

    return {"map": mapped_numbers, "conn": numbered_connections}


if "__main__" == __name__:
    with open("6/input.txt") as f:
        input = f.readlines()

    data = format_input(input)

    # solution(data)

    solution_2(data)
