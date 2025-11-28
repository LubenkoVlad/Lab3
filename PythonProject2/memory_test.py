import tkinter as tk
from tkinter import ttk, messagebox
import random
import time
import json
import os


class MemoryTestApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Тест памяти")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)

        # Настройки по умолчанию
        self.settings = {
            "sequence_length": 5,
            "display_time": 3
        }

        # Загрузка сохраненных настроек

        # Переменные для теста
        self.current_sequence = []
        self.start_time = 0

        self.setup_menu()

    def setup_menu(self):
        self.clear_screen()

        # Заголовок
        title_label = ttk.Label(self.root, text="Тест памяти",
                                font=("Arial", 24, "bold"))
        title_label.pack(pady=20)

        subtitle_label = ttk.Label(self.root,
                                   text="Оценка способности запоминать числа",
                                   font=("Arial", 14))
        subtitle_label.pack(pady=10)

        # Кнопки меню
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=30)

        start_button = ttk.Button(button_frame, text="Начать тест",
                                  command=self.start_test)
        start_button.pack(pady=10, fill='x')

        settings_button = ttk.Button(button_frame, text="Настройки",
                                     command=self.show_settings)
        settings_button.pack(pady=10, fill='x')

        exit_button = ttk.Button(button_frame, text="Выход",
                                 command=self.exit_app)
        exit_button.pack(pady=10, fill='x')

    def clear_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def start_test(self):
        self.clear_screen()
        self.current_sequence = self.generate_sequence()

        # Отображение последовательности
        sequence_label = ttk.Label(self.root,
                                   text="Запомните последовательность:",
                                   font=("Arial", 16))
        sequence_label.pack(pady=20)

        number_label = ttk.Label(self.root,
                                 text=" ".join(map(str, self.current_sequence)),
                                 font=("Arial", 32, "bold"),
                                 foreground="blue")
        number_label.pack(pady=30)

        # Таймер обратного отсчета
        time_label = ttk.Label(self.root, text=f"Время: {self.settings['display_time']}с",
                               font=("Arial", 14))
        time_label.pack(pady=10)

        self.root.after(self.settings['display_time'] * 1000, self.show_input_screen)

    def generate_sequence(self):
        return [random.randint(0, 9) for _ in range(self.settings['sequence_length'])]

    def show_input_screen(self):
        self.clear_screen()
        self.start_time = time.time()

        input_label = ttk.Label(self.root,
                                text="Введите запомненную последовательность:",
                                font=("Arial", 16))
        input_label.pack(pady=20)

        # Поле ввода
        self.input_var = tk.StringVar()
        input_entry = ttk.Entry(self.root, textvariable=self.input_var,
                                font=("Arial", 18), justify='center')
        input_entry.pack(pady=20, padx=50, fill='x')
        input_entry.focus()

        # Подсказка
        hint_label = ttk.Label(self.root,
                               text="Вводите числа через пробел (например: 1 2 3)",
                               font=("Arial", 12))
        hint_label.pack(pady=10)

        # Кнопка проверки
        check_button = ttk.Button(self.root, text="Проверить",
                                  command=self.check_answer)
        check_button.pack(pady=20)

        # Привязка Enter к проверке
        self.root.bind('<Return>', lambda e: self.check_answer())

    def check_answer(self):
        try:
            user_input = self.input_var.get().strip()
            if not user_input:
                messagebox.showwarning("Внимание", "Пожалуйста, введите последовательность")
                return

            # Преобразование ввода в список чисел
            user_numbers = list(map(int, user_input.split()))

            # Проверка длины
            if len(user_numbers) != len(self.current_sequence):
                messagebox.showwarning("Ошибка",
                                       f"Должно быть {len(self.current_sequence)} чисел!")
                return

            # Проверка правильности
            correct_count = 0
            for i, (user_num, correct_num) in enumerate(zip(user_numbers, self.current_sequence)):
                if user_num == correct_num:
                    correct_count += 1

            # Расчет времени
            time_taken = time.time() - self.start_time

            score = correct_count / len(self.current_sequence) * 100

            self.show_results_screen(correct_count, len(self.current_sequence),
                                     time_taken, score)

        except ValueError:
            messagebox.showerror("Ошибка", "Пожалуйста, вводите только числа!")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")

    def show_results_screen(self, correct, total, time_taken, score):
        self.clear_screen()

        results_label = ttk.Label(self.root, text="Результаты теста",
                                  font=("Arial", 20, "bold"))
        results_label.pack(pady=20)

        # Статистика
        stats_frame = ttk.Frame(self.root)
        stats_frame.pack(pady=20, padx=50, fill='x')

        ttk.Label(stats_frame, text=f"Правильных ответов: {correct}/{total}",
                  font=("Arial", 14)).pack(anchor='w', pady=5)

        ttk.Label(stats_frame, text=f"Время: {time_taken:.1f} секунд",
                  font=("Arial", 14)).pack(anchor='w', pady=5)

        ttk.Label(stats_frame, text=f"Оценка: {score:.1f}/100",
                  font=("Arial", 16, "bold")).pack(anchor='w', pady=10)

        # Оценка способностей
        if score >= 90:
            assessment = "Отличная память!"
            color = "green"
        elif score >= 70:
            assessment = "Хорошая память"
            color = "blue"
        elif score >= 50:
            assessment = "Средний результат"
            color = "orange"
        else:
            assessment = "Нужно тренироваться"
            color = "red"

        ttk.Label(stats_frame, text=f"Оценка: {assessment}",
                  font=("Arial", 14, "bold"),
                  foreground=color).pack(anchor='w', pady=10)

        # Правильная последовательность
        ttk.Label(stats_frame,
                  text=f"Правильная последовательность: {' '.join(map(str, self.current_sequence))}",
                  font=("Arial", 12),
                  foreground="green").pack(anchor='w', pady=10)

        # Кнопки
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=30)

        ttk.Button(button_frame, text="Новый тест",
                   command=self.start_test).pack(side='left', padx=10)

        ttk.Button(button_frame, text="Главное меню",
                   command=self.setup_menu).pack(side='left', padx=10)

    def show_settings(self):
        self.clear_screen()

        settings_label = ttk.Label(self.root, text="Настройки",
                                   font=("Arial", 20, "bold"))
        settings_label.pack(pady=20)

        settings_frame = ttk.Frame(self.root)
        settings_frame.pack(pady=20, padx=50, fill='x')

        # Длина последовательности
        ttk.Label(settings_frame, text="Длина последовательности:",
                  font=("Arial", 12)).pack(anchor='w', pady=5)

        length_var = tk.IntVar(value=self.settings['sequence_length'])
        length_scale = ttk.Scale(settings_frame, from_=3, to=10,
                                 variable=length_var, orient='horizontal')
        length_scale.pack(fill='x', pady=5)

        length_value = ttk.Label(settings_frame,
                                 text=f"{length_var.get()} чисел")
        length_value.pack(anchor='w')

        def update_length_value(*args):
            length_value.config(text=f"{length_var.get()} чисел")

        length_var.trace('w', update_length_value)

        # Время показа
        ttk.Label(settings_frame, text="Время показа (секунды):",
                  font=("Arial", 12)).pack(anchor='w', pady=10)

        time_var = tk.IntVar(value=self.settings['display_time'])
        time_scale = ttk.Scale(settings_frame, from_=1, to=10,
                               variable=time_var, orient='horizontal')
        time_scale.pack(fill='x', pady=5)

        time_value = ttk.Label(settings_frame,
                               text=f"{time_var.get()} секунд")
        time_value.pack(anchor='w')

        def update_time_value(*args):
            time_value.config(text=f"{time_var.get()} секунд")

        time_var.trace('w', update_time_value)

        # Кнопки настроек
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=30)

        def save_and_exit():
            self.settings['sequence_length'] = length_var.get()
            self.settings['display_time'] = time_var.get()
            self.setup_menu()

        ttk.Button(button_frame, text="Сохранить",
                   command=save_and_exit).pack(side='left', padx=10)

        ttk.Button(button_frame, text="Отмена",
                   command=self.setup_menu).pack(side='left', padx=10)

    def exit_app(self):
        if messagebox.askokcancel("Выход", "Вы уверены, что хотите выйти?"):
            self.root.quit()


def main():
    try:
        root = tk.Tk()
        app = MemoryTestApp(root)

        # Обработка ошибок
        def handle_exception(exc_type, exc_value, exc_traceback):
            messagebox.showerror("Критическая ошибка",
                                 f"Произошла непредвиденная ошибка:\n{str(exc_value)}")

        # Установка обработчика исключений
        import sys
        sys.excepthook = lambda t, v, tb: handle_exception(t, v, tb)

        root.mainloop()

    except Exception as e:
        print(f"Критическая ошибка при запуске: {e}")
        messagebox.showerror("Ошибка запуска",
                             f"Не удалось запустить приложение:\n{str(e)}")


if __name__ == "__main__":
    main()