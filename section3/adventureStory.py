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
dont_belong = 'Vai bru!! Why you turning salt for me here with answers like that!'

question_1 = input("You drive a stock MK1 GTI and you're given a free level 1 upgrade: Do you choose: \n A) a free flow kit? \n B) drop suspension and low-pro 17s? \n What do you choose, Madir?: ")
if question_1 == 'A':
    print(dont_belong)
else:
    print("This Mari understands the stekkies! Next question!")