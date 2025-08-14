#!/usr/bin/env python3
"""
Simple Tic‑Tac‑Toe game with an AI opponent powered by the minimax algorithm.

This script implements a minimal yet functional Tic‑Tac‑Toe game that can be
played on the command line. A human player competes against an AI agent that
chooses optimal moves using the classic minimax algorithm.  The AI searches
the game tree to compute the best possible outcome, assuming the human plays
rationally.  It does not rely on any external libraries beyond the Python
standard library, making it easy to run in virtually any environment.

Usage:

    $ python3 tictactoe_agent.py

Follow the on‑screen prompts to make your move by entering a number from
1–9 corresponding to the board positions:

     1 | 2 | 3
    ---+---+---
     4 | 5 | 6
    ---+---+---
     7 | 8 | 9

The computer will respond with its move until a winner is determined or the
board fills resulting in a draw.  Feel free to adapt or extend this code
for more sophisticated agents or different games.
"""

from __future__ import annotations
import math
from typing import List, Optional


class TicTacToe:
    """Represents a Tic‑Tac‑Toe game with methods for gameplay and AI moves."""

    def __init__(self) -> None:
        # The board is represented as a list of nine strings.  Each element is
        # either 'X', 'O', or a single space indicating an empty position.
        self.board: List[str] = [' '] * 9
        # Human is always 'X' and the AI plays 'O'.  Feel free to swap these.
        self.human: str = 'X'
        self.ai: str = 'O'

    def display(self) -> None:
        """Prints the current state of the board to the console."""
        def row(start: int) -> str:
            return f" {self.board[start]} | {self.board[start + 1]} | {self.board[start + 2]} "

        separator = "---+---+---"
        print(row(0))
        print(separator)
        print(row(3))
        print(separator)
        print(row(6))

    def make_move(self, position: int, player: str) -> bool:
        """
        Attempt to place a player's marker at the given board position.

        :param position: A zero‑based index into the board list (0–8).
        :param player: A single character ('X' or 'O') representing the player.
        :returns: True if the move was made, False if the position was invalid.
        """
        if 0 <= position < 9 and self.board[position] == ' ':
            self.board[position] = player
            return True
        return False

    def is_winner(self, board: List[str], player: str) -> bool:
        """
        Check whether the specified player has won on the provided board.

        :param board: A list of nine strings representing the board state.
        :param player: The player symbol to check ('X' or 'O').
        :returns: True if the player has three in a row; otherwise False.
        """
        winning_combinations = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
            (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
            (0, 4, 8), (2, 4, 6)             # diagonals
        ]
        return any(
            board[a] == board[b] == board[c] == player
            for a, b, c in winning_combinations
        )

    def get_empty_positions(self, board: List[str]) -> List[int]:
        """Return a list of indices that are not yet occupied on the board."""
        return [i for i, v in enumerate(board) if v == ' ']

    def minimax(self, board: List[str], depth: int, is_maximizing: bool) -> int:
        """
        Recursively evaluate the board using the minimax algorithm.

        The algorithm assigns a positive score for winning positions for the AI,
        negative for human wins, and zero for draws.  It explores possible
        moves to a terminal state and chooses the move that maximizes the AI's
        advantage assuming optimal play by both sides.

        :param board: The current board configuration.
        :param depth: The current depth in the game tree.
        :param is_maximizing: True if evaluating from the AI's perspective.
        :returns: An integer score representing the utility of the position.
        """
        # Check for a terminal state: someone has won or it's a draw
        if self.is_winner(board, self.ai):
            return 10 - depth  # prefer faster wins
        if self.is_winner(board, self.human):
            return depth - 10  # prefer slower losses
        if not self.get_empty_positions(board):
            return 0  # draw

        if is_maximizing:
            best_score = -math.inf
            for move in self.get_empty_positions(board):
                board[move] = self.ai
                score = self.minimax(board, depth + 1, False)
                board[move] = ' '
                best_score = max(best_score, score)
            return best_score
        else:
            best_score = math.inf
            for move in self.get_empty_positions(board):
                board[move] = self.human
                score = self.minimax(board, depth + 1, True)
                board[move] = ' '
                best_score = min(best_score, score)
            return best_score

    def get_best_move(self) -> Optional[int]:
        """
        Determine the optimal move for the AI using the minimax algorithm.

        :returns: The index of the best move, or None if no moves are available.
        """
        best_score = -math.inf
        best_move: Optional[int] = None
        for move in self.get_empty_positions(self.board):
            self.board[move] = self.ai
            score = self.minimax(self.board, 0, False)
            self.board[move] = ' '
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

    def play(self) -> None:
        """
        Launch an interactive Tic‑Tac‑Toe game against the AI.

        The method alternates between human and AI moves until a terminal
        condition occurs (win or draw).  It prints the board after each
        turn and announces the result when the game concludes.
        """
        current_player = self.human  # human starts
        while True:
            self.display()
            if current_player == self.human:
                # Solicit human move
                try:
                    move = int(input("Enter your move (1‑9): ")) - 1
                except ValueError:
                    print("Invalid input. Please enter a number from 1 to 9.")
                    continue
                if not self.make_move(move, self.human):
                    print("That position is taken or out of range. Try again.")
                    continue
            else:
                print("AI is thinking...")
                move = self.get_best_move()
                if move is not None:
                    self.make_move(move, self.ai)
                    print(f"AI places an '{self.ai}' at position {move + 1}.")

            # Check for endgame
            if self.is_winner(self.board, current_player):
                self.display()
                winner = "You" if current_player == self.human else "AI"
                print(f"{winner} win!")
                break
            if not self.get_empty_positions(self.board):
                self.display()
                print("It's a draw!")
                break
            # Switch turns
            current_player = self.ai if current_player == self.human else self.human


if __name__ == "__main__":
    game = TicTacToe()
    game.play()