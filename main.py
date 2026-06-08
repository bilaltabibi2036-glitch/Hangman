# WELLCOME 
import random
# ---------------------- WORD LIST ----------------------
word_list = [
    "python", "programming", "hangman", "computer", "keyboard",
    "function", "variable", "loop", "string", "integer",
    "developer", "algorithm", "database", "network", "software",
    "javascript", "terminal", "operator", "boolean", "library"
]

# ---------------------- ASCII ART ----------------------
hangman_art = [
    # 0 wrong guesses
    """
  +---+
  |   |
      |
      |
      |
      |
=========""",
    # 1 wrong guess
    """
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
    # 2 wrong guesses
    """
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
    # 3 wrong guesses
    """
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
    # 4 wrong guesses
    """
  +---+
  |   |
  O   |
 /|\\  |
      |
      |
=========""",
    # 5 wrong guesses
    """
  +---+
  |   |
  O   |
 /|\\  |
 /    |
      |
=========""",
    # 6 wrong guesses - DEAD
    """
  +---+
  |   |
  O   |
 /|\\  |
 / \\  |
      |
========="""
]

# ---------------------- GAME LOGIC ----------------------

def play_hangman():
    print("\n")
    print("██╗  ██╗ █████╗ ███╗   ██╗ ██████╗ ███╗   ███╗ █████╗ ███╗   ██╗")
    print("██║  ██║██╔══██╗████╗  ██║██╔════╝ ████╗ ████║██╔══██╗████╗  ██║")
    print("███████║███████║██╔██╗ ██║██║  ███╗██╔████╔██║███████║██╔██╗ ██║")
    print("██╔══██║██╔══██║██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██║██║╚██╗██║")
    print("██║  ██║██║  ██║██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██║  ██║██║ ╚████║")
    print("╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝")
    print("\n")

    # Pick a random word
    chosen_word = random.choice(word_list)
    word_length = len(chosen_word)

    # Game state
    lives = 6
    guessed_letters = []
    display = ["_"] * word_length
    end_of_game = False

    print(f"The word has {word_length} letters.\n")
    print(hangman_art[0])
    print("Word: " + " ".join(display))
    print("\n")

    while not end_of_game:

        # Ask for a guess
        guess = input("Guess a letter: ").lower().strip()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️  Please enter a single letter only.\n")
            continue

        # Already guessed check
        if guess in guessed_letters:
            print(f"⚠️  You already guessed '{guess}'. Try a different letter.\n")
            continue

        # Add to guessed list
        guessed_letters.append(guess)

        # Check if guess is correct
        if guess in chosen_word:
            print(f"✅  Good guess! '{guess}' is in the word.\n")
            for i in range(word_length):
                if chosen_word[i] == guess:
                    display[i] = guess
        else:
            lives -= 1
            print(f"❌  '{guess}' is NOT in the word. You lose a life.\n")
            print(f"Lives remaining: {lives}/6\n")

        # Show hangman
        print(hangman_art[6 - lives])

        # Show current word progress
        print("\nWord: " + " ".join(display))
        print(f"Letters guessed: {', '.join(sorted(guessed_letters))}\n")

        # Check win
        if "_" not in display:
            end_of_game = True
            print("🎉 YOU WIN! Congratulations!")
            print(f"The word was: {chosen_word.upper()}\n")

        # Check lose
        if lives == 0:
            end_of_game = True
            print("💀 GAME OVER! You ran out of lives.")
            print(f"The word was: {chosen_word.upper()}\n")

    # Play again?
    again = input("Play again? (yes/no): ").lower().strip()
    if again == "yes" or again == "y":
        play_hangman()
    else:
        print("\nThanks for playing! 👋\n")

# ---------------------- RUN ----------------------
play_hangman()
