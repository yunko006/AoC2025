from pathlib import Path


def part1(lines):
    # L = faire moins
    # R = faire plus
    # trick quand on fait moins et qu'on tombe sur 0 soit on skip un chiffre soit on compte avec 100
    # quand on fait R: 0=0
    dial_pos = 50
    res = 0
    for rotation in lines:
        # print(rotation)
        if rotation.startswith("R"):
            # faire modulo sur le resultat complet
            dial_pos = (dial_pos + int(rotation[1:])) % 100
            if dial_pos == 0:
                res += 1
        else:
            dial_pos = (dial_pos - int(rotation[1:])) % 100
            if dial_pos == 0:
                res += 1
    print(res)


def part2(lines):
    dial_pos = 50
    print(dial_pos)
    res = 0
    for rotation in lines:
        instruction, distance = rotation[:1], int(rotation[1:])
        # L 14
        if instruction == "R":
            # print((dial_pos + distance) // 100)
            res += (dial_pos + distance) // 100
            # changer la dial pos
            dial_pos = (dial_pos + distance) % 100
            # print(dial_pos)
        else:  # instruction == "L"
            prev = dial_pos
            new_pos = dial_pos - distance
            res += (dial_pos // 100) - (new_pos // 100)
            if prev == 0 and new_pos < 0:
                res -= 1
            dial_pos = new_pos % 100
    print(res)


if __name__ == "__main__":
    lines = Path("inputs/day1.txt").read_text().rstrip().split("\n")

    # print(lines)
    # sol_part1 = part1(lines)
    # sol_part1

    sol_part2 = part2(lines)
    sol_part2

    password = 0
    start_num = 50
    with open("inputs/day1.txt") as input:
        position = start_num
        for line in input:
            direction = line[0]
            number = int(line[1:])

            if direction == "R":
                position = position + number
                if position >= 100:
                    password += position // 100
            else:
                prev = position
                position = position - number
                if position <= 0:
                    password += position // -100 + 1
                    if prev == 0:
                        password -= 1

            position = position % 100

    print(password)
