import random
tries = 0


print("welcome to guess the number game!")
secret_number = random.randint(1, 100)

while True:
    guess = int(input("enter your guess (between 1 and 100). u have eight tries: "))
    tries += 1
    if guess == secret_number:
        print(f"congratulations! u found the secret number {secret_number} in {tries} tries.")
        break
    elif guess < secret_number:
        print("too low! try again. u have tries left.")
    else:
        print("too high! try again. u have tries.")
    if tries >= 8:
        print(f"sorry, u have used all your tries. the secret number was {secret_number}.")
        break
  
