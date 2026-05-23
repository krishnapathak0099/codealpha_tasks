import random

words = ['python', 'coding', 'script', 'module', 'syntax']
word = random.choice(words)

lives = 6
guessed_letters = ""

print("Welcome to Hangman!")

while lives > 0:
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += "_"
            
    print("\nWord:", display)
    
    if display == word:
        print("You win! The word was", word)
        break
    
    guess = input("Guess a letter: ")
    guessed_letters += guess
   
    if guess not in word:
        lives -= 1
        print("Wrong guess. Attempts left:", lives)

if lives == 0:
    print("\nGame Over! The word was", word)