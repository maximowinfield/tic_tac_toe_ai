# Tic‑Tac‑Toe AI Agent

This repository contains a simple command‑line Tic‑Tac‑Toe game that
pits you against an AI agent.  The AI uses the **minimax algorithm** to
determine its moves, ensuring it always plays optimally.  The goal of
this project is to demonstrate how a classic game can be solved with a
fundamental artificial intelligence technique without relying on any
external dependencies.

## Features

* Interactive terminal gameplay — play as **X** against the AI (**O**).
* AI opponent powered by a recursive minimax search that assumes perfect
  play from both sides.  The algorithm explores possible game states,
  assigns scores based on potential outcomes, and chooses moves that
  maximize its chances of winning (or minimize losses).
* No third‑party libraries required — it runs on any standard Python 3
  installation.

## Getting Started

1. **Clone or download this repository.**
2. Ensure you have Python 3 installed (tested on 3.8+).
3. Run the game from your terminal:

   ```bash
   python3 tictactoe_agent.py
   ```

4. Enter numbers 1–9 when prompted to place your marker on the board:

   ```
    1 | 2 | 3
   ---+---+---
    4 | 5 | 6
   ---+---+---
    7 | 8 | 9
   ```

5. The AI will respond with its move.  The game continues until
   someone wins or the board fills up.

## How It Works

The core of the AI is implemented in `tictactoe_agent.py`.  The
`minimax` function performs a depth‑first search of the game tree to
evaluate all possible outcomes.  Terminal states are scored as follows:

* **Win for the AI**: positive score, reduced by the depth to prefer
  faster victories.
* **Win for the human**: negative score, increased by the depth to
  delay losses.
* **Draw**: score of zero.

By iterating over empty positions and recursively evaluating each
resulting state, the AI selects the move with the highest score when
maximizing (its own turn) or the lowest score when minimizing (the
human's turn).  Although minimax is computationally expensive for
games with larger branching factors, Tic‑Tac‑Toe is small enough that
the algorithm explores the full game tree without perceptible delay.

## Extending This Project

This example serves as a starting point for experimenting with AI in
games.  Some ideas to extend or vary the implementation include:

* Adding **alpha‑beta pruning** to cut off branches that cannot
  influence the final decision and reduce computation time.
* Implementing a different game (Connect Four, Checkers) and adjusting
  the search depth accordingly.
* Creating a graphical user interface using libraries such as
  `tkinter` or `pygame` for a more polished user experience.
* Integrating heuristic evaluation functions for larger game boards
  where full tree exploration is impractical.

Have fun playing and hacking on this simple AI agent!