from collections import Counter
from utils import read_input_file

steps = list(read_input_file("day_2/input.txt"))

total_distance = 0
current_position = "r"
pattern = ["r", "o", "y", "g", "b", "v"]


def get_distance(start, end):
    idx_start = pattern.index(start)
    idx_end = pattern.index(end)
    if idx_start < idx_end:
        return idx_end - idx_start
    elif idx_start == idx_end:
        return len(pattern)
    else:
        return len(pattern) - idx_start + idx_end


for step in steps:
    distance = get_distance(current_position, step)
    current_position = step
    total_distance += distance

print(f"Total Distance: {total_distance}")


count = dict(Counter(steps))
max_distance = 6
inter_step_sum = 0
current_position = "r"

while current_position != pattern[-1]:
    pattern = pattern[1:] + pattern[:1]

inv_pattern = pattern[::-1]

for step in inv_pattern:
    if count.get(step, 0) > 0:
        max_distance += inter_step_sum + (count.get(step, 0) - 1) * 6
        inter_step_sum = 5
    else:
        inter_step_sum -= 1

print(f"Max Distance: {max_distance}")
