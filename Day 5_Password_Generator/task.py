import random

letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

len_l=len(letters)
len_s =len(symbols)
len_n = len(numbers)

password =""
pass_len = nr_numbers + nr_letters + nr_symbols
idx =0
while idx<pass_len:
    ch = random.randint(0,2)

    if ch==0:
        password+=random.choice(letters)
        idx+=1
    elif ch == 1:
        password += random.choice(numbers)          # numbers[random.randint(0,len_n-1)]
        idx+=1
    elif ch==2:
        password += random.choice(symbols)          # symbols[random.randint(0,len_s-1)]
        idx += 1

print(f"The password is : {password}")
