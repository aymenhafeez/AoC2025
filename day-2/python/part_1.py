from pathlib import Path

DATADIR = Path("/home/aymen/Documents/projects/AoC2025/day-2/data/")
INPUT = DATADIR / "input.txt"

with open(INPUT, "r") as f:
    lines = f.readlines()

split_lines = lines[0].split(",")
id_list = [line.strip().split("-") for line in split_lines]

invalid_id: list[int] = []

for first, last in id_list:
    for id in range(int(first), int(last) + 1):
        if (
            len(str(id)) % 2 == 0
            and str(id)[len(str(id)) // 2 :] == str(id)[: len(str(id)) // 2]
        ):
            invalid_id.append(int(id))

print(sum(invalid_id))
