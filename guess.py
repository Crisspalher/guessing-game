import random

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 30...")

secret_numeber = random.randint(1, 30)
attempts = 0
guess = None

while guess != secret_numeber:
    try:
        guess = int(input("Make a guess: "))    
    except ValueError:
        print(" Please enter a number.")
        continue

    attempts +=1

    if guess < secret_numeber:
        print("Too low! Try a bigger number.")
    elif guess > secret_numeber:
        print("Too high! Try a smaller number.")
    else:  
        print(f"Congrats! You have guessing the number {secret_numeber}!")
        print(f"You guessed it in {attempts} attempts.")
