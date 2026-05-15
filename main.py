from tkinter import *
from tkinter import messagebox

P1 = "X"
P2 = "O"
count = 0
win = False
current_player = P1
buttons = []
board = [[" " for s in range(3)] for _ in range(3)]

def how_to_play():
    messagebox.showinfo("Rules", "Players take turns putting their marks in empty squares. The first player to get 3 of her marks in a row (up, down, across, or diagonally) is the winner. When all 9 squares are full, the game is over. If no player has 3 marks in a row, the game ends in a tie.")

def clear_board():
    global win, count, board
    for button in buttons:
        button['text'] = " "
    messagebox.showinfo("TicTacToe", "Board cleared sucessfully!")
    win = False
    board = [[" " for s in range(3)] for _ in range(3)]
    count = 0

def draw():
    global count, win
    if win == False and count == 9:
        count = 0
        messagebox.showinfo("TicTacToe", "That's a draw!")
        clear_board()

def player_switch():
    global current_player, P1, P2, count
    if current_player == P2:
        current_player = P1
        count += 1
    elif current_player == P1:
        current_player = P2
        count += 1
    if count == 9:
        draw()


def box_events(button, rx, cl):
    global current_player, P1, P2, count, board
    if button['text'] == " ":
        player_switch()
        button['text'] = current_player
    else:
        messagebox.showerror("TicTacToe", "Sorry, you can't place here!")
    if board[rx][cl] == " ":
        board[rx][cl] = current_player
        print(*board, sep="\n")
    else:
        print("You already placed something here!.")
    win_combos()
    win_check()
    print(f"Column: {cl}, Row: {rx}")

def win_combos():
    global board, win, P1, P2
    if (board[0][0] == "X" and board[1][0] == "X" and board[2][0] == "X" and win == False) or (board[0][0] == "O" and board[1][0] == "O" and board[2][0] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[0][1] == "X" and board[1][1] == "X" and board[2][1] == "X" and win == False) or (board[0][1] == "O" and board[1][1] == "O" and board[2][1] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[0][2] == "X" and board[1][2] == "X" and board[2][2] == "X" and win == False) or (board[0][2] == "O" and board[1][2] == "O" and board[2][2] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[0][0] == "X" and board[0][1] == "X" and board[0][2] == "X" and win == False) or (board[0][0] == "O" and board[0][1] == "O" and board[0][2] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[1][0] == "X" and board[1][1] == "X" and board[1][2] == "X" and win == False) or (board[1][0] == "O" and board[1][1] == "O" and board[1][2] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[2][0] == "X" and board[2][1] == "X" and board[2][2] == "X" and win == False) or (board[2][0] == "O" and board[2][1] == "O" and board[2][2] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[0][0] == "X" and board[1][1] == "X" and board[2][2] == "X" and win == False) or (board[0][0] == "O" and board[1][1] == "O" and board[2][2] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
    elif (board[0][2] == "X" and board[1][1] == "X" and board[2][0] == "X" and win == False) or (board[0][2] == "O" and board[1][1] == "O" and board[2][0] == "O" and win == False):
        winner = "Player 2" if current_player == P1 else "Player 1"
        messagebox.showinfo("TicTacToe", f"{winner} Wins! ")
        win = True
def win_check():
    global win
    if win == True:
        clear_board()

root = Tk()
root.title("TicTacToe")
root.geometry("480x480")
root.resizable(False, False)
root.config(bg='white')
frame_t = Frame(root, bg='white', width=500, height=500)
frame_l = Frame(root, bg='white')

for r in range(3):
    for x in range(3):
        def return_command(button, rx, cl):
            return lambda: box_events(button, rx, cl)
        B = Button(frame_t, text=' ', width=10, height=5, font=("Helvetica", 13))
        B.config(command=return_command(B, r, x))
        B.grid(column=r, row=x)
        buttons.append(B)

Reset_B = Button(root, font=("Helvetica", 10), text='Clear Board', height=2, command=clear_board)
Reset_B.pack(side='bottom')
How_to = Button(root, font=("Helvetica", 10), text='How to play', height=2, command=how_to_play)
How_to.pack(side='top')
frame_t.pack(expand='yes')


root.mainloop()