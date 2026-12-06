# a = 5
# while a > 0:
#     print(a)
#     a -= 1

# a = 1
# while True:
#     print(a)
#     a += 1
#     if a == 5:
#         break

# while True:
#     h = int(input("Скільки зараз годин (0-23): "))
#     if h >= 0 and h < 24:
#         break
# print(f"Молодець! Ти ввів {h} годин")

import random
sproba = 0
rnd = random.randint(1, 1000)
while True:
    num = int(input("Введіть число: "))
    sproba += 1
    if num == rnd:
        print("Ура ви вгадали!")
        break
    elif num > rnd:
        print("Моє число меньше")
    else:
        print("Моє число більше")
print(f"Всього {sproba} спроб")

# легкий   1-10
# середній 1-100
# важкий   1-1000
