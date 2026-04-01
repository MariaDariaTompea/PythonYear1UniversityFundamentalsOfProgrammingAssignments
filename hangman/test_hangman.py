import unittest
from controller import HangmanController
from repository import SentenceRepository
import os

class TestHangman(unittest.TestCase):
    def setUp(self):
        self.test_file = 'test_sentences.txt'
        with open(self.test_file, 'w') as f:
            f.write('anna has apples\npatricia has pears\n')
        self.repo = SentenceRepository(self.test_file)
        self.ctrl = HangmanController(self.repo)

    def tearDown(self):
        os.remove(self.test_file)

    def test_add_sentence_valid(self):
        ok, msg = self.ctrl.add_sentence('hello world')
        self.assertTrue(ok)
        self.assertIn('added', msg)

    def test_add_sentence_duplicate(self):
        ok, msg = self.ctrl.add_sentence('anna has apples')
        self.assertFalse(ok)
        self.assertIn('Duplicate', msg)

    def test_add_sentence_invalid(self):
        ok, msg = self.ctrl.add_sentence('hi a')
        self.assertFalse(ok)
        self.assertIn('3 letters', msg)

    def test_start_game_mask(self):
        masked = self.ctrl.start_game()
        self.assertIsInstance(masked, str)
        self.assertIn('_', masked)

    def test_guess_letter_correct(self):
        self.ctrl.current_sentence = 'anna has apples'
        self.ctrl.masked_sentence = self.ctrl._mask_sentence(self.ctrl.current_sentence)
        ok, masked, hangman, msg = self.ctrl.guess_letter('p')
        self.assertTrue(ok)
        self.assertIn('p', masked)

    def test_guess_letter_incorrect(self):
        self.ctrl.current_sentence = 'anna has apples'
        self.ctrl.masked_sentence = self.ctrl._mask_sentence(self.ctrl.current_sentence)
        ok, masked, hangman, msg = self.ctrl.guess_letter('z')
        self.assertFalse(ok)
        self.assertIn('h', hangman)

    def test_game_over_win(self):
        self.ctrl.current_sentence = 'anna has apples'
        self.ctrl.masked_sentence = 'anna has apples'
        over, result = self.ctrl.is_game_over()
        self.assertTrue(over)
        self.assertEqual(result, 'win')

    def test_game_over_lose(self):
        self.ctrl.current_sentence = 'anna has apples'
        self.ctrl.masked_sentence = self.ctrl._mask_sentence(self.ctrl.current_sentence)
        self.ctrl.hangman_state = 'hangman'
        over, result = self.ctrl.is_game_over()
        self.assertTrue(over)
        self.assertEqual(result, 'lose')

if __name__ == '__main__':
    unittest.main()
