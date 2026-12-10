print(
    "\n"
    "W E L C O M E  T O  T R E A S U R E  I S L A N D \n \n"
    "Your mission is to find the treasure.")

choice_1 = input('''
    You've just entered the island and found the primary path. You get to a crossroads, and need to go left or right. 
    
    Which way will you turn? left, right or something else?: 
    ''')

if choice_1 == 'left':
    print('''
    You keep trudging through the forest and tripping over rocks and such.

    Eventually you find yourself at a river crossing. You see some pretty big trout jumping around in the river. Kinda scary looking.
    ''')
    choice_2 = input("What do you do? Swim across the river and face the huge trout, or wait it out? \n swim or wait?: ")

    if choice_2 == 'wait':
        print('''
        Waiting was a smart choice. The last person who crossed the river with the big trout bouncing got mauled.

        Anyway, you get across the river, walk some more and find a cabin.  But there are 3 front doors: Red, yellow and blue.
        ''')

        choice_3 = input("Which door do you go through? Red, yellow, blue or something else?")

        if choice_3 == 'red':
            print("Burned by fire. Game over.")
        if choice_3 == 'yellow':
            print("You win!")
        if choice_3 == 'blue':
            print("Eaten by beasts. Game over.")
        if not choice_3 == 'red' or 'yellow' or 'blue':
            print("Game over.")

    else:
        print('''
        Attacked by trout!

        Game over!
        ''')

else:
    print('''
    You've fallen into a hole.

    Game over!
    ''')    