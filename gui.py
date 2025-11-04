import tkinter as tk
from tkinter import ttk, messagebox
from classes import Task, TaskManager


class TaskManagerApp:
    def __init__(self, root):
        self.manager = TaskManager()
        self.root = root
        self.root.title("Менеджер задач")
        self.setup_ui()

    def setup_ui(self):
        # Поля ввода
        tk.Label(self.root, text="Название").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.title_entry = tk.Entry(self.root, width=40)
        self.title_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.root, text="Описание").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.desc_text = tk.Text(self.root, height=3, width=40)
        self.desc_text.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(self.root, text="Срок выполнения (ГГГГ-ММ-ДД)").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.date_entry = tk.Entry(self.root, width=40)
        self.date_entry.grid(row=2, column=1, padx=5, pady=5)

        # Кнопки
        tk.Button(self.root, text="Добавить задачу", command=self.add_task).grid(row=3, column=0, padx=5, pady=10)
        tk.Button(self.root, text="Удалить задачу", command=self.delete_task).grid(row=3, column=1, padx=5, pady=10)

        # Список задач
        self.tasks_listbox = tk.Listbox(self.root, width=60, height=15)
        self.tasks_listbox.grid(row=4, column=0, columnspan=2, padx=5, pady=5)

        # Scrollbar для списка
        scrollbar = tk.Scrollbar(self.root, orient="vertical")
        scrollbar.config(command=self.tasks_listbox.yview)
        scrollbar.grid(row=4, column=2, sticky="ns", pady=5)
        self.tasks_listbox.config(yscrollcommand=scrollbar.set)

        self.update_listbox()

    def add_task(self):
        title = self.title_entry.get()
        description = self.desc_text.get("1.0", tk.END).strip()
        due_date = self.date_entry.get()

        if title and description and due_date:
            try:
                # Проверка формата даты
                from datetime import datetime
                datetime.strptime(due_date, "%Y-%m-%d")

                task = Task(title, description, due_date)
                self.manager.add_task(task)
                self.update_listbox()
                self.clear_inputs()
                messagebox.showinfo("Успех", "Задача добавлена!")
            except ValueError:
                messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД")
        else:
            messagebox.showwarning("Ошибка", "Заполните все поля!")

    def delete_task(self):
        selected = self.tasks_listbox.curselection()
        if selected:
            task_title = self.manager.tasks[selected[0]].title
            if messagebox.askyesno("Подтверждение", f"Удалить задачу '{task_title}'?"):
                self.manager.delete_task(selected[0])
                self.update_listbox()
                messagebox.showinfo("Успех", "Задача удалена!")
        else:
            messagebox.showwarning("Ошибка", "Выберите задачу для удаления!")

    def update_listbox(self):
        self.tasks_listbox.delete(0, tk.END)
        for task in self.manager.tasks:
            self.tasks_listbox.insert(tk.END, f"{task.title} (до {task.due_date})")

    def clear_inputs(self):
        self.title_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)
        self.date_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()