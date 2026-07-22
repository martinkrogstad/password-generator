import random
random_signs = "123456789abcdefghijklmnopqrstuvwxyz"
password = ""
for sign in range(8):
    password = password + random.choice(random_signs)
print(password)