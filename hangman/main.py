from controller import HangmanController
from repository import SentenceRepository

SENTENCES_FILE = 'hangman/sentences.txt'

class HangmanUI:
    def __init__(self):
        self.repo = SentenceRepository(SENTENCES_FILE)
        self.ctrl = HangmanController(self.repo)
        self.in_game = False

    def print_menu(self):
        print('\n1. Add sentence')
        print('2. Start game')
        print('0. Exit')

    def run(self):
        while True:
            if not self.in_game:
                self.print_menu()
                cmd = input('> ').strip()
                if cmd == '1':
                    self.add_sentence_ui()
                elif cmd == '2':
                    self.start_game_ui()
                elif cmd == '0':
                    print('Goodbye!')
                    break
                else:
                    print('Invalid option.')
            else:
                self.play_game_ui()

    def add_sentence_ui(self):
        sentence = input('Enter sentence: ').strip()
        ok, msg = self.ctrl.add_sentence(sentence)
        print(msg)

    def start_game_ui(self):
        masked = self.ctrl.start_game()
        print('Sentence:', masked)
        print('Hangman:', self.ctrl.hangman_state)
        self.in_game = True

    def play_game_ui(self):
        while self.in_game:
            letter = input('Guess a letter: ').strip().lower()
            if not letter or len(letter) != 1 or not letter.isalpha():
                print('Please enter a single letter.')
                continue
            correct, masked, hangman, msg = self.ctrl.guess_letter(letter)
            print('Sentence:', masked)
            print('Hangman:', hangman)
            print(msg)
            over, result = self.ctrl.is_game_over()
            if over:
                if result == 'win':
                    print('Congratulations! You guessed the sentence!')
                else:
                    print('Game over! The sentence was:', self.ctrl.current_sentence)
                self.in_game = False


if __name__ == "__main__":
    HangmanUI().run()
