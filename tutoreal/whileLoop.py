"""A while loop is a fundamental programming structure that tells your computer:
 "Keep repeating this block of code as long as this specific condition remains true."""

name = input("Enter your name : ")
age = int(input("Enter your age : "))

while name == (""):
    print("You haven't type anything")
    name = input("Enter your name : ")
print(f"Hi {name}")


while age < 0:      # if age is lower than 0 this condition is true so it repeat
    print("You'r age can't be negative")
    age = int(input("Enter your age : "))
print(f"Your age is {age}")


food = input("Enter your favorite food (press 'q' for quit): ")
print(f"You'r favorite food is {food}")

while food != "q":# Use `food == "q"` instead of `not food != "q"` ! + = = !=
    food = input("type another food you like to eat (press 'q' for quit): ")
    print(f"you like to eat {food}")

num = int(input("Enter a number between 1 - 10 :"))

while num < 1 or num > 10:
    print(f"{num} is invalid")
    num = int(input("Enter a number between 1 - 10 again : "))

print(f"your number is {num}")
