
import random
from collections import Counter
import string

# Number Guessing Game
def number_guessing_game():
    print("\n===== NUMBER GUESSING GAME =====")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number (1-100): "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess < secret_number:
                print("Too low! Try again.")
            elif guess > secret_number:
                print("Too high! Try again.")
            else:
                print("Congratulations! Correct guess.")
                print("Total attempts:", attempts)

                score = max(0, 100 - (attempts - 1) * 10)
                print("Your score:", score)
                break

        except ValueError:
            print("Invalid input! Enter numbers only.")


# Word Frequency Analyzer
def word_frequency_analyzer():
    print("\n===== WORD FREQUENCY ANALYZER =====")

    try:
        with open("sample.txt", "r") as file:
            text = file.read().lower()

        words = text.split()
        cleaned_words = [
            word.strip(string.punctuation)
            for word in words
        ]

        word_count = Counter(
            word for word in cleaned_words if word
        )

        print("\nWord Frequencies:")

        for word, count in word_count.most_common():
            print(word, ":", count)

    except FileNotFoundError:
        print("sample.txt file not found!")


# Main Menu
while True:
    print("\n==============================")
    print("     PYTHON MINI PROJECT")
    print("==============================")
    print("1. Number Guessing Game")
    print("2. Word Frequency Analyzer")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        number_guessing_game()

    elif choice == "2":
        word_frequency_analyzer()

    elif choice == "3":
        print("Thank you! Goodbye.")
        break

    else:
        print("Invalid choice! Select 1, 2 or 3.")
