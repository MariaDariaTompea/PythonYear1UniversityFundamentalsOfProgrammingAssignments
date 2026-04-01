# Order and Chaos

Order and Chaos is a pen and pencil strategy game played on a 6x6 board. Two players are order (human player) and chaos (computer/AI), and they take turns placing X's and O's on the board. Order wins by having 5 consecutive pieces of the same type in a row, column, or diagonal. Chaos wins when the board is filled without this happening.

## How to Play
- The board is 6x6 and starts empty.
- The human player (Order) always makes the first move.
- On your turn, enter your move as `row,col,symbol` (e.g., `2,3,X`).
- You can place either X or O on any empty cell.
- The computer (Chaos) will make its move after you.
- The game ends when:
  - There are 5 consecutive X's or O's in a row, column, or diagonal (Order wins)
  - The board is full and no such line exists (Chaos wins)
- You can save the game at any time by typing `SAVE <filename>`.
- You can load a saved game at startup.

## Example Moves
```
Human: 3,3,X
AI: 4,4,O
Human: 3,4,O
AI: 4,5,X
...
```

## Features
- Console-based interface
- Save and load game state
- Simple AI for Chaos
- Illegal move detection

## Non-functional Requirements
- The program does not crash, regardless of user input.
- Layered architecture for maintainability.
- Specification and tests for save/load functionality.

---

### Assignment Text (Refined)
Order and Chaos is a pen and pencil strategy game played on a 6x6 board. The two players are order (human player) and chaos (computer player), and they take turns placing X's and O's on the board. Order wins by having 5 consecutive pieces of the same type in a row, column, or diagonal. Chaos wins when the board is filled without this happening. Implement a console-based program that allows a human to play against the computer. The program must work as follows:
1. When the program is started, the empty board is displayed. The human player always makes the first move.
2. Players take turns placing symbols, with error messages for illegal moves.
3. The computer makes random but valid moves. The computer stops the human if 5-in-a-row is made.
4. Whenever 5 consecutive symbols of the same type in a row, column, or diagonal are made, the game ends and Order wins.
5. If the board is full and no 5-in-a-row exists, Chaos wins.
6. The game can be saved to a file at any time. When starting, you can load a saved game or start a new one.

---

For more details, see the assignment sheet.
