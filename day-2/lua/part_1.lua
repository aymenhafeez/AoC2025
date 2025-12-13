local function read_lines(file)
	local lines = {}
	for line in io.lines(file) do
		table.insert(lines, line)
	end
	return lines
end

local file = "/home/aymen/Documents/projects/AoC2025/day-2/data/test_input.txt"
local lines = read_lines(file)
vim.print(lines)

-- for line in lines do
-- 	line:format()
-- end
