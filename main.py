import random
random_signs = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%&*"
password = ""
passordlengde = int(input("hvor langt skal passordet være?"))
for sign in range(passordlengde):
    password = password + random.choice(random_signs)
print(password)