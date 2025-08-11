import inflect
import random
from pyfiglet import Figlet

p = inflect.engine()
figlet = Figlet()
figlet.getFonts()

def main():

    welcome()

    while True:
        choice = input('''Please enter choice ('+ for addition', '- for subtraction', '/ for division',
'* for multiplication', '** for power'): ''')

        if choice in ['+', '-', '/', '*', '**']:
            print()
            num1 = float(input("Enter 1st number: "))
            num2 = float(input("Enter 2nd number: "))

            if choice == "+":
                print(num1, "+", num2, "=", add(num1, num2))
                words = p.number_to_words(add(num1, num2))
                print(words.title())
            elif choice == '-':
                print(num1, "-", num2, "=", subtract(num1, num2))
                words = p.number_to_words(subtract(num1, num2))
                print(words.title())
            elif choice == '*':
                print(num1, "*", num2, "=", multiply(num1, num2))
                words = p.number_to_words(multiply(num1, num2))
                print(words.title())
            elif choice == '**':
                print(num1, "**", num2, "=", power(num1, num2))
                words = p.number_to_words(power(num1, num2))
                print(words.title())
            elif choice == '/':
                if num2 == 0:
                    print("Divide by Zero_Error")
                else:
                    print(num1, "/", num2, "=", divide(num1, num2))
                    words = p.number_to_words(divide(num1, num2))
                    print(words.title())

            exit_calc = input("Continue? (Yes/No): ").lower()
            if exit_calc == "no" or exit_calc == "n":
                messages = ["See you later.", "Good Bye", "See ya!"]
                print(figlet.renderText(random.choice(messages).title()))
                break
            elif exit_calc == "yes" or exit_calc == "y" :
                 continue
            else:
                print("Invalid Input")
                break
def welcome():
    print('''Welcome to my Simple Calculator Program''')

def add(x, y):
    return x + y
def subtract(x, y):
    return x - y
def multiply(x, y):
    return x * y
def power(x, y):
    return x ** y
def divide(x, y):
    return x / y

if __name__ == "__main__":
    main()