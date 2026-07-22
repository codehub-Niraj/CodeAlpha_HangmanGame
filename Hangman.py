import random

words_list = ["apple", "mango", "kitten", "elephant", "fish", "grapes", "icecream", "horse", "javascript", "java", "python"]

word = random.choice(words_list)

guessed = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("Welcome to Hangman Game!")
print("Guess the word:")
print(" ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("\nEnter a letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please enter a single alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1
        print("Wrong guess! Attempts left:", attempts)

    print(" ".join(guessed))

if "_" not in guessed:
    print("\n Congratulations! You win!")
    print("The word was:", word)
else:
    print("\n You lose! Better luck next time.")
    print("The word was:", word)