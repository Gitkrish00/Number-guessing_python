import time
import random

print("Hey Welcome to my Game. Number Guessing")
print("Press Small or Capital N to exit the game")
time.sleep(2)

computer = random.randint(1, 100)
count = 0

while True:
  user = input("Enter a number between (1-100):")
  if user.lower() == 'n':
      print("Game Quit!")
      break

  try:
        user = int(user)
        count += 1
  except ValueError:
        print("Invalid Choice! Please enter a valid number")
        continue

  if user == computer:
        print(f"You guessed the correct number in {count} guesses!")
        break

  elif user > computer:
        print("Your guess is too high")
  elif user < computer:
        print("Your guess is too low")

print("Thank you for playing!")
