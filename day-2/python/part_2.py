from pathlib import Path

DATADIR = Path("/home/aymen/Documents/projects/AoC2025/day-2/data/")
INPUT = DATADIR / "input.txt"

with open(INPUT, "r") as f:
    lines = f.readlines()

split_lines = lines[0].split(",")
id_list = [line.strip().split("-") for line in split_lines]

invalid_id: list[int] = []

for first, second in id_list:
    for id in range(int(first), int(second) + 1):
        for pattern_len in range(1, len(str(id)) // 2 + 1):
            if len(str(id)) % pattern_len == 0:
                pattern = str(id)[:pattern_len]
                if pattern * (len(str(id)) // pattern_len) == str(id):
                    invalid_id.append(id)
                    break

print(sum(invalid_id))
