import random

secret = random.randint(1, 20)
print("Guess a number between 1 and 20")

while True:
    guess = int(input("Your guess: "))
    if guess == secret:
        print("Correct! The number was", secret)
        break
    elif guess < secret:
        print("Too low")
    else:
     print("Too high")
    