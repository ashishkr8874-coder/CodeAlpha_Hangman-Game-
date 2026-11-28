"""CodeAlpha Task 1: Text-based Hangman Game."""
import random

WORDS = ["python", "computer", "apple", "garden", "school"]
MAX_INCORRECT_GUESSES = 6

def play_hangman():
    print("\n========== HANGMAN GAME ==========")
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    incorrect_guesses = 0

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        display = " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)
        print("\nWord:", display)
        print(f"Incorrect guesses remaining: {MAX_INCORRECT_GUESSES - incorrect_guesses}")
        print("Guessed letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")

        guess = input("Guess one letter (or type 'exit' to quit): ").strip().lower()
        if guess == "exit":
            print("You left the game. The word was:", secret_word)
            return
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter exactly one alphabet letter.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.add(guess)
        if guess in secret_word:
            print("Correct guess!")
            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! You guessed the word:", secret_word)
                print("You won the game!")
                return
        else:
            incorrect_guesses += 1
            print("Wrong guess!")

    print("\nGame over! You used all 6 incorrect guesses.")
    print("The correct word was:", secret_word)

if __name__ == "__main__":
    play_hangman()
