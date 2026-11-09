def play_hangman(word, guesses, max_attempts):

    guessed_letters = []
    wrong_guesses = []

    status = "playing"

    for guess in guesses:

        if guess in guessed_letters:
            continue

        guessed_letters.append(guess)

        if guess not in word:

            wrong_guesses.append(guess)

        display = ""

        for letter in word:

            if letter in guessed_letters:
                display += letter

            else:
                display += "_"

        if display == word:
            status = "won"
            break

        if len(wrong_guesses) >= max_attempts:
            status = "lost"
            break

    display = ""

    for letter in word:

        if letter in guessed_letters:
            display += letter

        else:
            display += "_"

    return status, display, wrong_guesses


# Tests
print(play_hangman("apple", ["a", "z", "p", "l", "e"], 3))

print(play_hangman("python", ["a", "b", "c", "d"], 3))

print(play_hangman("python", ["p", "p", "y"], 5))

print(play_hangman("a", [], 3))


# Additional tests
print(play_hangman("banana", ["b", "a", "n"], 3))

print(play_hangman("computer", ["x", "y", "z"], 3))

print(play_hangman("school", ["s", "c", "h", "o", "o", "l"], 3))


# Bonus: Interactive Hangman game
def main():

    word = input("Enter the secret word: ").lower()

    max_attempts = 6

    guesses = []

    print("\nWelcome to Hangman!")

    while True:

        status, display, wrong_guesses = play_hangman(
            word,
            guesses,
            max_attempts
        )

        print("\nWord:", display)

        print("Wrong guesses:", wrong_guesses)

        print("Remaining attempts:", max_attempts - len(wrong_guesses))

        if status == "won":
            print("Congratulations! You won!")
            break

        if status == "lost":
            print("Game over! The word was:", word)
            break

        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Enter exactly one letter.")
            continue

        guesses.append(guess)


# Uncomment to play
# main()