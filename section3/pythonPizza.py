import sys

print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepporoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")
bill = 0

# todo: work out how much they need to pay based on their size choice
## pricing: S = $15, M = $20, L = $25
if size == 'S':
    bill += 15
elif size == 'M':
    bill += 20
elif size =='L':
    bill += 25
else:
    print("You made an error in choice. This will exit now.")
    sys.exit()

# todo: work out how much to add to their bill based on their pepperoni choice
## pricing: S = +$2, M/L = +$3
if pepperoni == 'Y' and size == 'S':
    bill += 2
if pepperoni == 'Y' and (size == 'M' or size == 'L'):
    bill += 3
# else:
#     bill += 3

# todo: work out their final amount based on whether they want extra cheese
## pricing: any size = $1
if extra_cheese == 'Y':
    bill += 1

print(f"Your final bill is: ${bill}")