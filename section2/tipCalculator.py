print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? "))
tip_percentage = int(input("How much tip would you like to give? 10, 12 or 15 percent? "))
total_people = int(input("How many people to split the bill? "))

person_split = round(((total_bill * (1 + (tip_percentage / 100))) / total_people), 2)

# tip_as_percent = tip_percentage / 100
# total_tip_amount = total_bill * tip_as_percent
# bill = total_bill + total_tip_amount
# person_split = round(bill / total_people)

print(f"Each person should pay: R${person_split}")

