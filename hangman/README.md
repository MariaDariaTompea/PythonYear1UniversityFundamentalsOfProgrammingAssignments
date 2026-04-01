
# Hangman Game — Semester 1 Assignment

This repository contains a console-based variation of the classical Hangman game, implemented as a programming assignment for Semester 1 of the University Fundamentals of Programming course. All assignments are structured in Python and follow best practices for code organization and clarity.

## Assignment Description
You have to implement a console-based variation of the classical Hangman game. The computer will select a sentence that the user can attempt to guess, letter by letter. Each time the user guesses a correct letter, the computer will fill it in the sentence at the correct positions. In case the letter does not appear, the computer will fill in a new letter in the word "hangman", starting from the empty string. The game ends when the user has guessed the sentence (user wins) or when the computer fills in the "hangman" word (user loses).

### Program functionality is broken down as follows:
1. **Add a sentence**: While not in a game, the user can add a sentence. Each sentence must consist of at least 1 word. Every word in the sentence must have at least 3 letters. There can be no duplicate sentences.
2. **Start the game**: When the user starts a game, the computer selects one of the available sentences and displays it on screen, hangman-style. The computer reveals the first and last letter of every word, as well as all the apparitions of these letters within the words. The sentence selection is random. For example, for the sentence "anna has apples", the computer reveals "a__a has a____s".
3. **Play the game**: The game consists of several rounds. In each round, the user proposes a letter. If the sentence contains the letter, the computer reveals where these letters appear within the sentence. If the sentence does not contain the letter, or the user previously proposed the letter, the computer will add a new letter to the word "hangman", which is displayed to the user.
4. **Game over**: The game is over when the sentence is correctly filled in (user wins), or when the computer fills in the word "hangman" (user loses).

#### Non-functional requirements:
- Implement a layered architecture solution with Repository, Controller, and UI.
- Functionalities without tests or specification in the Repository or Controller layers will be graded at 50% value.

#### Observations
- Sentences are loaded from/saved to a text file that must initially hold at least 5 entries.
- Example `sentences.txt`:
	- anna has apples
	- patricia has pears
	- cars are fast
	- planes are quick
	- the quick brown fox jumps over the lazy dog

## Project Structure & Classes

- **repository.py**: Contains the `SentenceRepository` class, responsible for loading, saving, and managing sentences in the text file.
- **controller.py**: Contains the `HangmanController` class, which implements the game logic, validation, and state management.
- **main.py**: Contains the `HangmanUI` class, which provides the console-based user interface and handles user interaction.
- **sentences.txt**: Stores the list of available sentences for the game.
- **test_hangman.py**: Unit tests for repository and controller logic.

## How to Run
1. Ensure Python 3 is installed.
2. Run `python hangman/main.py` from the root directory, or `python main.py` from inside the `hangman` directory.

## Features
- Add sentences (no duplicates, min 3 letters/word)
- Random sentence selection
- Hangman gameplay with first/last letter reveal
- Persistent storage in `sentences.txt`
- Layered architecture for maintainability
