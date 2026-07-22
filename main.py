import random
random_signs = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%&*"
password = ""
while True:
    try:
        passordlengde = int(input("hvor langt skal passordet være?"))
        break
    except ValueError:
        print("Du må skrive et tall")
for sign in range(passordlengde):
    password = password + random.choice(random_signs)
print(password)