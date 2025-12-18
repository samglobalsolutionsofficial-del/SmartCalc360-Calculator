
print('\n\t<<<<<...CALCULATOR...>>>>>')
print('\t--------------------------\n')

import re

# Define Functions
def add():
    num_1 = float(input('Enter first number for addition: '))
    num_2 = float(input('Enter second number for addition: '))
    add1 = num_1 + num_2
    print(f'Result: {add1}')

def subtract():
    num_1 = float(input('Enter first number for subtraction: '))
    num_2 = float(input('Enter second number for subtraction: '))
    sub1 = num_1 - num_2
    print(f'Result: {sub1}')

def floor_division():
    num_1 = float(input('Enter first number for floor-division: '))
    num_2 = float(input('Enter second number for floor-division: '))
    divf1 = num_1 // num_2
    print(f'Result: {divf1}')

def divide():
    num_1 = float(input('Enter first number for division: '))
    num_2 = float(input('Enter second number for division: '))
    div1 = num_1 / num_2
    print(f'Result: {div1}')

def multiple():
    num_1 = float(input('Enter first number for multiplication: '))
    num_2 = float(input('Enter second number for multiplication: '))
    mul1 = num_1 * num_2
    print(f'Result: {mul1}')

def square():
    num_1 = float(input('Enter number for square: '))
    pow1 = num_1 ** 2
    print(f'Result: {pow1}')

def modulus():
    num_1 = float(input('Enter first number for modulus: '))
    num_2 = float(input('Enter second number for modulus: '))
    mod1 = num_1 % num_2
    print(f'Result: {mod1}')

def expression():
    user_expression = input('Enter the Expression: ')
    pattern = r'^[\d\s\+\-\*/%\.()\{\}]*$'
    if re.fullmatch(pattern , user_expression):
        print(eval(user_expression))
    else:
        print('Only use maths operators and numbers')

def tabuler():
    num = int(input('Enter the number of table: '))
    print(f'\n\t\tTable Of {num}')
    print(f'\t\t----------')
    for number in range(1 , 11):
        table_pattern = f'{num} X {number} = {num * number}'
        print(table_pattern)

def cubic():
    num = float(input('Enter number for cube: '))
    cubic1 = num ** 3
    print(f'Result: {cubic1}')

def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num - 1)

def fibonacci(num1):
    if num1 == 0:
        return 0
    elif num1 == 1:
        return 1
    else:
        return fibonacci(num1 - 1)  + fibonacci(num1 - 2)

while True:

    try:
        user = input('What you want to do: ').lower().strip()

        if user in ['+' , 'add' , 'addition' , 'sum' , 'plus' , 'combine' , 'increase' , 'total']:
            add()
        elif user in ['-' , 'sub' , 'subtract' , 'subtraction' , 'minus' , 'difference' , 'remove' , 'deduct']:
            subtract()
        elif user in ['*' , 'x' , 'X' , 'mul' , 'multiply' , 'multiplication' , 'product' , 'times']:
            multiple()
        elif user in ['/' , 'div' , 'divide' , 'division' , 'quotient']:
            divide()
        elif user in ['**' , '^' , 'pow' , 'power' , 'exponent' , 'exp' , 'exponentiation' , 'square']:
            square()
        elif user in ['//' , 'floor' , 'floordiv' , 'floordivide' , 'intdiv' , 'integer division' , 'intdivison'] :
            floor_division()
        elif user in ['table' , 'tabuler' , 't' , 'tables']:
            tabuler()
        elif user in ['%' , 'mod' , 'modulo' , 'modulus' , 'remainder']:
            modulus()
        elif user in ['cube' , 'cubic']:
            cubic()
        elif user in ['factorial' , 'factorial number' , 'fac']:
            num = int(input('Enter number for factorial: '))
            print(f'Result: {factorial(num)}')
        elif user in ['fib' , 'fibo' , 'fibonacci' , 'fibonacci sequence']:
            num1 = int(input('Enter number for fibonacci: '))
            print(f'Result: {fibonacci(num1)}')
        elif user in ['exit' , 'quit' , 'q' , 'close' , 'stop'   , 'end' , 'bye' , 'leave' , 'break'] :
            print('Program is Completed...')
            break
        elif user in ['expression' , 'expr' , 'calc' , 'calculate' , 'evaluate' , 'eval' , 'math' , 'formula' , 'equation' , 'full' , 'complex' , 'advanced'] :
            expression()
        elif user in ['help' , 'h' , '?' , 'info' , 'about' , 'instruction' , 'manual' , 'howto' , 'guide' , 'usage']:
           print('\t\tWELCOME TO CALC!')
           print('\t\t-----------------')
           print('''
Here's How Can You Use Me:
1 ---> Choose An Operation by typing a symbol 
like + or a word like add to add numbers.
2 ---> You can also type full math expression 
like 2 + 3 * (4 - 1) and it will solve it for you!
Just type expression to start.
3 ---> To enter numbers, just type them 
normally -- decimals like 3.5 work too!
4 ---> Need Help?
Type help anytime to see these instructions again.
5 ---> When you want to stop, type exit or quit.
6 ---> Have fun with math and try different things!
If something looks wrong, just try again
I'm here to help.
Author: Sameer Khan
Email: SamGlobalSolutions.official@gmail.com
VERSION 1.0
           \nHAPPY CALCULATING!''')
        else:
            print('Invalid Input!')
    except Exception as error1 :
        print(f'Error: {str(error1)}')
    print('\nNext...')





