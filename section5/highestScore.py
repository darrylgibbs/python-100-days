student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86]

max_number = 0

for i in student_scores:
    if max_number < i:
        max_number = i
print(max_number)