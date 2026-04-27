a  = float(input('a:'))
op = input('op:')
b  = float(input('b:'))
if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/' and b != 0:
    print(a / b)
else:
    print('Invalid input')
