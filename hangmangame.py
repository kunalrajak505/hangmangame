import random

def hangman():
    # Predefined word list
    words = ["python", "stream", "random", "simple", "coding"]
    word = random.choice(words)  # Pick a random word
    guessed = ["_"] * len(word)  # Store guessed letters
    attempts = 6
    guessed_letters = []

    print("🎮 Welcome to Hangman!")
    print("Guess the word:")
    print(" ".join(guessed))

    while attempts > 0 and "_" in guessed:
        try:
            guess = input("Enter a letter: ").lower()
        except KeyboardInterrupt:
            print("\n👋 Game interrupted by user. Exiting...")
            break

        # Validation
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single alphabet letter.")
            continue
        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print(f"✅ Good guess! '{guess}' is in the word.")
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
        else:
            attempts -= 1
            print(f"❌ Wrong guess! You have {attempts} attempts left.")

        print(" ".join(guessed))
        # Debug line (optional)
        # print(f"[DEBUG] Word: {word}, Attempts left: {attempts}, Guessed so far: {guessed}, Letters tried: {guessed_letters}")

    # End of game
    if "_" not in guessed:
        print("🎉 Congratulations! You guessed the word:", word)
    elif attempts == 0:
        print("💀 Game Over! The word was:", word)

# Run the game
if __name__ == "__main__":
    hangman()
