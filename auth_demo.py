users = {"admin": "123456", "student": "pass2026"}

login = input("Логин: ").strip()
password = input("Пароль: ").strip()

if users.get(login) == password:
    print(f"Доступ разрешён. Добро пожаловать, {login}!")
else:
    print("Ошибка: неверный логин или пароль.")
