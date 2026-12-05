



def solution():
    with open("1/input.txt") as f:
        data = f.readlines()

    mapping = {}
    required_values = {}

    for value in data:
        pruned_value = int(value[:-1])

        if pruned_value in mapping:
            mapping[pruned_value] += 1

        else:
            mapping[pruned_value] = 1

    sorted_vals = {k: v for k, v in sorted(mapping.items(), key=lambda item: item[1], reverse=False)}  # Change reverse to get both answers

    for idx, k in enumerate(sorted_vals):
        if idx == 3:
            break

        required_values[k] = sorted_vals[k]

    answer = 1

    for v in required_values:
        answer = answer * v

    print(answer)


if "__main__" == __name__:
    solution()
