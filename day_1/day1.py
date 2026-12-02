from collections import Counter
from math import prod
from utils import read_input_file

ids = read_input_file("day_1/input.txt").splitlines()

count = Counter(ids)
most_common_ids = count.most_common(3)

most_common_ids_mult = prod([int(id_count[0]) for id_count in most_common_ids])

print(f"Most Common IDs: {most_common_ids}")
print(f"Day 1 Part 1 Result: {most_common_ids_mult}")

least_common_ids = count.most_common()[:-4:-1]
print(f"Least Common IDs: {least_common_ids}")
least_common_ids_mult = prod(
    [int(id_count[0]) for id_count in least_common_ids]
)
print(f"Day 1 Part 2 Result: {least_common_ids_mult}")
