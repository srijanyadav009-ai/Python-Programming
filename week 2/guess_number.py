import random

secret = random.randint(1, 100)
tries = 0

print("Guess the number between 1 and 100")

while True:
    guess = int(input("Enter your guess: "))
    tries += 1

    if guess > secret:
        print("Too high! Try again.")
    elif guess < secret:
        print("Too low! Try again.")
    else:
        print(f"Correct! You guessed the number in {tries} tries.")
        break
