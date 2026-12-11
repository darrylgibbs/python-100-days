import random

friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]

# Option 1
# works but limited to fixed, known length
#random_number = random.randint(0, 4)
#print(friends[random_number])

# Option 2
print(random.choice(friends))