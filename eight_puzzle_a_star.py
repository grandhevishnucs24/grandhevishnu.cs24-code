from heapq import heappop, heappush

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 5, 0, 6, 4, 7, 8)


def neighbors(board):
    """Generate boards reached by moving the blank one square."""
    blank = board.index(0)
    row, col = divmod(blank, 3)
    for move, dr, dc in [("Down", 1, 0), ("Left", 0, -1),
                         ("Up", -1, 0), ("Right", 0, 1)]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            other = r * 3 + c
            child = list(board)
            child[blank], child[other] = child[other], child[blank]
            yield move, tuple(child)


def show_path(name, result):
    if result is None:
        print(f"{name}: no solution found")
        return
    moves, boards = result
    print(f"{name}: {len(moves)} moves")
    for step, board in enumerate(boards):
        print(f"  {moves[step - 1] if step else 'Start'}: {board}")

def manhattan(board):
    distance = 0
    for index, tile in enumerate(board):
        if tile:
            row, col = divmod(index, 3)
            target_row, target_col = divmod(tile - 1, 3)
            distance += abs(row - target_row) + abs(col - target_col)
    return distance


def a_star(start):
    frontier = [(manhattan(start), 0, start, [], [start])]
    best_cost = {start: 0}
    while frontier:
        _, cost, board, moves, path = heappop(frontier)
        if cost != best_cost[board]:
            continue
        if board == GOAL:
            return moves, path
        new_cost = cost + 1
        for move, child in neighbors(board):
            if child not in best_cost or new_cost < best_cost[child]:
                best_cost[child] = new_cost
                heappush(frontier, (new_cost + manhattan(child), new_cost,
                                    child, moves + [move], path + [child]))
    return None


if __name__ == "__main__":
    print("Initial Manhattan distance:", manhattan(START))
    show_path("A*", a_star(START))
