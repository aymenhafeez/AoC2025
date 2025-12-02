with open("input.txt") as f:
    lines = f.readlines()

lines = [line.strip() for line in lines]

starting_pos = 50
zeros = 0

for line in lines:
    direction = line[0]
    rotation = int(line[1:])

    for _ in range(rotation):
        if direction == "L":
            starting_pos = (starting_pos + 1) % 100
        else:
            starting_pos = (starting_pos - 1) % 100

        if starting_pos == 0:
            zeros += 1


print(zeros)
