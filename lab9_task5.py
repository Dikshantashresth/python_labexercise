with open('students.txt', 'w') as f:
    f.write('Dikshanta,AI,90\nJohn,AI,85\n')

with open('students.txt', 'r') as f:
    for line in f:
        print(line.strip())
