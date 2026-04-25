import tkinter as tk
from tkinter import messagebox, ttk
import random
import json
import os


class QuoteApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Quote Generator")
        self.root.geometry("600x500")

        # База данных цитат (пункт 1)
        self.quotes = [
            {"text": "Жизнь — это то, что с тобой происходит, пока ты строишь планы.", "author": "Джон Леннон",
             "theme": "Жизнь"},
            {"text": "Успех — это идти от ошибки к ошибке, не теряя энтузиазма.", "author": "Уинстон Черчилль",
             "theme": "Успех"},
            {"text": "Свобода ничего не стоит, если она не включает в себя свободу ошибаться.",
             "author": "Махатма Ганди", "theme": "Свобода"}
        ]

        self.history = []
        self.load_history()  # Загрузка при старте (пункт 5)

        self.setup_ui()

    def setup_ui(self):
        # Блок отображения цитаты
        self.quote_label = tk.Label(self.root, text="Нажмите кнопку, чтобы получить цитату",
                                    wraplength=500, font=("Arial", 12, "italic"))
        self.quote_label.pack(pady=20)

        # Кнопка генерации (пункт 2)
        btn_gen = tk.Button(self.root, text="Сгенерировать цитату", command=self.generate_quote)
        btn_gen.pack(pady=5)

        # Фильтры (пункт 4)
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=10)

        tk.Label(filter_frame, text="Фильтр (Автор/Тема):").pack(side=tk.LEFT)
        self.filter_entry = tk.Entry(filter_frame)
        self.filter_entry.pack(side=tk.LEFT, padx=5)

        btn_filter = tk.Button(filter_frame, text="Применить фильтр", command=self.apply_filter)
        btn_filter.pack(side=tk.LEFT)

        # История (пункт 3)
        tk.Label(self.root, text="История:").pack()
        self.history_listbox = tk.Listbox(self.root, width=70, height=10)
        self.history_listbox.pack(pady=5, padx=10)
        self.update_history_display()

    def generate_quote(self):
        quote = random.choice(self.quotes)
        self.quote_label.config(text=f'"{quote["text"]}"\n— {quote["author"]} ({quote["theme"]})')

        # Добавляем в историю
        self.history.append(quote)
        self.save_history()
        self.update_history_display()

    def update_history_display(self, items=None):
        self.history_listbox.delete(0, tk.END)
        display_items = items if items is not None else self.history
        for q in display_items:
            self.history_listbox.insert(tk.END, f"[{q['theme']}] {q['author']}: {q['text']}")

    def apply_filter(self):
        query = self.filter_entry.get().lower()
        if not query:
            self.update_history_display()
            return

        filtered = [q for q in self.history if query in q['author'].lower() or query in q['theme'].lower()]
        self.update_history_display(filtered)

    def save_history(self):
        with open("history.json", "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=4)

    def load_history(self):
        if os.path.exists("history.json"):
            with open("history.json", "r", encoding="utf-8") as f:
                self.history = json.load(f)


if __name__ == "__main__":
    root = tk.Tk()
    app = QuoteApp(root)
    root.mainloop()












