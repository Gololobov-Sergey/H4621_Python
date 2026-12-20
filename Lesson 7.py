# a = int(input("Введіть число a: "))
# b = int(input("Введіть число b: "))
# c = int(input("Введіть число c: "))
# d = int(input("Введіть число d: "))
# sum = 0
# for i in range(4):
#     if a > 0:
#         sum += 1
# print(sum)

# num = [1,2,4,6,9,3,4,65,8,9,8,6,4,3,3,5,7,9,2,3,4,6,7,9,9,87,6,54,3,23,4,56,7,89,0,9,8,76,54,3,45,6,7,8,9]
#
# count = 0
# for i in range(len(num)):
#     if num[i] % 2 == 0:
#         count += 1
# print(count)


# list1 = [123, "mama", True, 125.35]
# for el in list1:
#     print(el)

# users = ["Artem", "Bogdan", "Artem", "Valery", "Mark", "Kostyantyn", "Artem", "Dmytro", "Veronika", "Pavlo"]
#
# list1.append("Artem")
# list1.append("Dmytro")
# list1.insert(0, "Veronika")
# list1.append("Pavlo")

# print("Group H4621")
# for name in list1:
#     print(name)

# print("Artem -", list1.count("Artem"))

# list1.pop(1)
# list1.pop()
# list1.remove("Artem")
# list1.sort()
# print(list1)
# print(list1.index("Dmytro"))
# list1.reverse()
# list1.clear()
# list1.extend(["User1", "User2"])
# print(list1)

users = ["Artem", "Bogdan", "Artem", "Valery", "Mark", "Kostyantyn", "Artem", "Dmytro", "Veronika", "Pavlo"]
name = input("Enter name: ")
# user = False
# for el in users:
#     if el == name:
#         user = True
#         break
# if user == True:
#     print("Welcome")
# else:
#     print("Dostup zaboroneno")


if name in users:
    print("Welcome")
else:
    print("Dostup zaboroneno")