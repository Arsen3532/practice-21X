import json

tasks = []
while True:
    c = input("\n1-Добавить 2-Список 3-Сохранить 4-Выход: ")
    if c == "1":
        # Баг 1: нет проверки на пустой ввод и лишние пробелы
        tasks.append(input("Задача: "))
    elif c == "2":
        print("Задачи:", tasks)
    elif c == "3":
        # Баг 2: без ensure_ascii=False кириллица превращается в \u041f\u0440...
        with open("bug_tasks.json", "w") as f:
            json.dump(tasks, f)
        print("Сохранено.")
    elif c == "4":
        break
