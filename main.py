import random
import string # "string.ascii_letters" include a-z, A-Z

letters = string.ascii_letters
numbers = string.digits
symbols = "!@#$%^&*+-"

print("\nWELCOME TO THE FINAL pyPASSWORD GENERATOR! \n")

nr_letters = int(input("How many letters do you want? "))
nr_numbers = int(input("How many numbers do you want? "))
nr_symbols = int(input("How many symbols do you want? "))

chosen_letters = random.choices(letters, k=nr_letters)
chosen_numbers = random.choices(numbers, k=nr_numbers)
chosen_symbols = random.choices(symbols, k=nr_symbols)

password_list = chosen_letters + chosen_numbers + chosen_symbols # Join everything in a list

random.shuffle(password_list) # Shuffle everything

output = "".join(password_list)

print("\nYour pyPASSWORD IS: ", output)

