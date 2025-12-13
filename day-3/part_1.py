with open("input.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

batteries = 0

for line in lines:
    joltage = 0
    for i in range(len(line)):
        for j in range(i + 1, len(line)):
            d = int(line[i] + line[j])
            if d > joltage:
                joltage = d

    batteries += joltage

print(batteries)
