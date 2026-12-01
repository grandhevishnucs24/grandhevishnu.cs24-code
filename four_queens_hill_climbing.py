import random


def conflicts(board):
    """Count attacking pairs. board[column] gives that queen's row."""
    return sum(board[i] == board[j] or abs(board[i] - board[j]) == j - i
               for i in range(len(board)) for j in range(i + 1, len(board)))


def show_board(board):
    for row in range(len(board)):
        print(" ".join("Q" if position == row else "." for position in board))

def hill_climb(restarts=100, seed=7):
    rng = random.Random(seed)
    for attempt in range(1, restarts + 1):
        board = [rng.randrange(4) for _ in range(4)]
        score = conflicts(board)
        while score:
            best_board, best_score = board, score
            for col in range(4):
                for row in range(4):
                    candidate = board.copy()
                    candidate[col] = row
                    candidate_score = conflicts(candidate)
                    if candidate_score < best_score:
                        best_board, best_score = candidate, candidate_score
            if best_score == score:
                break  # Local minimum or plateau. Restart.
            board, score = best_board, best_score
        if score == 0:
            return board, attempt
    return None, restarts


if __name__ == "__main__":
    solution, attempts = hill_climb()
    print("Hill climbing attempts:", attempts)
    if solution is None:
        print("No solution found.")
    else:
        show_board(solution)
        print("Attacking pairs:", conflicts(solution))
