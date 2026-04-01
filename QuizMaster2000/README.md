# QuizMaster 2000

QuizMaster 2000 is a console program for creating and solving multiple-choice quizzes with difficulty levels (easy, medium, hard).

## Features
- Add questions to a master list with unique IDs, choices, correct answer, and difficulty.
- Create quizzes of a given difficulty and number of questions, saved to a file.
- Start and solve quizzes from saved files, with automatic scoring.
- Robust error handling for command formats and missing data.

## Commands
- Add a question:
  ```
  add;<id>;<question>;<choiceA>;<choiceB>;<choiceC>;<correct_choice>;<difficulty>
  ```
  Example:
  ```
  add;5;Which of the following numbers is prime?;5;6;7;b;easy
  ```
- Create a quiz:
  ```
  create <difficulty> <number_of_questions> <file>
  ```
  Example:
  ```
  create easy 10 quiz1.txt
  ```
- Start a quiz:
  ```
  start <file>
  ```
  Example:
  ```
  start quiz1.txt
  ```
- Exit the program:
  ```
  exit
  ```

## Scoring
- 1 point for each correct answer to an easy question
- 2 points for each correct answer to a medium question
- 3 points for each correct answer to a hard question

## Non-functional Requirements
- Handles at least 50 entries in the master question list
- Does not crash regardless of user input
- Layered architecture: repository, controller, UI
- Functionality without specification or tests is graded at 50% value

---

### Assignment Text (Refined)
QuizMaster 2000 allows creating and solving quizzes. Each quiz consists of several multiple-choice questions, each with an id, 3 possible answers, one correct answer, and a difficulty level (easy, medium, hard). The program manages a master question list and allows users to create quizzes, solve them, and score their answers. See the assignment sheet for full details and examples.
