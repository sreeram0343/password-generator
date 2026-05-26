import random

import string

def generate_password(length):
    
    letters = string.ascii_letters

    digits = string.digits

    symbols = string.punctuation


    all_characters = letters + digits + symbols

    

    password = ''.join(random.choice(all_characters)for i in range(length))


    return password


length = int(input("Enter the length of password: "))
             
generate_password = generate_password(length)

print("Generated Password : ", generate_password)