import random
random_signs = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!@#$%&*"
def generate_password(length):
    password = ""
    for sign in range(passordlengde):
        password = password + random.choice(random_signs)
    return password
while True:
    try:
        passordlengde = int(input("hvor langt skal passordet være?"))
        break
    except ValueError:
        print("Du må skrive et tall")
print(generate_password(passordlengde))