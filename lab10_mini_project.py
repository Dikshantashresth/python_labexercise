def add_student():
    name  = input('Name : ')
    roll  = input('Roll : ')
    marks = input('Marks: ')
    with open('students.txt', 'a') as f:
        f.write(f'{name},{roll},{marks}\n')
    print('[Record added successfully]')


def display_students():
    try:
        with open('students.txt', 'r') as f:
            records = f.readlines()
        if not records:
            print('No records found.')
            return
        print(f'{"Name":<20}{"Roll":<12}{"Marks"}')
        print('-' * 38)
        for r in records:
            n, ro, m = r.strip().split(',')
            print(f'{n:<20}{ro:<12}{m}')
    except FileNotFoundError:
        print('No data file found.')


while True:
    print('\n=== Student Management System ===')
    print('1. Add Student')
    print('2. Display Students')
    print('3. Exit')
    ch = input('Choice: ')
    if   ch == '1': add_student()
    elif ch == '2': display_students()
    elif ch == '3': print('Goodbye!'); break
    else:           print('Invalid choice, try again.')
