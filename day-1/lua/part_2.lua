local function read_lines(file)
	local f = io.open(file, "r")
	if f then
		f:close()
	end

	local lines = {}
	for line in io.lines(file) do
		table.insert(lines, line)
	end

	return lines
end

local file = "../data/input.txt"
local lines = read_lines(file)

local starting_position = 50
local zeros = 0

for _, line in pairs(lines) do
	local direction = line:sub(1, 1)
	local rotation = line:sub(2)

	for _ = 1, rotation do
		if direction == "L" then
			starting_position = (starting_position + 1) % 100
		else
			starting_position = (starting_position - 1) % 100
		end

		if starting_position == 0 then
			zeros = zeros + 1
		end
	end
end

print(zeros)
