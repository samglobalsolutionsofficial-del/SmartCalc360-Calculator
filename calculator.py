
print('\n\t<<<<<...CALCULATOR...>>>>>')
print('\t--------------------------\n')
import re

# Define Functions
def add(num_1 , num_2):
    add1 = num_1 + num_2
    print(f'Result: {add1}')
def subtract(num_1 , num_2):
    sub1 = num_1 - num_2
    print(f'Result: {sub1}')
def multiple(num_1 , num_2):
    mul1 = num_1 * num_2
    print(f'Result: {mul1}')
def divide(num_1 , num_2):
    div1 = num_1 / num_2
    print(f'Result: {div1}')
def floor_division(num_1 , num_2):
    divf1 = num_1 // num_2
    print(f'Result: {divf1}')
def power(num_1 , num_2):
    pow1 = num_1 ** num_2
    print(f'Result: {pow1}')
def modulus(num_1 , num_2):
    mod1 = num_1 % num_2
    print(f'Result: {mod1}')
def expression():
    user_expression = input('Enter the Expression: ')
    pattern = r'^[\d\s\+\-\*/%\.()\{\}]*$'
    if re.fullmatch(pattern , user_expression):
        print(eval(user_expression))
    else:
        print('Only use maths operators and numbers')
def tabuler(num):
    print(f'\n\t\tTable Of {num}')
    print(f'\t\t----------')
    for number in range(1 , 11):
        table_pattern = f'{num} X {number} = {num * number}'
        print(table_pattern)
while True:

    try:
        user = input('What you want to do: ').lower().strip()

        if user in ['+' , 'add' , 'addition' , 'sum' , 'plus' , 'combine' , 'increase' , 'total']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            add(num_1 , num_2)
        elif user in ['-' , 'sub' , 'subtract' , 'subtraction' , 'minus' , 'difference' , 'remove' , 'deduct']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            subtract(num_1 , num_2)
        elif user in ['*' , 'x' , 'X' , 'mul' , 'multiply' , 'multiplication' , 'product' , 'times']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            multiple(num_1 , num_2)
        elif user in ['/' , 'div' , 'divide' , 'division' , 'quotient']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            divide(num_1 , num_2)
        elif user in ['**' , '^' , 'pow' , 'power' , 'exponent' , 'exp' , 'exponentiation']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            power(num_1 , num_2)
        elif user in ['//' , 'floor' , 'floordiv' , 'floordivide' , 'intdiv' , 'integer division' , 'intdivison'] :
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            floor_division(num_1 , num_2)
        elif user in ['table' , 'tabuler' , 't' , 'tables']:
            tabuler(int(input('Enter the number of table: ')))
        elif user in ['%' , 'mod' , 'modulo' , 'modulus' , 'remainder']:
            num_1 = float(input('Enter the first number: '))
            num_2 = float(input('Enter the second number: '))
            modulus(num_1 , num_2)
        elif user in ['exit' , 'quit' , 'q' , 'close' , 'stop'   , 'end' , 'bye' , 'leave' , 'break'] :
            print('Program is Completed...')
            break
        elif user in ['expression' , 'expr' , 'calc' , 'calculate' , 'evaluate' , 'eval' , 'math' , 'formula' , 'equation' , 'full' , 'complex' , 'advanced'] :
            expression()
        elif user in ['help' , 'h' , '?' , 'info' , 'about' , 'instruction' , 'manual' , 'howto' , 'guide' , 'usage']:
           print('\t\tWELCOME TO CALCU!')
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





