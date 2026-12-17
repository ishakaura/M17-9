
import random

print("PICK A SHIRT PROGRAM")

shirts = ["Red", "Blue", "Green", "Yellow", "Black", "White"]

print("Available Shirts:")
for shirt in shirts:
    print(shirt)

pick = random.choice(shirts)

print("\nComputer picked:", pick)
