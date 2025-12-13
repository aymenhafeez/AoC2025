with open("input.txt", "r") as f:
    lines = [line.strip() for line in f.readlines()]

batteries = 0

for line in lines:
    joltage = ""
    start = 0
    for k in range(12):
        allowed_range = 12 - k
        end = len(line) - allowed_range
        max_digit = line[start]
        max_position = start

        for i in range(start, end + 1):
            if line[i] > max_digit:
                max_digit = line[i]
                max_position = i

        joltage += max_digit
        start = max_position + 1

    batteries += int(joltage)

print(batteries)
