import random
import string
letters = ''.join(random.choices(string.ascii_uppercase, k=3))
digits = ''.join(random.choices(string.digits, k=3))

special = ''.join(random.choices('!@#$%^&*', k=2))
password_list = list(letters + digits + special)

random.shuffle(password_list)
password = ''.join(password_list)

print(password)