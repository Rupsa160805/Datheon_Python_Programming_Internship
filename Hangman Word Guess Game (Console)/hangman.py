import os
import random

GALLOWS_STAGES = [
    """ 
 +-----+
 |     |
       |
       |
       |
""" ,
  """
 +-----+
 |     |
 O     |
       |
       |
""" ,
"""    
 +-----+
 |     |
 O     |
 |     |
       |
""" ,
"""   
 +-----+
 |     |
 O     |
/|     |
       |
""" ,
r"""
 +-----+
 |     |
 O     |
/|\    |
       |
""" ,
r"""
 +-----+
 |     |
 O     |
/|\    |
/      |
""" ,
r"""
 +-----+
 |     |
 O     |
/|\    |
/ \    |

"""
]
VICTORY_SCREEN = r"""
__   __  ___   _   _    __        __  ___   _   _ 
\ \ / / / _ \ | | | |   \ \      / / / _ \ | \ | |
 \ V / | | | || | | |    \ \ /\ / / | | | ||  \| |
  | |  | |_| || |_| |     \ V  V /  | |_| || |\  |
  |_|   \___/  \___/       \_/\_/    \___/ |_| \_|
"""

GAME_OVER_SCREEN = r"""

  ____      _     __  __  _____      ___  __     __ _____  ____  
 / ___|    / \   |  \/  || ____|    / _ \ \ \   / /| ____||  _ \ 
| |  _    / _ \  | |\/| ||  _|     | | | | \ \ / / |  _|  | |_) |
| |_| |  / ___ \ | |  | || |___    | |_| |  \ V /  | |___ |  _ < 
 \____| /_/   \_\|_|  |_||_____|    \___/    \_/   |_____||_| \_\
""" 
DEFAULT_WORDS = ["PYTHON", "HANGMAN", "PROGRAMMING", "COMPUTER", "ALGORITHM"]


def load_words(filename="EnglishWordsList.txt"):
    filename = os.path.join(os.path.dirname(__file__), filename)
    if not os.path.exists(filename):
        print(f"Error: Could not find '{filename}'. Using the built-in default words.")
        return DEFAULT_WORDS.copy()
    with open(filename, "r", encoding="utf-8") as f:
        words = [
            line.strip().upper()
            for line in f
            if line.strip().isascii() and line.strip().isalpha()
        ]
    if not words:
        print(f"Error: '{filename}' contains no valid English words. Using the built-in default words.")
        return DEFAULT_WORDS.copy()
    return words

def get_masked_words(secret_word, guessed_letters):
    return " ".join(letter if letter in guessed_letters else "_" for letter in secret_word)


def play_hangman():
    words = load_words()
    secret_word = random.choice(words)
    guessed_letters = set()
    attempts = 6
    print("Welcome to Hangman!")
    while attempts > 0:
        masked_word = get_masked_words(secret_word, guessed_letters)
        print(GALLOWS_STAGES[6 - attempts])
        print(f"Word: {masked_word}")
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")
        guess = input("Guess a letter: ").strip().upper()
        if len(guess) != 1 or not guess.isascii() or not guess.isalpha():
            print("Please enter a single letter from A to Z.")
            continue
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        guessed_letters.add(guess)
        if guess in secret_word:
            print(f"Good job! '{guess}' is in the word.")
            if all(letter in guessed_letters for letter in secret_word):
                print(VICTORY_SCREEN)
                print(f"Congratulations! You guessed the word: {secret_word}")
                break
        else:
            attempts -= 1
            print(f"Sorry, '{guess}' is not in the word. Attempts left: {attempts}")
    else:
        print(GALLOWS_STAGES[-1])
        print(GAME_OVER_SCREEN)
        print(f"The word was: {secret_word}")


if __name__ == "__main__":
    play_hangman()