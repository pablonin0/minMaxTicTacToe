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
    

def print_score_board(scores):
    print("\nMove scores for O:")
    print(f"{scores[0]} | {scores[1]} | {scores[2]}")
    print("--+---+--")
    print(f"{scores[3]} | {scores[4]} | {scores[5]}")
    print("--+---+--")
    print(f"{scores[6]} | {scores[7]} | {scores[8]}\n")

def best_move(b):
    best_val = -math.inf
    move = None
    scores = [" "] * 9  # NEW: store minimax scores

    for i in range(9):
        if b[i] == " ":
            b[i] = "O"
            val = minimax(b, False)
            b[i] = " "
            scores[i] = val  # NEW: save score for display
            if val > best_val:
                best_val = val
                move = i

    print_board(b)
    print_score_board(scores)
    print(f"Best move = {move} with score {best_val}\n")
    return move

# --- main game ---
board = [" "] * 9
print_board(board)

while True:
    # CONTRINCANTE

    move = int(input("Enter your move (0–8): "))
    if board[move] != " ":
        print("Invalid move.")
        continue
    board[move] = "X"

    #checks if there the current position is a winning one
    if winner(board): break


    #NOSOTROS
    # AI
    ai = best_move(board)
    
    #Actualiza la posicion de juego 
    board[ai] = "O"
    print(f"AI plays {ai}")
    
    #checks if there the current position is a winning one
    if winner(board): break

print_board(board)
print("Winner:", winner(board))
