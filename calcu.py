
print('\n\t<<<<<...CALCULATOR...>>>>>')
print('\t--------------------------\n')

import re
import argparse

# Convert the program into the real world CLI tool
parser = argparse.ArgumentParser('Calculator-App')
parser.add_argument('Commands' , choices=['add' , 'subtract' , 'floor division' , 'division' ,
                                          'multiply' , 'square' , 'modulus' , 'expression' , 'table' ,
                                          'factorial' , 'fibonacci' , 'cubic' , 'help'],
                    help='Available Commands')
args = parser.parse_args()
# Define Functions

# Add function to add two numbers
def add():
    num_1 = float(input('Enter first number for addition: '))
    num_2 = float(input('Enter second number for addition: '))
    add1 = num_1 + num_2
    print(f'{num_1} + {num_2}')
    print(f'Result: {add1}')

# Subtract function to subtract two numbers
def subtract():
    num_1 = float(input('Enter first number for subtraction: '))
    num_2 = float(input('Enter second number for subtraction: '))
    sub1 = num_1 - num_2
    print(f'{num_1} - {num_2}')
    print(f'Result: {sub1}')

# Floor-Division function to divide two numbers without decimal points
def floor_division():
    num_1 = float(input('Enter first number for floor-division: '))
    num_2 = float(input('Enter second number for floor-division: '))
    divf1 = num_1 // num_2
    print(f'{num_1} // {num_2}')
    print(f'Result: {divf1}')

# Divide function to divide two numbers
def divide():
    num_1 = float(input('Enter first number for division: '))
    num_2 = float(input('Enter second number for division: '))
    div1 = num_1 / num_2
    print(f'{num_1} / {num_2}')
    print(f'Result: {div1}')

# multiply function to multiply two numbers
def multiple():
    num_1 = float(input('Enter first number for multiplication: '))
    num_2 = float(input('Enter second number for multiplication: '))
    mul1 = num_1 * num_2
    print(f'{num_1} * {num_2}')
    print(f'Result: {mul1}')

# square function to give the square of given number
def square():
    num_1 = float(input('Enter number for square: '))
    pow1 = num_1 ** 2
    print(f'{num_1} ** 2')
    print(f'Result: {pow1}')

# modulus function to give the reminder of two numbers
def modulus():
    num_1 = float(input('Enter first number for modulus: '))
    num_2 = float(input('Enter second number for modulus: '))
    mod1 = num_1 % num_2
    print(f'{num_1} % {num_2}')
    print(f'Result: {mod1}')

# expression function which takes multiple numbers and operators for calculation
def expression():
    user_expression = input('Enter the Expression: ')
    pattern = r'^[\d\s\+\-\*/%\.()\{\}]*$'
    if re.fullmatch(pattern , user_expression):
        print(f'{user_expression}')
        print(eval(user_expression))
    else:
        print(f'{user_expression}')
        print('Only use maths operators and numbers')

# tabular function which create a given number table
def tabular():
    num = int(input('Enter the number of table: '))
    print(f'\n\t\tTable Of {num}')
    print(f'\t\t----------')
    for number in range(1 , 11):
        table_pattern = f'{num} X {number} = {num * number}'
        print(table_pattern)

# cubic function to give the cube of given number
def cubic():
    num = float(input('Enter number for cube: '))
    cubic1 = num ** 3
    print(f'{num} ** 3')
    print(f'Result: {cubic1}')

# factorial function to give the factorial number of given number
def factorial(num):
    if num == 0 or num == 1:
        return 1
    else:
        return num * factorial(num - 1)

# fibonacci function to give the fibonacci number of given number
def fibonacci(num1):
    if num1 == 0:
        return 0
    elif num1 == 1:
        return 1
    else:
        return fibonacci(num1 - 1)  + fibonacci(num1 - 2)

try:

    if args.Commands in ['+' , 'add' , 'addition' , 'sum' , 'plus' , 'combine' , 'increase' , 'total']:
        add()
    elif args.Commands in ['-' , 'sub' , 'subtract' , 'subtraction' , 'minus' , 'difference' , 'remove' , 'deduct']:
        subtract()
    elif args.Commands in ['*' , 'x' , 'X' , 'mul' , 'multiply' , 'multiplication' , 'product' , 'times']:
        multiple()
    elif args.Commands in ['/' , 'div' , 'divide' , 'division' , 'quotient']:
        divide()
    elif args.Commands in ['**' , '^' , 'pow' , 'power' , 'exponent' , 'exp' , 'exponentiation' , 'square']:
        square()
    elif args.Commands in ['//' , 'floor' , 'floordiv' , 'floor division' , 'intdiv' , 'integer division' , 'intdivison'] :
        floor_division()
    elif args.Commands in ['table' , 'tabular' , 't' , 'tables']:
        tabular()
    elif args.Commands in ['%' , 'mod' , 'modulo' , 'modulus' , 'remainder']:
        modulus()
    elif args.Commands in ['cube' , 'cubic']:
        cubic()
    elif args.Commands in ['factorial' , 'factorial number' , 'fac']:
        num = int(input('Enter number for factorial: '))
        print(f'factorial of {num}')
        print(f'Result: {factorial(num)}')
    elif args.Commands in ['fib' , 'fibo' , 'fibonacci' , 'fibonacci sequence']:
        num1 = int(input('Enter number for fibonacci: '))
        print(f'fibonacci of {num1}')
        print(f'Result: {fibonacci(num1)}')
    elif args.Commands in ['expression' , 'expr' , 'calc' , 'calculate' , 'evaluate' , 'eval' , 'math' , 'formula' , 'equation' , 'full' , 'complex' , 'advanced'] :
        expression()
    elif args.Commands in ['help' , 'h' , '?' , 'info' , 'about' , 'instruction' , 'manual' , 'howto' , 'guide' , 'usage']:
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

    # handle exceptions
except Exception as error1 :
    print(f'Error: {str(error1)}')






