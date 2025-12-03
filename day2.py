from pathlib import Path


def invalid_id(range_id):
    pass


def part1(lines):
    res = 0
    for ranges in lines:
        r1 = ranges.index("-")
        start_range = ranges[:r1]
        end_range = ranges[r1 + 1 :]

        x = range(int(start_range), int(end_range) + 1)
        for n in x:
            # print(type(n))
            t = len(str(n))
            h = str(n)
            if h[: t // 2] == h[t // 2 :]:
                res += n

    print(res)


def part2(lines):
    pass


if __name__ == "__main__":
    lines = Path("inputs/day2.txt").read_text().rstrip().replace("\n", "").split(",")

    print(lines)

    solp1 = part1(lines)
    solp1
