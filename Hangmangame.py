import random
words = ["charity", "python", "coding", "laptop", "nature"]
word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6
stages = [                     # Hangman stages: one body part disappears per wrong guess
    r"""            
 +---+
 |   |
 O   |
/|\  |
/ \  |
=========
""",
    r"""           
 +---+
 |   |
 O   |
/|\  |
  \  |
=========
""",
    r"""          
 +---+
 |   |
 O   |
/|\  |
     |
=========
""",
    r"""       
 +---+
 |   |
 O   |
 |\  |
     |
=========
""",
    r"""     
 +---+
 |   |
 O   |
 |   |
     |
=========
""",
    r"""     
 +---+
 |   |
 O   |
     |
     |
=========
""",
    r"""      
    +---+
 |   |
     |
     |
     |
=========
"""
]
print("--------HANGMAN GAME--------")
print("Guess the hidden word!")
print("You have 6 wrong guesses.\n")
# Show complete Hangman at the beginning
print(stages[0])
while wrong_guesses < max_wrong:
    display_word = ""
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word)
    print("Wrong guesses:", wrong_guesses)
    print("Chances left:", max_wrong - wrong_guesses)
    
    if all(letter in guessed_letters for letter in word):    # Check if player won
        print("\nCongratulations! You won!")
        break

    guess = input("\nGuess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():          # Check input
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:                     # Check repeated letter
        print("You already guessed this letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:                   # Correct guess
        print("\nCorrect guess!")
 
    else:                           # Wrong guess
        wrong_guesses += 1
        print("\nWrong guess!")

    print(stages[wrong_guesses])      # Show only the current stage, once

    if wrong_guesses == max_wrong:     # Check if player lost
        print("Game Over!")
        print("The correct word was:", word)
        break
print("\nThank you for playing!")
