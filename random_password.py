import random
import string

def password(length=16):
    character = string.ascii_letters + string.octdigits
    password = ''.join(random.choice(character) for _ in range(length))
    return password

length = int(input("Enter the password length: "))
password = password(length)
print("\n Your Secure Password = ",password)