principal = 0
interest = 0
time = 0

# Compunt interest = P(1 + r/n)^t

"""while principal <= 0:
    principal = float(input("Enter Principal Balance :"))
    if principal <= 0:
        print("Principal can't be less than or equal to 0")

while interest <= 0:
    interest = float(input("Enter interest Rate :"))
    if interest <= 0:
        print("interest can't be less than or equal to 0")

while time <= 0:
    time = float(input("Enter How many time (in Years) :"))
    if time <= 0:
        print("time can't be less than or equal to 0")"""


while True:
    principal = float(input("Enter Principal Balance :"))
    if principal <= 0:
        print("Principal can't be less than or equal to 0")
    else:
        break

while True:
    interest = float(input("Enter interest Rate :"))
    if interest <= 0:
        print("interest can't be less than or equal to 0")
    else:
        break

while True:
    time = float(input("Enter How many time (in Years) :"))
    if time <= 0:
        print("time can't be less than or equal to 0")
    else:
        break

finalAmount = principal * pow((1 + interest / 100 ) , time)
print(f"Final amount after {time} years is ${finalAmount:.2f}")
