def append_number(display: str, number: int, *args) -> str:
    if display == "0":
        return str(number)

    return display + str(number)


def multiply(display: str, number: int, *args) -> str:

    value = int(display)

    return str(value * number)


def divide(display: str, number: int, *args) -> str:
    value = int(display)

    return str(value // number)


def convert(display: str, number: int, replacement: int, *args) -> str:
    new_display = ""

    for char in display:
        if char == str(number):
            new_display += str(replacement)

        else:
            new_display += char

    return new_display


def octal(display: str, *args) -> str:
    value = int(display)

    factor_2_number = 1

    binary_rep: list[int] = []

    while factor_2_number < value:
        factor_2_number = factor_2_number * 2

    while factor_2_number >= 1:
        if value < factor_2_number:
            binary_rep.append(0)

        else:
            binary_rep.append(1)

            value -= factor_2_number

        factor_2_number /= 2


    binary_rep = list(reversed(binary_rep))

    bin_len = len(binary_rep)

    new_display = ""

    for value in range(0, (bin_len // 3)+1):
        pos = value * 3
        lst = binary_rep[pos:pos+3]

        while len(lst) < 3:
            lst.append(0)

        num = 0

        if lst[0] == 1:
            num += 1

        if lst[1] == 1:
            num += 2

        if lst[2] == 1:
            num += 4

        new_display = str(num) + new_display

    if new_display[0] == "0" and len(new_display) > 1:
        new_display = new_display[1:]

    return new_display


def backspace(display: str, *args) -> str:
    new_display = display[:-1]

    if new_display == "":
        return "0"

    return new_display


BUTTON_ACTION = {}


def append_final_value(all_values, value):
    if value not in all_values:
        all_values.append(value)

    return all_values


def recursive(buttons, all_values, current_value, depth=1):
    for button in buttons:
        action = BUTTON_ACTION[button]

        if action is None:
            all_values = append_final_value(all_values, current_value)

            continue

        if depth > 8:
            return append_final_value(all_values, current_value)

        new_value = action(current_value)

        if int(new_value) > 9999:
            return append_final_value(all_values, current_value)

        recursive(buttons, all_values, new_value, depth+1)

    return all_values

def solution(input: str):
    buttons = input.split(" ")

    buttons.append("None")

    # for first_button in buttons:
    #     action = BUTTON_ACTION[first_button]

    #     print(f"First: {first_button} | {starting_value}")

    #     if action is None:
    #         all_values = append_final_value(all_values, starting_value)

    #         continue

    #     first_value = action(starting_value)

    #     for second_button in buttons:
    #         second_action = BUTTON_ACTION[second_button]

    #         print(f"Second: {second_button} | {first_value}")
            
    #         if second_action is None:
    #             all_values = append_final_value(all_values, first_value)

    #             continue

    #         second_value = second_action(first_value)

    #         for third_button in buttons:
    #             third_action = BUTTON_ACTION[third_button]
            
    #             if third_action is None:
    #                 all_values = append_final_value(all_values, second_value)

    #                 continue

    #             print(f"Third: {third_button} | {second_value}")
                
    #             third_value = third_action(second_value)

    #             append_final_value(all_values, third_value)

    all_values = recursive(buttons, [], "0")

    final = 0

    for val in all_values:
        final += int(val)

    print(final)



def buttons_avail(input: str):
    buttons = input.split(" ")
        
    for button in buttons:
        value = button[1:-1]

        

        if value == "oct":
            BUTTON_ACTION[button] = lambda display: octal(display)

            continue

        try:
            int(value)

            BUTTON_ACTION[button] = lambda display, number=value: append_number(display, number)

            continue

        except:
            # It is not an append action
            pass

        if "*" in value:
            number = int(value[1:])

            BUTTON_ACTION[button] = lambda display, number=number: multiply(display, number)

        elif "/" in value:
            number = int(value[1:])

            BUTTON_ACTION[button] = lambda display, number=number: divide(display, number)

        elif "->" in value:
            numbers = value.split("->")

            BUTTON_ACTION[button] = lambda display, number=int(numbers[0]), replacement=int(numbers[1]): convert(display, number, replacement)

        elif value == "oct":
            BUTTON_ACTION[button] = lambda display: octal(display)

        elif value == "bksp":
            BUTTON_ACTION[button] = lambda display: backspace(display)

    BUTTON_ACTION["None"] = None


if "__main__" == __name__:
    with open("5/input.txt") as f:
        input = f.readline()

    # solution()

    # octal("173")

    # input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    buttons_avail(input)

    solution(input)
