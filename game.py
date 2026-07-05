def checkBoard(xState,yState):
    def value(i):
        if (xState[i]) == 1 :return 'X'
        if (yState[i] )== 1 :return 'O'
        return str(i)
    print(f"{value(0)} | {value(1)} | {value(2)} ")
    print(f"{value(3)} | {value(4)} | {value(5)} ")
    print(f"{value(6)} | {value(7)} | {value(8)} ")

def winningCombinations(xState,yState):
    combinations = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[2,4,6],[0,4,8]]
    for win in combinations:
        if sum(xState[i] for i in win ) == 3 : return 1
        if sum(yState[i] for i in win ) == 3 : return 0
    return -1 

xState = [0]*9
yState = [0]*9

print("Welcome To the Game , Tic Tac Toe ..... ")
turn = 1  
while True:
    checkBoard(xState,yState)
    if(turn == 1):
        print("X's Turn ")
        value = int(input("Enter The value :  "))
        xState[value] = 1
    if(turn == 0):
        print("O's Turn ")
        value = int(input("Enter The value :  "))
        yState[value] = 1
    cwk = winningCombinations(xState,yState)
    if(cwk != -1):
        checkBoard(xState,yState)
        print (f"{ 'X wins ' if cwk == 1  else 'O wins' } The match" )
        break 
    turn = 1 - turn 



    
