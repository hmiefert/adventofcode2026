from helper import get_input


def calculate_distance(start: str, program: str):
    pattern = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"

    current_wp = None
    next_wp = None

    result = 0

    for i in range(len(program)):
        if i == 0:
            current_wp = start
        else:
            current_wp = program[i-1]
        next_wp = program[i]

        current_idx = None
        next_idx = None
        for j in range(len(pattern)):
            if pattern[j] == current_wp and not current_idx:
                current_idx = j
            elif pattern[j] == next_wp and current_idx:
                next_idx = j
                break
        if not next_idx or not current_idx:
            raise ValueError("Index not found")

        result += next_idx - current_idx
    return result

def calculate_longest_distance(start: str, program: str):
    pattern = "rvbgyo"

    new_program = ""
    for i in range(len(pattern)):
        for j in range(len(program)):
            if pattern[i] == program[j]:
                new_program += program[j]

    return calculate_distance(start, new_program)

if __name__ == "__main__":
    start = "r"
    program = get_input(day=2)

    print("Result part one:", calculate_distance(start, program.strip()))

    print("Result part two:", calculate_longest_distance(start, program.strip()))