import random
random_signs = "123456789abcdefghijklmnopqrstuvwxyz"
password = ""
passordlengde = int(input("hvor langt skal passordet være?"))
for sign in range(passordlengde):
    password = password + random.choice(random_signs)
print(password)