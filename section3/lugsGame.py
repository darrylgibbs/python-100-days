import sys
print(r"""
+--------------------------------------+
|                                      |
|         DO YOU LUGS, EK SE?          |
|                                      |
|               ______                |
|          ____/|_||_\`.__             |
|         / _          _ \             |
|        |_/ \________/ \_|            |
|          O          O                |
|                                      |
+--------------------------------------+
""")

# flow chart inspiration: https://viewer.diagrams.net/index.html?highlight=0000ff&edit=_blank&layers=1&nav=1&title=Treasure%20Island%20Conditional.drawio#Uhttps%3A%2F%2Fdrive.google.com%2Fuc%3Fid%3D1oDe4ehjWZipYRsVfeAx2HyB7LCQ8_Fvi%26export%3Ddownload#%7B%22pageId%22%3A%22C5RBs43oDa-KdzZeNtuy%22%7D

print("Welcome to Lugs Madir! But do you think you belong here with the cuzzies and the stekkies? Let's see!!")
dont_belong = "Vai bru!! Why you turning salt for me here with answers like that!"

question_1 = input(
    "\n"
    "You drive a stock MK1 GTI and you're given a free level 1 upgrade: Do you choose: \n" 
    "A) a free flow kit? \n"
    "B) drop suspension and low-pro 17s?\n" 
    "What do you choose, Madir?: ")
if question_1 == 'B':
    print("This Mari understands the stekkies! Next question!")
else:
    print(dont_belong)
    sys.exit()

question_2 = input(
    "\n"
    "You MK1 Golf now has a Nitrous Kit and the ECU is tuned for maximum attack!! When dicing with the owens from Wenties, do you: \n"
    "A) Drop the NOS when in top gear and leave dat o puzzling. \n"
    "B) Double clutch through to 4th and then dalla the NOS, changing into 5th while smashing it still. \n"
    "What you gonna do outie?: ")

if question_2 == 'A':
    print("This cake lightie knows how to run that Golf meeeeeeeeennn!!! Final question!")
else:
    print(dont_belong)
    sys.exit()

question_3 = input(
    "\n"
    "You finally buy the BOSS of cars! BMW M3 E32.  What do you do? \n"
    "A) Leave it stock. This madir is a classic ek se! \n"
    "B) Dalla 1 times DSW dustbin sized turbo on that madir! \n"
    "C) Chip 'n tune that thing and dalla 21s! \n"
    "So, what's it gonna be??? Lugs or excommunicated from Temple?: ")

if question_3 == 'A':
    print("Get this o a quarter mutton and sambles!! You win!! One of us!!")
if question_3 == 'B':
    print("Check this porridge o here men... Got crown for an E32 and tunes like this??? Gone!!")
if question_3 == 'C':
    print("Only a bread o has money and stupidity to destroy a classic. Take your pie and VAI!!!")
if question_3 == '':
    print("Madir can't answer a simple question. Trap home ek se.")