from copy import deepcopy
from enum import Enum
import re


class InstructionType(Enum):
    EXACT = "EXACT"
    BETWEEN = "BETWEEN"
    OFFSET = "OFFSET"


def solution(input: dict[str, str]):
    formatted_data = {}

    for key, instruction in input.items():
        formatted_data[key] = get_instruction_data(instruction)

    starting_pos = "SHOVEL"

    # print(retrieve_position_of_item(formatted_data, starting_pos))  # Part 1

    new_data = []

    for key, data in formatted_data.items():
        if data["coords"] is None:
            new_data.append(retrieve_position_of_item(formatted_data, key))

    print(new_data)


def retrieve_position_of_item(formatted_data, pointer) -> tuple[int, int]:
    pointer_data = formatted_data[pointer]  # Get metadata for each point

    if pointer_data["coords"] is not None:
        return pointer_data["coords"]

    match pointer_data["type"]:
        case InstructionType.EXACT:
            raise ValueError("EXACT should always have coords. so why does it not here???")

        case InstructionType.BETWEEN:
            required_pointer_from = pointer_data["requires"][0]
            required_pointer_to = pointer_data["requires"][1]

            position_from = retrieve_position_of_item(formatted_data, required_pointer_from)
            position_to = retrieve_position_of_item(formatted_data, required_pointer_to)
            
            formatted_data[required_pointer_from]["coords"] = position_from
            formatted_data[required_pointer_to]["coords"] = position_to

            middle_x = position_from[0] + ((position_to[0] - position_from[0]) // 2)
            middle_y = position_from[1] + ((position_to[1] - position_from[1]) // 2)

            formatted_data[pointer]["coords"] = (middle_x, middle_y)

            return formatted_data[pointer]["coords"]

        case InstructionType.OFFSET:
            try:
                required_pointer = pointer_data["requires"][0] # Should only be one

                # print(required_pointer)

                position = retrieve_position_of_item(formatted_data, required_pointer)
                offset_pos = pointer_data["data"]

                x = position[0] + int(offset_pos["x"])
                y = position[1] + int(offset_pos["y"])

                formatted_data[pointer]["coords"] = (x, y)

                return formatted_data[pointer]["coords"]

            except KeyError:
                print("Key error occurred")
                new_data = deepcopy(pointer_data)

                new_starting_node = new_data['requires'][0]
                new_data['requires'][0] = pointer

                formatted_data[new_starting_node] = new_data
                print(new_starting_node)

                position = retrieve_position_of_item(formatted_data, new_starting_node)
                offset_pos = new_data["data"]

                x = position[0] + int(offset_pos["x"])
                y = position[1] + int(offset_pos["y"])

                formatted_data[pointer]["coords"] = (x, y)

                return formatted_data[pointer]["coords"]


a={'coords': None, 'instruction': 'PT is -285,-460 from TBQ', 'type': 'OFFSET', 'data': {'x': -285, 'y': -460}, 'requires': ['TBQ']}


def get_instruction_data(instruction: str):
    is_exact_pos = re.search("^.*is at.*$", instruction)
    is_between_pos = re.search("^.*is between.*$", instruction)
    is_offset_pos = re.search("^.*from.*$", instruction)

    if is_exact_pos:
        return exact_data(instruction)

    elif is_between_pos:
        return between_data(instruction)

    elif is_offset_pos:
        return offset_data(instruction)

    else:
        raise ValueError(f"Instruction provided unidentifiable. Instruction: '{instruction}'")


TEMPLATE_VALUE_TYPE = str | int | list | tuple[int, int] | dict[str, str | int | None] | InstructionType | None
TEMPLATE_TYPE = dict[str, TEMPLATE_VALUE_TYPE]
TEMPLATE: TEMPLATE_TYPE = {
    "coords": None,
    "instruction": "INSTRUCTIONS HERE",
    "type": InstructionType.EXACT,
    "data": {
        "x": None,
        "y": None,
    },
    "requires": []
}


def exact_data(instruction: str) -> TEMPLATE_TYPE:
    # XXX is at ###,###

    data_bits = instruction.split(" is at ")

    exact_instruction_data = dict(TEMPLATE)

    coords = data_bits[1].split(",")

    formatted_coords = (int(coords[0]), int(coords[1]))

    exact_instruction_data["coords"] = formatted_coords
    exact_instruction_data["instruction"] = instruction
    exact_instruction_data["type"] = InstructionType.EXACT
    exact_instruction_data["requires"] = []

    exact_instruction_data["data"] = {
        "x": int(coords[0]),
        "y": int(coords[1]),
    }

    return exact_instruction_data


def between_data(instruction: str) -> TEMPLATE_TYPE:
    # XXX is between YYY and ZZZ

    data_bits = instruction.split(" is between ")

    exact_instruction_data = dict(TEMPLATE)

    coords = data_bits[1].split(" and ")

    valid = True

    try:
        _ = int(coords[0])
        _ = int(coords[1])

    except:
        valid = False

    exact_instruction_data["requires"] = []

    if valid:
        formatted_coords = (int(coords[0]), int(coords[1]))
        exact_instruction_data["coords"] = formatted_coords

        exact_instruction_data["data"] = {
            "x": int(coords[0]),
            "y": int(coords[1]),
        }

    else:
        exact_instruction_data["data"] = {
            "x": coords[0],
            "y": coords[1],
        }

        req = []

        try:
            exact_instruction_data["data"]["x"] = int(coords[0])

        except:
            req.append(coords[0])

        try:
            exact_instruction_data["data"]["y"] = int(coords[1])

        except:
            req.append(coords[1])

        exact_instruction_data["requires"] = req

    exact_instruction_data["instruction"] = instruction
    exact_instruction_data["type"] = InstructionType.BETWEEN

    return exact_instruction_data


def offset_data(instruction: str) -> TEMPLATE_TYPE:
    # XXX is +###,-### from YYY

    middle_man = instruction.split(" is ")  #No longer needed after next line
    data_bits = middle_man[1].split(" from ")
    coords_instruction = data_bits[0].split(",")

    exact_instruction_data = dict(TEMPLATE)

    exact_instruction_data["coords"] = None
    exact_instruction_data["data"] = {
        "x": int(coords_instruction[0]),
        "y": int(coords_instruction[1]),
    }

    exact_instruction_data["instruction"] = instruction
    exact_instruction_data["type"] = InstructionType.OFFSET
    exact_instruction_data["requires"] = [data_bits[1]]

    return exact_instruction_data


def format_input(input: list[str]) -> dict[str, str]:
    instruction_identifiers: dict[str, str] = {}

    for instruction in input:
        cleaned_instruction = instruction[:-1]
        param = cleaned_instruction.split(" ")[0]
    
        instruction_identifiers[param] = cleaned_instruction

    return instruction_identifiers


if "__main__" == __name__:
    with open("7/input.txt") as f:
        input = f.readlines()

    data = format_input(input)


    solution(data)
