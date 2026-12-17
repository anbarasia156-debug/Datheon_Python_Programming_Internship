import random

STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
    ---------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    ---------
    """,
]


def load_words(filename="google-10000-english-no-swears.txt"):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            words = [
                line.strip().lower()
                for line in file
                if line.strip().isalpha() and 4 <= len(line.strip()) <= 10
            ]
        if words:
            return words
    except FileNotFoundError:
        pass
    return ["python", "developer", "analytics", "hangman", "console", "datheon"]


def get_masked_word(secret_word, guessed_letters):
    return " ".join(
        letter.upper() if letter in guessed_letters else "_" for letter in secret_word
    )


def play_hangman():
    words = load_words()
    secret_word = random.choice(words)
    guessed_letters = set()
    wrong_guesses = set()
    max_attempts = 6

    print("=== HANGMAN WORD GUESSING GAME ===")
    print(f"Ungalukku {max_attempts} wrong attempts thaan irukku.\n")

    while len(wrong_guesses) < max_attempts:
        print(STAGES[len(wrong_guesses)])
        print("Word:", get_masked_word(secret_word, guessed_letters))
        print(
            "Wrong letters:",
            ", ".join(sorted(ch.upper() for ch in wrong_guesses)) if wrong_guesses else "None",
        )
        print(f"Remaining attempts: {max_attempts - len(wrong_guesses)}")

        if all(ch in guessed_letters for ch in secret_word):
            print("\n🎉 Semma! Word kandupudichittinga:", secret_word.upper())
            return

        guess = input("\nOru letter enter pannunga: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Oru valid alphabet letter (A-Z) mattum enter pannunga.\n")
            continue

        if guess in guessed_letters or guess in wrong_guesses:
            print(f"ℹ️ '{guess.upper()}' already try pannitinga. Vera letter podunga.\n")
            continue

        if guess in secret_word:
            guessed_letters.add(guess)
            print(f"✅ Correct! '{guess.upper()}' word la irukku.\n")
        else:
            wrong_guesses.add(guess)
            print(f"❌ Thappu! '{guess.upper()}' word la illa.\n")

    print(STAGES[max_attempts])
    print("💀 Game Over! Attempts mudinjiduchu.")
    print("Secret word:", secret_word.upper())


if __name__ == "__main__":
    play_hangman()

