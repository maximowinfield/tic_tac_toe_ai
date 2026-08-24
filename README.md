# Tic-Tac-Toe AI

A command-line Tic-Tac-Toe game written in Python. The computer opponent uses the minimax algorithm to evaluate possible game states and select an optimal move.

## Features

- Interactive terminal gameplay
- Human player as `X` and AI opponent as `O`
- Recursive minimax search
- Input validation and win/draw detection
- No third-party Python dependencies

## Run the Game

```bash
git clone https://github.com/maximowinfield/tic_tac_toe_ai.git
cd tic_tac_toe_ai
python ai_agent/tictactoe_agent.py
```

Enter a position from 1 through 9 when prompted.

## Project Structure

- [`ai_agent/tictactoe_agent.py`](ai_agent/tictactoe_agent.py) — game loop, board logic, and minimax implementation.
- [`ai_agent/README.md`](ai_agent/README.md) — detailed explanation of the algorithm and extension ideas.

## Concepts Demonstrated

- Game-state modeling
- Recursive search
- Adversarial decision-making
- Algorithmic problem solving
