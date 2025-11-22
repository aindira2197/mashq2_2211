import random
import string

#1-misol
print(random.randint(1, 6))

#2-misol
print(random.randint(1000, 9999))

#3-misol
lst = [1, 2, 3, 4, 5, 6]
print(random.sample(lst, 2))

#4-misol
n = random.randint(0, 100)
print("Son:", n)
print("Juft" if n % 2 == 0 else "Toq")

#5-misol
word = "".join(random.choice(string.ascii_lowercase) for _ in range(10))
print(word)

#6-misol
n = random.randint(1, 100)
print("Son:", n)
if n > 50:
    print("katta")

#7-misol
print(random.choice(["heads", "tails"]))

#8-misol
n = random.randint(1, 20)
print("Son:", n)
print("Bo‘linadi" if n % 3 == 0 else "Bo‘linmaydi")

#9-misol
lst = [10, 20, 30, 40, 50]
el = random.choice(lst)
lst.remove(el)

print("Tanlangan:", el)
print("Qolgan ro‘yxat:", lst)

#10-misol

n = random.randint(1, 1000)
print("Son:", n)
print("Kvadrati:", n ** 2)

