# for i in range(10):
#     print("mama")

# s = 0
# mag = int(input("Скільки є магазинів: "))
# for i in range(mag):
#     h = int(input(f"Введіть кількість холодильників в магазині №{i+1}: "))
#     s += h
# print(f"Всього холодильників - {s} од")


# s = 0
# mag = int(input("Скільки є магазинів: "))
# for i in range(mag):
#     h = int(input(f"Введіть кількість холодильників в магазині №{i+1}: "))
#     if h > 1000:
#         s += 1
# print(f"Всього магазинів, де є більше 1000 холодильників - {s} од")

n = int(input("Введіть число: "))
for i in range(1, 11):
    print(f"{n} x {i} = {i * n}")