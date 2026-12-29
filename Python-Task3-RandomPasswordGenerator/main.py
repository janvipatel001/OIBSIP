import random
import string
print("===== RANDOM PASSWORD GENERATOR =====")
length = int(input("Enter password length:"))
characters = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.choice(characters) for _ in range(length))
print("Your generated password is:",password)
print("Thank you for using Random PasswordGenerator!")
