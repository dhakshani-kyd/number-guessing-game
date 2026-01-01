import random

print("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 20.")


number = random.randint(1, 20)

guesses = 0

while True:
    guess = int(input("Take a guess: "))
    guesses += 1

    if guess < number:
        print("Too low!")
    elif guess > number:
        print("Too high!")
    else:
        print(f"Congratulations! You guessed it in {guesses} tries.")
        break