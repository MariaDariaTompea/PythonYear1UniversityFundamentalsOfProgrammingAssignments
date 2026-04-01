import random
from repository import SentenceRepository

class HangmanController:
    def __init__(self, repo):
        self.repo = repo
        self.current_sentence = None
        self.masked_sentence = None
        self.guessed_letters = set()
        self.hangman_state = ''
        self.hangman_word = 'hangman'

    def validate_sentence(self, sentence):
        words = sentence.split()
        if len(words) < 1:
            return False
        for word in words:
            if len(word) < 3:
                return False
        return True

    def add_sentence(self, sentence):
        sentence = sentence.strip().lower()
        if not self.validate_sentence(sentence):
            return False, 'Each word must have at least 3 letters.'
        if not self.repo.add_sentence(sentence):
            return False, 'Duplicate sentence.'
        return True, 'Sentence added.'

    def start_game(self):
        sentences = self.repo.get_all_sentences()
        self.current_sentence = random.choice(sentences)
        self.guessed_letters = set()
        self.hangman_state = ''
        self.masked_sentence = self._mask_sentence(self.current_sentence)
        return self.masked_sentence

    def _mask_sentence(self, sentence):
        words = sentence.split()
        masked = []
        for word in words:
            if len(word) < 3:
                masked.append(word)
                continue
            first, last = word[0], word[-1]
            revealed = [c if c == first or c == last else '_' for c in word]
            masked.append(''.join(revealed))
        return ' '.join(masked)

    def guess_letter(self, letter):
        letter = letter.lower()
        if letter in self.guessed_letters:
            self.hangman_state += self.hangman_word[len(self.hangman_state)]
            return False, self.masked_sentence, self.hangman_state, 'Already guessed.'
        self.guessed_letters.add(letter)
        if letter in self.current_sentence:
            self.masked_sentence = self._reveal_letters(self.current_sentence, self.masked_sentence, letter)
            return True, self.masked_sentence, self.hangman_state, 'Correct!'
        else:
            self.hangman_state += self.hangman_word[len(self.hangman_state)]
            return False, self.masked_sentence, self.hangman_state, 'Incorrect.'

    def _reveal_letters(self, sentence, masked, letter):
        result = []
        for s_word, m_word in zip(sentence.split(), masked.split()):
            revealed = [c if c == letter or m_word[i] != '_' else '_' for i, c in enumerate(s_word)]
            result.append(''.join(revealed))
        return ' '.join(result)

    def is_game_over(self):
        if '_' not in self.masked_sentence:
            return True, 'win'
        if len(self.hangman_state) >= len(self.hangman_word):
            return True, 'lose'
        return False, ''
