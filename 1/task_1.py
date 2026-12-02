from pathlib import Path
import math

INPUT_PATH = Path(__file__).parent / 'task_1_input.txt'

with open(INPUT_PATH, 'r') as file:
    a = [int(line.strip()) for line in file]


def get_common_vals(numbers: list[int], *, k=3, most_common=True):
    counts: dict[int, int] = {}
    for n in numbers:
        counts[n] = counts.get(n, 0) + 1

    top_k = sorted(counts, key=lambda n: counts[n], reverse=most_common)[:k]
    return top_k

if __name__ == "__main__":
    top_3 = get_common_vals(a)
    bottom_3 = get_common_vals(a, most_common=False)
    print(math.prod(top_3))