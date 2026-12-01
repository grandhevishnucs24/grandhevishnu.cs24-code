from math import exp
import random


def conflicts(board):
    """Count attacking pairs. board[column] gives that queen's row."""
    return sum(board[i] == board[j] or abs(board[i] - board[j]) == j - i
               for i in range(len(board)) for j in range(i + 1, len(board)))


def show_board(board):
    for row in range(len(board)):
        print(" ".join("Q" if position == row else "." for position in board))

def anneal(seed=7, restarts=20, steps=5000):
    rng = random.Random(seed)
    for attempt in range(1, restarts + 1):
        board = list(range(8))
        rng.shuffle(board)
        score = conflicts(board)
        for step in range(steps + 1):
            if score == 0:
                return board, attempt, step
            if step == steps:
                break
            temperature = max(0.05, 4 * 0.997 ** step)
            i, j = rng.sample(range(8), 2)
            candidate = board.copy()
            candidate[i], candidate[j] = candidate[j], candidate[i]
            new_score = conflicts(candidate)
            delta = new_score - score
            if delta <= 0 or rng.random() < exp(-delta / temperature):
                board, score = candidate, new_score
    return None, restarts, steps


if __name__ == "__main__":
    solution, attempts, steps = anneal()
    print(f"Simulated annealing: attempt {attempts}, step {steps}")
    if solution is None:
        print("No solution found.")
    else:
        show_board(solution)
        print("Attacking pairs:", conflicts(solution))
