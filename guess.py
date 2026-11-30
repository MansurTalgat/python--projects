import random
secret = random.randint(1, 100)
attempts = 0
guess = 0
while guess != secret and attempts < 7:
    guess = int(input("Enter your guess (between 1 and 100): "))
    attempts += 1
    if guess < secret:
        print("Too Low. Try again.")
    elif guess > secret:
        print("Too High. Try again.")
    elif guess == secret:
        print(f"Congratulations! You've guessed the secret number {secret} in {attempts} attempts.")
    if guess != secret and attempts == 7:
        print(f"Sorry you lose. The secret number was {secret}.")