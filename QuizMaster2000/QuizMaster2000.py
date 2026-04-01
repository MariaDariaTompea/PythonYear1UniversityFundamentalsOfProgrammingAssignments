"""
QuizMaster 2000
A console program to create and solve multiple-choice quizzes with difficulty levels.
"""

import os
import sys
import random

MASTER_FILE = 'master_questions.txt'

class Question:
    def __init__(self, qid, text, choices, correct, difficulty):
        self.qid = qid
        self.text = text
        self.choices = choices
        self.correct = correct
        self.difficulty = difficulty

    @staticmethod
    def from_line(line):
        # Format: id;question;choiceA;choiceB;choiceC;correct;difficulty
        parts = line.strip().split(';')
        if len(parts) != 7:
            raise ValueError('Invalid question format')
        qid, text, a, b, c, correct, difficulty = parts
        return Question(qid, text, [a, b, c], correct, difficulty)

    def to_line(self):
        return f"{self.qid};{self.text};{self.choices[0]};{self.choices[1]};{self.choices[2]};{self.correct};{self.difficulty}"

class QuizMaster:
    def __init__(self):
        self.master_questions = self.load_master()

    def load_master(self):
        if not os.path.exists(MASTER_FILE):
            return []
        with open(MASTER_FILE, 'r', encoding='utf-8') as f:
            return [Question.from_line(line) for line in f if line.strip()]

    def save_master(self):
        with open(MASTER_FILE, 'w', encoding='utf-8') as f:
            for q in self.master_questions:
                f.write(q.to_line() + '\n')

    def add_question(self, cmd):
        try:
            _, qid, text, a, b, c, correct, difficulty = cmd.split(';', 7)
            if correct not in ['a', 'b', 'c'] or difficulty not in ['easy', 'medium', 'hard']:
                raise ValueError
            q = Question(qid, text, [a, b, c], correct, difficulty)
            self.master_questions.append(q)
            self.save_master()
            print('Question added.')
        except Exception:
            print('Error: Invalid add command format.')

    def create_quiz(self, cmd):
        try:
            _, difficulty, num, filename = cmd.split()
            num = int(num)
            # Filter questions by difficulty
            if difficulty == 'easy':
                pool = [q for q in self.master_questions if q.difficulty == 'easy']
            elif difficulty == 'medium':
                pool = [q for q in self.master_questions if q.difficulty in ['easy', 'medium']]
            elif difficulty == 'hard':
                pool = [q for q in self.master_questions if q.difficulty in ['easy', 'medium', 'hard']]
            else:
                raise ValueError
            if len(pool) < num:
                print('Error: Not enough questions for this quiz.')
                return
            quiz = random.sample(pool, num)
            with open(filename, 'w', encoding='utf-8') as f:
                for q in quiz:
                    f.write(q.to_line() + '\n')
            print(f'Quiz saved to {filename}')
        except Exception:
            print('Error: Invalid create command format.')

    def start_quiz(self, filename):
        if not os.path.exists(filename):
            print('Quiz file not found.')
            return
        with open(filename, 'r', encoding='utf-8') as f:
            questions = [Question.from_line(line) for line in f if line.strip()]
        score = 0
        for idx, q in enumerate(questions, 1):
            print(f"Q{idx}: {q.text}")
            for i, choice in zip(['a', 'b', 'c'], q.choices):
                print(f"  {i}) {choice}")
            ans = input('Your answer (a/b/c): ').strip().lower()
            if ans == q.correct:
                if q.difficulty == 'easy':
                    score += 1
                elif q.difficulty == 'medium':
                    score += 2
                else:
                    score += 3
            print()
        print(f'Quiz finished! Your score: {score}')

    def run(self):
        print('QuizMaster 2000')
        print('Commands:')
        print('  add;<id>;<question>;<a>;<b>;<c>;<correct>;<difficulty>')
        print('  create <difficulty> <num> <file>')
        print('  start <file>')
        print('  exit')
        while True:
            cmd = input('> ').strip()
            if cmd.startswith('add;'):
                self.add_question(cmd)
            elif cmd.startswith('create '):
                self.create_quiz(cmd)
            elif cmd.startswith('start '):
                _, filename = cmd.split(maxsplit=1)
                self.start_quiz(filename)
            elif cmd == 'exit':
                print('Goodbye!')
                break
            else:
                print('Unknown command.')

if __name__ == '__main__':
    QuizMaster().run()
