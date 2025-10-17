import random
a="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
s = int(input("Введите длину пароля"))
f=" "
for i in range(s):
    symb = random.choice(a)
    f += symb
    


print(f)
