import random
target=random.randint(1,100)
while True:
        guess =int(input("Your guess: "))
        if guess == target:
            print("You got it!")
            break
        elif guess > target:
            print("Too low!")
        else:
            print("Too high!")