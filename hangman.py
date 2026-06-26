import random

words = ["apple", "mango", "grapes", "peach", "melon"]
word = random.choice(words)

guessed_word = ["_"] * len(word)
wrong_guesses = 0
max_wrong = 6

print("Welcome to Hangman!")

while wrong_guesses < max_wrong and "_" in guessed_word:
    print("Word:", " ".join(guessed_word))
    guess = input("Guess a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        wrong_guesses += 1
        print("Wrong guess! Remaining:", max_wrong - wrong_guesses)

if "_" not in guessed_word:
    print("Congratulations! You guessed:", word)
else:
    print("Game Over! The word was:", word)