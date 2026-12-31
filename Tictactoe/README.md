# Tic-Tac-Toe Game – Python

## About
Tic-Tac-Toe is a beginner-level Python game where the player competes against the computer on a 3×3 game board.

The player uses `O`, while the computer uses `X`. The first player to get three matching symbols in a horizontal, vertical, or diagonal line wins the game.

## Features
- Interactive 3×3 Tic-Tac-Toe board.
- Player vs Computer gameplay.
- Computer makes random moves.
- Prevents players from selecting occupied positions.
- Checks horizontal winning combinations.
- Checks vertical winning combinations.
- Checks diagonal winning combinations.
- Detects a tie when all positions are occupied.
- Displays the game result.

## Technologies Used
- Python 3
- random module

## Python Concepts Used
- Variables and data types
- Lists and nested lists
- Functions
- While loops
- For loops
- Conditional statements (`if`, `else`)
- List comprehension
- `all()` function
- `randrange()` function
- Boolean logic
- 2D list indexing

## How to Run

1. Clone or download this repository.
2. Open the project folder.
3. Run the Python file:

```bash
python tic_tac_toe.py
```

4. Enter a position between 1 and 9 to make your move.
5. The computer will automatically make its move.

## Game Rules

| Symbol | Player |
|---|---|
| O | Human Player |
| X | Computer |

- The player selects a position from 1 to 9.
- The computer randomly selects an available position.
- A player wins by placing three matching symbols in a row, column, or diagonal.
- If all nine positions are filled without a winner, the match ends in a tie.

## Project Status
Completed – Beginner-level Python game developed to practice functions, nested lists, loops, conditions, random number generation, and game logic.