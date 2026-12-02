from pathlib import Path

INPUT_PATH = Path(__file__).parent / 'task_2_input.txt'

with open(INPUT_PATH, 'r') as file:
    a = file.read().strip()

waypaths = ["r", "o", "y", "g", "b", "v"]
steps_taken = 0
start_idx = 0 # start from r

# ONE:

# The starting idx 0, ending idx 6 (0), starting idx 6 (0), ending idx 12 (0)
# once idx 5 reached -> 0, modulo 6 to see if destination has passed the end 
# idx 3 (g) -> idx 2 (y) (2 - 3) = -1, -6 closest multiple of 6 < -1, -1--6 = 5

# TWO:

# find colour with greatest distance, remove the colour from the list, calculate the distance, do again until none left

waypaths_idxs = range(6)
a_idxs = [waypaths.index(l) for l in a]

def get_longest_distance_end_idx_pair(current_idx: int, idxs_available: set[int], waypath_positions: int):
    # find distance between current idx, and all idxs available with modulo waypath positions
    distances = [((potential_end_idx - current_idx) % waypath_positions or waypath_positions, potential_end_idx) for potential_end_idx in idxs_available] 
    # tuples sorted on the first value i.e. distance so max, then take potential end 
    longest_distance_pair = max(distances)
    longest_distance = longest_distance_pair[0]
    end_idx = longest_distance_pair[1]
    return longest_distance, end_idx
    

    
if __name__ == "__main__":
    # FOR ONE:
    # for path in a_idxs:
    #     new_idx = waypaths_idxs[path]
    #     distance = (new_idx - start_idx) % 6 or 6 # rr -> 6 not 0
    #     steps_taken += distance
    #     start_idx = new_idx
    # print(steps_taken)
    # FOR TWO:
    while a_idxs:
        longest_distance, end_idx = get_longest_distance_end_idx_pair(start_idx, set(a_idxs), waypath_positions=6)
        steps_taken+=longest_distance
        a_idxs.remove(end_idx)
        start_idx=end_idx
    print(steps_taken)




