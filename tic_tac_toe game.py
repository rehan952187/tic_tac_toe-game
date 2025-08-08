import tkinter as tk
from tkinter import messagebox

# Create window
root = tk.Tk()
root.title("Tic Tac Toe - 2 Player")
current_player = "X"

# Initialize board
board = [["" for _ in range(3)] for _ in range(3)]
buttons = [[None for _ in range(3)] for _ in range(3)]

def check_winner():
    for row in board:
        if row.count(row[0]) == 3 and row[0] != "":
            return True

    for col in range(3):
        if (board[0][col] == board[1][col] == board[2][col]) and board[0][col] != "":
            return True

    if (board[0][0] == board[1][1] == board[2][2]) and board[0][0] != "":
        return True
    if (board[0][2] == board[1][1] == board[2][0]) and board[0][2] != "":
        return True

    return False

def is_draw():
    for row in board:
        if "" in row:
            return False
    return True

def button_click(row, col):
    global current_player
    if board[row][col] == "":
        board[row][col] = current_player
        buttons[row][col].config(text=current_player, state="disabled")
        
        if check_winner():
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            disable_buttons()
        elif is_draw():
            messagebox.showinfo("Game Over", "It's a Draw!")
        else:
            current_player = "O" if current_player == "X" else "X"

def disable_buttons():
    for row in buttons:
        for btn in row:
            btn.config(state="disabled")

def restart_game():
    global current_player
    current_player = "X"
    for i in range(3):
        for j in range(3):
            board[i][j] = ""
            buttons[i][j].config(text="", state="normal")

# GUI Buttons
for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(root, text="", font=("Arial", 24), width=5, height=2,
                                  command=lambda row=i, col=j: button_click(row, col))
        buttons[i][j].grid(row=i, column=j)

# Restart Button
restart_button = tk.Button(root, text="Restart", font=("Arial", 14), command=restart_game)
restart_button.grid(row=3, column=0, columnspan=3, pady=10)

# Run the game
root.mainloop()
