from helper import get_input


def count_ids(count_input: list[str]) -> dict[int, int]:
    result = dict()
    for line in count_input:
        if int(line.strip()) not in result:
            result[int(line.strip())] = 1
        else:
            result[int(line.strip())] += 1
    return result

def sort_descending(sort_input: dict[int, int]) -> list[tuple[int, int]]:
    ids = sorted(sort_input.items(), key=lambda x: x[1], reverse=True)
    return ids

def main(main_input: str):
    ids = count_ids(main_input.splitlines())
    ids = sort_descending(ids)

    part_one = ids[:3][0][0] * ids[:3][1][0] * ids[:3][2][0]
    print("Result part one:", part_one)

    part_two = ids[-3:][0][0] * ids[-3:][1][0] * ids[-3:][2][0]
    print("Result part two:", part_two)

if __name__ == "__main__":
    text_input = get_input(day=1)
    main(text_input)
