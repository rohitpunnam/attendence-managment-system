import random
board=["-","-","-",
       "-","-","-",
       "-","-","-"]
current_player="X"
winner=None
gamerunning=True

def printboard(board):
    print(board[0] + "|" +board[1]+ "|" +board[2])
    print("-----")
    print(board[3]+ "|" +board[4]+ "|" +board[5])
    print("-----")
    print(board[6]+ "|" +board[7]+ "|" +board[8])

def playerinput(board):
    imp=int(input("enter the number(0-8):"))
    if imp>=0 and imp<=8 and board[imp]=="-":
        board[imp]=current_player
    else:
        print("already occupied")

def check(board):
    global winner
    if board[0]==board[1]==board[2] and board[0]!="-":
        winner=board[0]
        return True
    elif board[3]==board[4]==board[5] and board[3]!="-":
        winner=board[3]
        return True
    elif board[6]==board[7]==board[8] and board[6]!="-":
        winner=board[6]
        return True
    elif board[0]==board[3]==board[6] and board[0]!="-":
        winner=board[0]
        return True
    elif board[1]==board[4]==board[7] and board[1]!="-":
        winner=board[1]
        return True
    elif board[2]==board[5]==board[8] and board[2]!="-":
        winner=board[2]
        return True
    elif board[0]==board[4]==board[8] and board[0]!="-":
        winner=board[0]
        return True
    elif board[2]==board[4]==board[6] and board[2]!="-":
        winner=board[2]
        return True
def checktie(board):
    global gamerunning
    if "-" not in board:
        print("it is a tie")
        gamerunning=False
def switchplayer():
    global current_player
    if current_player=="X":
        current_player="O"
    else:
        current_player="X"
def computer(board):
    while current_player=="o":
        position=random.randint(0,8)
        if board[position]=='-':
            board[position]='o'
            switchplayer()

def checkwin():
    if check(board):
        print(f"the winner is {winner}")
        gamerunning=False

while gamerunning:
    playerinput(board)
    printboard(board)
    checkwin()
    checktie(board)
    switchplayer()
    computer(board)
    checkwin()
    checktie(board)

