#     |   |      0R
#  ---+---+---
#     |   |      1R
#  ---+---+---
#     |   |      3R
#C  1   2   3

# Initialize an empty 3x3 board using a list of lists
board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
    ]

def print_board():
    print("  0   1   2")
    print("0", board[0][0], "|", board[0][1], "|", board[0][2])
    print("  --+---+--")
    print("1", board[1][0], "|", board[1][1], "|", board[1][2])
    print("  --+---+--")
    print("2", board[2][0], "|", board[2][1], "|", board[2][2])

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

def is_board_full():
    if " " in board[0]:
        return False
    if " " in board[1]:
        return False
    if " " in board[2]:
        return False
    return True
    
# Main Game Loop
current_player = "X"
game_active = True

print("=" * 40)
print("      WELCOME TO TIC-TAC-TOE!      ")
print("=" * 40)

while game_active:
    print_board()
    print(f"Player {current_player}'s turn.")
    
    # User input for row and column positions with basic error handling
    try:
        row = int(input("Enter row (0, 1, or 2): "))
        col = int(input("Enter column (0, 1, or 2): "))
    except ValueError:
        print("Invalid input! Please enter numbers only (0, 1, or 2).\n")
        continue

    # Validate the move
    if row not in [0, 1, 2] or col not in [0, 1, 2]:
        print("Out of bounds! Choose rows and columns between 0 and 2.\n")
        continue
        
    if board[row][col] != " ":
        print("That spot is already taken! Choose an empty space.\n")
        continue

    # Dynamic board update after every move
    board[row][col] = current_player

    # Check for a win
    if check_winner(current_player):
        print_board()
        print(f"🎉 Player {current_player} wins! Congratulations! 🎉")
        game_active = False
    elif is_board_full():
        print_board()
        print("It's a draw! Well played both.")
        game_active = False
    else:
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"
