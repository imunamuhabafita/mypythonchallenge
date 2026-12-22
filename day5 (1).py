# random password generator 
import random
letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
]


symbol = [
    '!', '@', '#', '$', '%', '^', '&',
    '*', '(', ')', '-', '_', '+', '=',
    '[', ']', '{', '}', ';', ':', "'",
    '"', ',', '.', '<', '>', '?', '/', '\\',
    '|', '~', '`'
]


digits = [
    '0', '1', '2', '3', '4',
    '5', '6', '7', '8', '9'
]

password=" "

letter=int(input("how many letters do you want in your password? "))
symbols=int(input("how many symbols do you want in your password? "))
numbers=int(input("how many numbers do you want in your password? "))
for _  in range(letter):
     password += random.choice(letters)
for _ in range(symbols):
     password += random.choice(symbol)
for _ in range(numbers):
     password += random.choice(digits)
random.shuffle(password)
your_password=" "
for char in password:
    your_password+=char
print(f"here is your newly generated password{your_password}is:- ")