import json, os

def add_task(tasks, text):
    if not text or not text.strip():
        raise ValueError("Пустой ввод!")
    tasks.append(text.strip())

def save_tasks(tasks, filename="tasks.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False)

def load_tasks(filename="tasks.json"):
    if not os.path.exists(filename):
        raise FileNotFoundError("Файл не найден!")
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)
        if not isinstance(data, list):
            raise TypeError("Неверный формат!")
        return data

if __name__ == "__main__":
    tasks = []
    while True:
        c = input("\n1-Добавить 2-Список 3-Сохранить 4-Загрузить 5-Выход: ")
        try:
            if c == "1":
                add_task(tasks, input("Задача: "))
            elif c == "2":
                print("Задачи:", tasks)
            elif c == "3":
                save_tasks(tasks)
                print("Сохранено.")
            elif c == "4":
                tasks = load_tasks(input("Файл: "))
                print("Загружено.")
            elif c == "5":
                break
            else:
                print("Ошибка: выберите пункт от 1 до 5!")
        except Exception as e:
            print("Ошибка:", e)
