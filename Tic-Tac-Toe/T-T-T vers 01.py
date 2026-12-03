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
    
print_board()
