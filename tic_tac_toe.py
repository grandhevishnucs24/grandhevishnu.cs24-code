"""Play terminal tic-tac-toe as X against a minimax computer."""
WIN_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
             (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]


def winner(board):
    for a, b, c in WIN_LINES:
        if board[a] == board[b] == board[c] != " ":
            return board[a]
    return None


def minimax(board, player):
    won = winner(board)
    if won:
        return 1 if won == "O" else -1
    scores = []
    other = "X" if player == "O" else "O"
    for index, cell in enumerate(board):
        if cell == " ":
            board[index] = player
            scores.append(minimax(board, other))
            board[index] = " "
    if not scores:
        return 0
    return max(scores) if player == "O" else min(scores)


def computer_move(board):
    best_score = -2
    best_index = None
    for index, cell in enumerate(board):
        if cell == " ":
            board[index] = "O"
            score = minimax(board, "X")
            board[index] = " "
            if score > best_score:
                best_score, best_index = score, index
    return best_index


def show_board(board):
    cells = [cell if cell != " " else str(i + 1) for i, cell in enumerate(board)]
    for row in range(0, 9, 3):
        print(" | ".join(cells[row:row + 3]))


def play(choose_move):
    board = [" "] * 9
    show_board(board)
    while not winner(board) and " " in board:
        try:
            move = int(choose_move("Your move (1-9): "))
        except ValueError:
            print("Enter a number from 1 to 9.")
            continue
        except EOFError:
            print("Game ended.")
            return
        if not 1 <= move <= 9 or board[move - 1] != " ":
            print("Choose an available square.")
            continue
        board[move - 1] = "X"
        if not winner(board) and " " in board:
            index = computer_move(board)
            board[index] = "O"
            print(f"Computer chose {index + 1}")
        show_board(board)
    won = winner(board)
    print(f"{won} wins!" if won else "Draw!")


if __name__ == "__main__":
    import sys

    if "--demo" in sys.argv:
        moves = iter([1, 2, 7, 6, 9])

        def demo_move(prompt):
            move = next(moves)
            print(f"{prompt}{move}")
            return move

        play(demo_move)
    else:
        play(input)
