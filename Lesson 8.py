users = {"login1":"passw1", "login2":"passw2", "login3": "passw3"}
# print(users)
# users["login1"] = "val1"
print(users)


print("1. Вхід\n2. Реєстрація")
choice = int(input("Вибір: "))
if choice == 1:
    login = input("Login: ")
    if login in users.keys():
        password = input("Password: ")
        if users[login] == password:
            print("Доступ дозволено")
        else:
            print("Доступ заборонено")
    else:
        print("Логін відсутній")
elif choice == 2:
    pass #t_o_d_o
else:
    print("Вихід")

