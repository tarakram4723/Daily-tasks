
def game():
    current_player = 'X'
    while True:
        print_board()
        move = input(f"Player {current_player}, enter your move (1-9): ")
        if board[int(move) - 1] == ' ':
            board[int(move) - 1] = current_player
            result = check_win()
            if result:
                print_board()
                print("It's a tie!" if result == 'Tie' else f"Player {result} wins!")
                break
            current_player = 'O' if current_player == 'X' else 'X'
        else:
            print("Invalid move, try again.")
game()
board = [' ' for _ in range(9)]
def print_board():
    print("  1   2   3")
    for i in range(3):
        print(f"{i + 1} {board[i*3]} | {board[i*3 + 1]} | {board[i*3 + 2]}")
        if i < 2:
            print(" ---|---|---")
def check_win():
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    for a, b, c in win_conditions:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return 'Tie' if ' ' not in board else None
