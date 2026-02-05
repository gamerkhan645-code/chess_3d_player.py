import tkinter as tk
from tkinter import messagebox
import chess
import math

# ---------------- AI ENGINE ----------------
PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3,
    chess.BISHOP: 3,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
}

def evaluate_board(board):
    score = 0
    for piece in PIECE_VALUES:
        score += len(board.pieces(piece, chess.WHITE)) * PIECE_VALUES[piece]
        score -= len(board.pieces(piece, chess.BLACK)) * PIECE_VALUES[piece]
    return score

def minimax(board, depth, maximizing):
    if depth == 0 or board.is_game_over():
        return evaluate_board(board)

    if maximizing:
        best = -9999
        for move in board.legal_moves:
            board.push(move)
            best = max(best, minimax(board, depth - 1, False))
            board.pop()
        return best
    else:
        best = 9999
        for move in board.legal_moves:
            board.push(move)
            best = min(best, minimax(board, depth - 1, True))
            board.pop()
        return best

def ai_best_move(board):
    best_move = None
    best_value = 9999

    for move in board.legal_moves:
        board.push(move)
        value = minimax(board, 2, True)
        board.pop()

        if value < best_value:
            best_value = value
            best_move = move

    return best_move

# ---------------- CHESS 3D PLAYER APP ----------------
class Chess3DPlayer:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess 3D Player – AI Powered")

        self.board = chess.Board()
        self.selected_square = None
        self.buttons = {}

        self.create_board()
        self.refresh_board()

    def create_board(self):
        frame = tk.Frame(self.root, bg="#222")
        frame.pack(padx=10, pady=10)

        for row in range(8):
            for col in range(8):
                square = chess.square(col, 7 - row)
                button = tk.Button(
                    frame,
                    width=4,
                    height=2,
                    font=("Arial", 18, "bold"),
                    command=lambda sq=square: self.handle_click(sq)
                )
                button.grid(row=row, column=col)
                self.buttons[square] = button

    def handle_click(self, square):
        if self.selected_square is None:
            piece = self.board.piece_at(square)
            if piece and piece.color == chess.WHITE:
                self.selected_square = square
                self.buttons[square].config(bg="yellow")
        else:
            move_made = False
            for move in self.board.legal_moves:
                if move.from_square == self.selected_square and move.to_square == square:
                    self.board.push(move)
                    move_made = True
                    break

            self.selected_square = None
            self.refresh_board()

            if move_made:
                self.root.after(500, self.ai_turn)

    def ai_turn(self):
        if not self.board.is_game_over():
            move = ai_best_move(self.board)
            self.board.push(move)
            self.refresh_board()

        if self.board.is_game_over():
            messagebox.showinfo("Game Finished", f"Result: {self.board.result()}")

    def refresh_board(self):
        for square, button in self.buttons.items():
            piece = self.board.piece_at(square)
            button.config(text=piece.symbol() if piece else "")

            if (square + square // 8) % 2 == 0:
                button.config(bg="#EEE")
            else:
                button.config(bg="#666")

# ---------------- RUN APPLICATION ----------------
if __name__ == "__main__":
    root = tk.Tk()
    app = Chess3DPlayer(root)
    root.mainloop()
