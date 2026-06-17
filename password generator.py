import random

# Characters to use in the password
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

# Get password length from user
length = int(input("Enter password length: "))

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)