board = [" " for _ in range(9)]


def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(player):
    win_conditions = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for condition in win_conditions:
        a, b, c = condition

        if board[a] == board[b] == board[c] == player:
            return True

    return False


def board_full():
    return " " not in board


current_player = "X"

while True:
    print_board()

    try:
        move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1
    except ValueError:
        print("Please enter a valid number!")
        continue

    if move < 0 or move > 8:
        print("Position must be between 1 and 9!")
        continue

    if board[move] != " ":
        print("That spot is already taken!")
        continue

    board[move] = current_player

    if check_winner(current_player):
        print_board()
        print(f"🎉 Player {current_player} wins!")
        break

    if board_full():
        print_board()
        print("It's a draw!")
        break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"
