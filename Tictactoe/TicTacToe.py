from random import randrange

board = [
        ["1","2","3"],
        ["4","X","6"],
        ["7","8","9"]
    ]

def display_board():
    print("+","---------","+","---------","+","---------","+", sep = "")
    for row in range (3):
        print("|         "* 3,"|", sep = "")
        for col in range(3):
            print("|    " + str(board[row][col]) + "    ", end = "")
        print("|")
        print("|         "* 3,"|", sep = "")
        print("+","---------","+","---------","+","---------","+", sep = "")

def enter_move():
    while True:
        move = int(input("Enter your move(1-9) :"))
        move = move -1
        if move < 0 or move > 8 :
            print("Invalid move")
            continue
            
        row = move // 3
        col = move % 3
        
        if (board[row][col]) ==  "X" or (board[row][col]) == "O":
            print("Already Occupied")
            continue
        else:
            board[row][col] = "O"
            break
    
def computer_move():
    while True:
        cmove = randrange(9)
        
        row = cmove // 3
        col = cmove % 3
    
        if (board[row][col]) ==  "X" or (board[row][col]) == "O":
            continue
        else:
            board[row][col] = "X"
            break
            
def victory(sign):
    for row in range(3):
        if board[row][0] == sign and board[row][1] == sign and board[row][2] == sign:         
            return True
    for col in range(3):
        if board[0][col] == sign and board[1][col] == sign and board[2][col] == sign:
            return True
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign :
        return True
    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True
    return False

display_board()
while True:
    enter_move()
    display_board()

    if victory("O"):
        print("You Won")
        break
        
    if all(cell == "X" or cell == "O" for row in board for cell in row):
        print("The match was Tie")
        break
        
    computer_move()
    display_board()

    if victory("X"):
        print("Computer Won")
        break

    if all(cell == "X" or cell == "O" for row in board for cell in row):
        print("The match was Tie")
        break
