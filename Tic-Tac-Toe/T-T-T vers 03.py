#     |   |      0R
#  ---+---+---
#     |   |      1R
#  ---+---+---
#     |   |      3R
#C  1   2   3

# Initialize an empty 3x3 board
board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]


# Display the board
def print_board():
    print("  0   1   2")
    print("0", board[0][0], "|", board[0][1], "|", board[0][2])
    print("  --+---+--")
    print("1", board[1][0], "|", board[1][1], "|", board[1][2])
    print("  --+---+--")
    print("2", board[2][0], "|", board[2][1], "|", board[2][2])


# Check winner
def check_winner(player):

    # Check rows
    if board[0][0] == player and board[0][1] == player and board[0][2] == player:
        return True
    if board[1][0] == player and board[1][1] == player and board[1][2] == player:
        return True
    if board[2][0] == player and board[2][1] == player and board[2][2] == player:
        return True

    # Check columns
    if board[0][0] == player and board[1][0] == player and board[2][0] == player:
        return True
    if board[0][1] == player and board[1][1] == player and board[2][1] == player:
        return True
    if board[0][2] == player and board[1][2] == player and board[2][2] == player:
        return True

    # Check diagonals
    if board[0][0] == player and board[1][1] == player and board[2][2] == player:
        return True
    if board[0][2] == player and board[1][1] == player and board[2][0] == player:
        return True
    return False


# Check whether board is full
def is_board_full():

    if " " in board[0]:
        return False
    if " " in board[1]:
        return False
    if " " in board[2]:
        return False
    return True


# Main Game
print("=" * 40)
print("       WELCOME TO TIC-TAC-TOE!")
print("=" * 40)

replay = "yes"

while replay == "yes":

    # Reset board for a new game
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    current_player = "X"
    game_active = True

    while game_active:

        print_board()
        print(f"Player {current_player}'s turn.")

        # Input validation
        try:
            row = int(input("Enter row (0, 1, or 2): "))
            col = int(input("Enter column (0, 1, or 2): "))

        except ValueError:
            print("Invalid input! Enter numbers only.\n")
            continue

        # Check input range
        if row not in [0, 1, 2] or col not in [0, 1, 2]:
            print("Out of bounds! Choose between 0 and 2.\n")
            continue

        # Check occupied position
        if board[row][col] != " ":
            print("Position already taken! Try again.\n")
            continue

        # Update board
        board[row][col] = current_player

        # Check winner
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            game_active = False

        # Check draw
        elif is_board_full():
            print_board()
            print("It's a draw!")
            game_active = False

        # Switch player
        else:
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"

    # Game Over
    print("\n" + "=" * 40)
    print("             GAME OVER")
    print("=" * 40)

    # Replay option
    replay = input("\nDo you want to play again? (yes/no): ").lower().strip()

    while replay != "yes" and replay != "no":
        print("Invalid choice!")
        replay = input("Enter yes or no: ").lower().strip()

print("\nThank you for playing Tic-Tac-Toe!")
print("Goodbye!")
