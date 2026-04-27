m = int(input('Marks: '))
if m >= 90:
    grade = 'A+'
elif m >= 80:
    grade = 'A'
elif m >= 70:
    grade = 'B'
elif m >= 60:
    grade = 'C'
else:
    grade = 'F'
print('Grade:', grade)
