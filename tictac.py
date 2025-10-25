import math

def print_board(b):
    print(f"{b[0]}|{b[1]}|{b[2]}\n{b[3]}|{b[4]}|{b[5]}\n{b[6]}|{b[7]}|{b[8]}\n")

def winner(b):
    wins = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b_,c in wins:
        if b[a] == b[b_] == b[c] and b[a] != " ":
            return b[a]
    if " " not in b:
        return "DRAW"
    return None

def minimax(b, is_maximizing):
    w = winner(b)
    if w == "O": return 1
    if w == "X": return -1
    if w == "DRAW": return 0

    if is_maximizing:
        best = -math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                best = max(best, minimax(b, False))
                b[i] = " "
        return best
    else:
        best = math.inf
        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                best = min(best, minimax(b, True))
                b[i] = " "
        return best
    




def best_move(b):
    best_val = -math.inf
    move = None
    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            val = minimax(b, False)
            b[i] = " "
            if val > best_val:
                best_val = val
                move = i
    return move

def ai_turn(board):
    ai = best_move(board)
    if ai is None:
        print("AI: no moves available.")
        return board
    board[ai] = "O"
    print_board(board)
    return board


# --- main game ---
board = [" "] * 9
print_board(board)

while True:
    #CONTRINCANTE
    #Checar tablero 9 posiciones
    #cord x y sector 
    
    Fila11 = [33,66,1]
    Fila12 = [33,66,2]
    Fila13 = [33,66,3]

    Fila21 = [33,66,4]
    Fila22 = [33,66,5]
    Fila23 = [33,66,6]

    Fila31 = [33,66,7]
    Fila32 = [33,66,8]
    Fila33 = [33,66,9]

    #checar cada uno 
    #evaulua si el senor deteca ficha del contrincante
    #checar sector  fila33[2] = 8
    #move = 8 
    

    #botton ejecutta 
    #revisar tablero
    #y realiza respuesta de jugada



    move = int(input("Enter your move (0–8):"))

    #si el moviemnto esta en una posicion diferemnte de vacio 
    if board[move] != " ":
        print("Invalid move.")
        continue
    board[move] = "X"
    #checks if there the current position is a winning one
    if winner(board): 
        break


    #NOSOTROS
    # AI
    board = ai_turn(board)

  
    #checks if there the current position is a winning one
    if winner(board): 
        break
    #revisar tablero

print_board(board)
print("Winner:", winner(board))
