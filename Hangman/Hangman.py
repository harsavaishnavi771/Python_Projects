import random

# Word list
words = [
    "apple", "python", "java", "school",
    "colors", "cloud", "robot", "aws",
    "azure", "fruits", "animal", "birds",
    "friend", "staff"
]

# Select random word
secret_word = random.choice(words)

# Create hidden display
display = []

for letter in secret_word:
    display.append("_")


# Hangman drawing
hangman = [
"""
   +---+
   |   |
       |
       |
       |
       |
=========
""",
"""
   +---+
   |   |
   O   |
       |
       |
       |
=========
""",
"""
   +---+
   |   |
   O   |
   |   |
       |
       |
=========
""",
"""
   +---+
   |   |
   O   |
  /|   |
       |
       |
=========
""",
"""
   +---+
   |   |
   O   |
  /|\\  |
       |
       |
=========
""",
"""
   +---+
   |   |
   O   |
  /|\\  |
  /    |
       |
=========
""",
"""
   +---+
   |   |
   O   |
  /|\\  |
  / \\  |
       |
=========
"""
]


wrong_guess = 0
max_wrong = 6

# Store already guessed letters
guessed = []


print(" Welcome to Hangman")
print(hangman[0])


# Game loop
while wrong_guess < max_wrong:

    print("\nWord:", " ".join(display))
    print("Wrong guesses left:", max_wrong - wrong_guess)

    guess = input("Enter your guess (or ? for hint): ").lower()


    # Hint option
    if guess == "?":
        print("Hint: First letter is", secret_word[0])
        continue


    # Check already guessed
    if guess in guessed:
        print("You already entered this letter!")
        continue


    # Store guess
    guessed.append(guess)


    # Correct guess
    if guess in secret_word:

        i = 0

        while i < len(secret_word):

            if secret_word[i] == guess:
                display[i] = guess

            i += 1

        print(" Correct guess!")


    # Wrong guess
    else:

        wrong_guess += 1

        print(" Wrong guess!")
        print(hangman[wrong_guess])


    # Win condition
    if "_" not in display:

        print("\n Congratulations!")
        print("You guessed the word:", secret_word)
        break



# Lose condition
if "_" in display:

    print("\n Game Over!")
    print("The correct word was:", secret_word)     
    
    
    


