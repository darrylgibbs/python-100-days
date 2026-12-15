# Password Generator

import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm','n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M','N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# Hard Version
# Generate the password in a completely random way from the 3 lists above
# EXTRA: Request how many characters the user would like

print('''
#######################################################################

                MY BLOODY AMAZING PASSWORD GENERATOR

#######################################################################
''')

pass_length_required = int(input("How many characters should your random password be? "))

final_password = ""

# Version 1
# all_characters = []
# all_characters.extend(letters)
# all_characters.extend(numbers)
# all_characters.extend(symbols)

# for i in range(0, pass_length_required):
#     final_password += random.choice(all_characters)


# Version 2 - without joining lists
for i in range(0, pass_length_required):
    final_password += random.choice(random.choice([letters, numbers, symbols]))


print(final_password)