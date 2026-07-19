import random

words = ["apple", "mango", "python", "banana", "orange"]
word = random.choice(words)

guessed = []
chances = 6

print("Welcome to Hangman Game!")

while chances > 0:
    display = ""

    for letter in word:
        if letter in guessed:
            display += letter + " "
        else:
            display += "_ "

    print("\nWord:", display)

    if "_" not in display:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    guess = input("Enter a letter: ").lower()

    if guess in word:
        guessed.append(guess)
        print("Correct!")
    else:
        chances -= 1
        print("Wrong! Chances left:", chances)

if chances == 0:
    print("Game Over! The word was:", word)