Task 1: # Hangman Game 

## About the Project
Hangman is a simple text-based word guessing game developed using Python. The computer randomly selects a word, and the player tries to guess it by entering one letter at a time.

## Features
- Random word selection from a predefined list of 5 words.
- Guess one letter at a time.
- Maximum 6 incorrect guesses allowed.
- Displays correctly guessed letters.
- Shows win or lose messages.
- Input validation for incorrect inputs.
- Type `exit` to leave the game.

## Technologies Used
- Python 3
- Random Module
- Command Line Interface (CLI)

## Concepts Used
- Functions
- Loops
- Conditional statements
- Strings
- Lists
- Sets
- Random module
- User input and output

## How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/Hangman-Game.git
   ```

2. Open the project folder:
   ```bash
   cd Hangman-Game
   ```

3. Run the game:
   ```bash
   python hangman.py
   ```

## Game Rules
1. The computer selects a secret word.
2. The word is displayed using underscores.
3. Guess one letter at a time.
4. Correct guesses reveal the letters.
5. You lose after 6 incorrect guesses.
6. Guess the complete word to win!

## Sample Output

```text
========== HANGMAN GAME ==========

Word: _ _ _ _ _ _
Incorrect guesses remaining: 6

Guess one letter: p
Correct guess!

Congratulations! You guessed the word.
You won the game!
```

## Project Structure

```text
Hangman-Game/
│
├── hangman.py
└── README.md
```

## Author
Python Developer Intern – CodeAlpha

## Conclusion
This project demonstrates basic Python programming concepts through an interactive word guessing game.
