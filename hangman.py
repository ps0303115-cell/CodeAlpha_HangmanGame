import random

word_list = ["python", "laptop", "coding", "cricket", "college"]

secret_word = random.choice(word_list)

guessed = ""
chances = 6

print("=== Welcome to Hangman Game ===")

while chances > 0:

    display = ""

    for letter in secret_word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("\nWord:", display)

    if display == secret_word:
        print("Congratulations! You Won!")
        break

    guess = input("Enter a letter: ").lower()

    if guess in guessed:
        print("You already guessed this letter.")
        continue

    guessed += guess

    if guess in secret_word:
        print("Correct!")
    else:
        chances -= 1
        print("Wrong Guess")
        print("Chances Left:", chances)

if chances == 0:
    print("\nGame Over!")
    print("The word was:", secret_word)
