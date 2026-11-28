
board = [" "] * 9

def show():
    print(board[0:3])
    print(board[3:6])
    print(board[6:9])

player = "X"or
        board[6] == board[7] == board[8] != " " or
        board[0] == board[3] == board[6] != " " or
        board[1] == board[4] == board[7] != " " or
        board[2] == board[5] == board[8] != " " or
        board[0] == board[4] == board[8] != " " or
        board[2] == board[4] == board[6] != " "):
        show()
        print("Player", player, "wins!")
        break

    player = "O" if player == "X" else "X"
else:
    show() 
    print("Match Draw!")
