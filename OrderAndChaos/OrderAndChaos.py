"""
Order and Chaos (1st variant)
Console-based implementation for a 6x6 board game where a human plays against the computer (AI).
- Order: Human (tries to make 5 in a row/column/diagonal)
- Chaos: AI (tries to prevent 5 in a row/column/diagonal)
"""

import random
import os
import sys
import pickle

BOARD_SIZE = 6
ORDER = 'Order (Human)'
CHAOS = 'Chaos (AI)'
SYMBOLS = ['X', 'O']

class OrderAndChaos:
    def __init__(self):
        self.board = [[' ' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]
        self.current_player = ORDER
        self.move_count = 0
        self.finished = False
        self.winner = None

    def display_board(self):
        print('  ' + ' '.join(str(i) for i in range(BOARD_SIZE)))
        for idx, row in enumerate(self.board):
            print(f'{idx} ' + '|'.join(row))
        print()

    def is_valid_move(self, row, col):
        return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE and self.board[row][col] == ' '

    def make_move(self, row, col, symbol):
        if not self.is_valid_move(row, col):
            print('Illegal move! Try again.')
            return False
        self.board[row][col] = symbol
        self.move_count += 1
        return True

    def check_five_in_a_row(self):
        # Check rows, columns, and diagonals for 5 consecutive X or O
        for symbol in SYMBOLS:
            # Rows and columns
            for i in range(BOARD_SIZE):
                for j in range(BOARD_SIZE - 4):
                    if all(self.board[i][j+k] == symbol for k in range(5)):
                        return True, symbol
                    if all(self.board[j+k][i] == symbol for k in range(5)):
                        return True, symbol
            # Diagonals
            for i in range(BOARD_SIZE - 4):
                for j in range(BOARD_SIZE - 4):
                    if all(self.board[i+k][j+k] == symbol for k in range(5)):
                        return True, symbol
                    if all(self.board[i+4-k][j+k] == symbol for k in range(5)):
                        return True, symbol
        return False, None

    def is_board_full(self):
        return self.move_count == BOARD_SIZE * BOARD_SIZE

    def save_game(self, filename):
        with open(filename, 'wb') as f:
            pickle.dump(self, f)
        print('Game saved.')

    @staticmethod
    def load_game(filename):
        with open(filename, 'rb') as f:
            return pickle.load(f)

    def switch_player(self):
        self.current_player = ORDER if self.current_player == CHAOS else CHAOS

    def ai_move(self):
        # Simple AI: pick a random empty cell and a random symbol
        empty = [(i, j) for i in range(BOARD_SIZE) for j in range(BOARD_SIZE) if self.board[i][j] == ' ']
        if not empty:
            return None, None, None
        row, col = random.choice(empty)
        symbol = random.choice(SYMBOLS)
        return row, col, symbol

    def play(self):
        print('Welcome to Order and Chaos!')
        self.display_board()
        while not self.finished:
            if self.current_player == ORDER:
                try:
                    move = input('Enter your move as row,col,symbol (e.g., 2,3,X) or type SAVE <filename> or EXIT: ').strip()
                    if move.upper().startswith('SAVE'):
                        _, fname = move.split()
                        self.save_game(fname)
                        continue
                    if move.upper() == 'EXIT':
                        print('Exiting game.')
                        break
                    row, col, symbol = move.split(',')
                    row, col = int(row), int(col)
                    symbol = symbol.upper()
                    if symbol not in SYMBOLS:
                        print('Invalid symbol! Use X or O.')
                        continue
                    if not self.make_move(row, col, symbol):
                        continue
                except Exception as e:
                    print('Invalid input. Try again.')
                    continue
            else:
                print('AI is thinking...')
                row, col, symbol = self.ai_move()
                if row is None:
                    print('No moves left for AI.')
                    break
                print(f'AI moves: {row},{col},{symbol}')
                self.make_move(row, col, symbol)
            self.display_board()
            win, win_symbol = self.check_five_in_a_row()
            if win:
                print(f'Order wins! Five {win_symbol} in a row.')
                self.finished = True
                self.winner = ORDER
                break
            if self.is_board_full():
                print('Board is full. Chaos wins!')
                self.finished = True
                self.winner = CHAOS
                break
            self.switch_player()

if __name__ == '__main__':
    print('1. New Game')
    print('2. Load Game')
    choice = input('Choose option: ').strip()
    if choice == '2':
        fname = input('Enter filename to load: ').strip()
        try:
            game = OrderAndChaos.load_game(fname)
            print('Game loaded.')
        except Exception as e:
            print('Failed to load game. Starting new game.')
            game = OrderAndChaos()
    else:
        game = OrderAndChaos()
    game.play()
