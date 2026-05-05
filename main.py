import tkinter as tk
from tkinter import messagebox
import random
import json
import os

# Файл для сохранения задач
FILE_NAME = "tasks.json"


# Стандартные задачи (если файл не найден)
DEFAULT_TASKS = [
    {"text": "Прочитать статью", "type": "учёба"},
    {"text": "Сделать зарядку", "type": "спорт"},
    {"text": "Написать отчёт", "type": "работа"},
    {"text": "Посмотреть обучающее видео", "type": "учёба"}
]

class SimpleTaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Простой генератор задач")
        self.root.geometry("500x400")

        # Загружаем задачи из файла или берём стандартные
        self.tasks = self.load_tasks()

        # Надпись для показа случайной задачи
        self.task_label = tk.Label(root, text="Нажмите кнопку ниже",
                                   wraplength=400, font=("Arial", 12))
        self.task_label.pack(pady=10)

        # Кнопка для генерации случайной задачи
        tk.Button(root, text="Получить случайную задачу",
                   command=self.show_random_task,
                   bg="lightblue").pack(pady=5)

        # Поле для ввода новой задачи
        tk.Label(root, text="Новая задача:").pack()
        self.entry = tk.Entry(root, width=40)
        self.entry.pack()

        # Выбор типа задачи
        tk.Label(root, text="Тип задачи:").pack()
        self.type_var = tk.StringVar(value="учёба")
        types = ["учёба", "спорт", "работа", "отдых"]
        for t in types:
            tk.Radiobutton(root, text=t, variable=self.type_var,
                         value=t).pack()

        # Кнопка добавления задачи
        tk.Button(root, text="Добавить задачу",
                   command=self.add_task).pack(pady=5)

        # Список всех задач
        tk.Label(root, text="Все задачи:").pack()
        self.listbox = tk.Listbox(root, height=8)
        self.listbox.pack(fill=tk.BOTH, padx=20)

        # Обновляем список задач
        self.update_list()

    def load_tasks(self):
        """Загружает задачи из файла, если он есть."""
        try:
            if os.path.exists(FILE_NAME):
                with open(FILE_NAME, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except:
            messagebox.showinfo("Внимание", "Файл с задачами не найден или повреждён. Используются стандартные задачи.")
        return DEFAULT_TASKS.copy()

    def save_tasks(self):
        """Сохраняет задачи в файл."""
        try:
            with open(FILE_NAME, 'w', encoding='utf-8') as f:
                json.dump(self.tasks, f, ensure_ascii=False, indent=2)
        except:
            messagebox.showerror("Ошибка", "Не удалось сохранить задачи!")

    def update_list(self):
        """Обновляет список задач на экране."""
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, f"{task['text']} ({task['type']})")

    def show_random_task(self):
        """Показывает случайную задачу."""
        if not self.tasks:
            messagebox.showwarning("Предупреждение", "Нет задач! Сначала добавьте задачи.")
            return
        random_task = random.choice(self.tasks)
        self.task_label.config(text=f"Задача: {random_task['text']}\nТип: {random_task['type']}")

    def add_task(self):
        """Добавляет новую задачу."""
        text = self.entry.get().strip()
        task_type = self.type_var.get()

        if not text:
            messagebox.showerror("Ошибка", "Введите текст задачи!")
            return

        # Добавляем задачу в список
        self.tasks.append({"text": text, "type": task_type})

        # Сохраняем в файл
        self.save_tasks()
        # Обновляем список на экране
        self.update_list()
        # Очищаем поле ввода
        self.entry.delete(0, tk.END)

# Запуск программы
if __name__ == "__main__":
    root = tk.Tk()
    app = SimpleTaskApp(root)
    root.mainloop()