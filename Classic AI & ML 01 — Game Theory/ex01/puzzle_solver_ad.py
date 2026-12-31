import random
import copy
from collections import deque
import sys


result = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]
numbers = []
puzzle_list = []

if len(sys.argv) == 1:
    numbers = [0,1,2,3,4,5,6,7,8]
    random.shuffle(numbers)

elif len(sys.argv) == 10:
    try:
        for value in sys.argv[1:]:
            numbers.append(int(value))

        if sorted(numbers) != [0,1,2,3,4,5,6,7,8]:
            print("Error: Invalid puzzle numbers.")
            sys.exit(1)

    except ValueError:
        print("Error: Input must be integers.")
        sys.exit(1)

else:
    print("Error: Enter exactly 9 numbers.")
    sys.exit(1)

for i in range(3):
    puzzle_list.append(numbers[:3])
    del numbers[:3]

def find_zero(puzzle_list) -> tuple[int, int] | None:
    for i in range(len(puzzle_list)):
        for t in range(len(puzzle_list[i])):
            if puzzle_list[i][t] == 0 :
                return i, t
    else :
        print("There is no zero here.")
        return None


def possible_moves(i: int, t: int) -> list[tuple[int, int]]:
    moves = []  
    if i > 0 :
        moves.append((i-1,t))
    if i < 2 :
        moves.append((i+1,t))
    if t < 2 :
        moves.append((i,t+1))
    if t > 0 :
        moves.append((i,t-1))
    return moves


def swap_zero(puzzle_list: list[list[int]], i, t, new_i, new_t) -> list[list[int]]:
    copy_list = copy.deepcopy(puzzle_list)
    copy_list[i][t], copy_list[new_i][new_t] = copy_list[new_i][new_t], copy_list[i][t]
    return copy_list
 
def generate_states(puzzle_list):
    all_move = []
    i, t = find_zero(puzzle_list)
    all_possible_moves=possible_moves(i, t)

    for a, b in all_possible_moves:
        move=swap_zero(puzzle_list, i, t, a, b)
        all_move.append(move)

    return all_move

def state_key(board):
        all_row= []
        for i in range(len(board)):
            row = tuple(board[i])
            all_row.append(row)
        state =tuple(all_row)
        return state 



def dfs(puzzle_list):
    numbers = []

    for row in puzzle_list:
        for num in row:
            if num != 0:
                numbers.append(num)

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    if inversions % 2 != 0:
        return None

    stack = []
    visited = {}

    best_count = 32
    best_path = None

    stack.append((puzzle_list, 0, [puzzle_list]))
    visited[state_key(puzzle_list)] = 0

    while stack:
        node, count, path = stack.pop()

        if count >= best_count:
            continue

        if count > visited[state_key(node)]:
            continue

        if node == result:
            print(f"Solving in {count} moves")

            best_count = count
            best_path = path

            continue

        states = generate_states(node)

        for state in states:
            key = state_key(state)
            new_count = count + 1

            if new_count >= best_count:
                continue

            if key not in visited or new_count < visited[key]:
                stack.append(
                    (state, new_count, path + [state])
                )
                visited[key] = new_count

    if best_path is not None:
        return result, best_count, best_path

    return None

def print_puzzle(board):
    for row in board:
        print(*row)


print("Initial state of the puzzle:")
print_puzzle(puzzle_list)

print("Solving the puzzle...")

solution = dfs(puzzle_list)

if solution is None:
    print("Puzzle is unsolvable")

else:
    node, count, path = solution

    print(f"Shortest path found: {count} moves")

    for i in range(1, len(path)):
        print(f"Step {i}:")
        print_puzzle(path[i])
    







