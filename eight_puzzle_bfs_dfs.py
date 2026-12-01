from collections import deque

GOAL = (1, 2, 3, 4, 5, 6, 7, 8, 0)
START = (1, 2, 3, 4, 5, 6, 0, 7, 8)


def neighbors(board):
    """Generate boards reached by moving the blank one square."""
    blank = board.index(0)
    row, col = divmod(blank, 3)
    for move, dr, dc in [("Right", 0, 1), ("Down", 1, 0),
                         ("Left", 0, -1), ("Up", -1, 0)]:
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

def search(start, depth_first=False):
    frontier = deque([(start, [], [start])])
    seen = {start}
    while frontier:
        board, moves, path = frontier.pop() if depth_first else frontier.popleft()
        if board == GOAL:
            return moves, path
        successors = list(neighbors(board))
        if depth_first:
            successors.reverse()
        for move, child in successors:
            if child not in seen:
                seen.add(child)
                frontier.append((child, moves + [move], path + [child]))
    return None


if __name__ == "__main__":
    show_path("BFS", search(START))
    show_path("DFS", search(START, depth_first=True))
