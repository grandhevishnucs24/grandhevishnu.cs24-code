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

def depth_limited(board, remaining, moves, path):
    if board == GOAL:
        return moves, path
    if remaining == 0:
        return None
    for move, child in neighbors(board):
        if child not in path:
            result = depth_limited(child, remaining - 1,
                                   moves + [move], path + [child])
            if result is not None:
                return result
    return None


def iddfs(start, max_depth=31, trace=False):
    """Try increasingly deep searches up to the requested depth."""
    for depth in range(max_depth + 1):
        if trace:
            print("Trying depth", depth)
        result = depth_limited(start, depth, [], [start])
        if result is not None:
            return result
    return None


if __name__ == "__main__":
    show_path("IDDFS", iddfs(START, trace=True))
