import tkinter as tk
from tkinter import messagebox

from core8 import first_function, second_function

MARGIN = 20  # отступ от краёв окна, пиксели


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("ЛР8 вариант 7")

        panel = tk.Frame(self.root)
        panel.pack(fill=tk.X, padx=5, pady=5)

        # Поля ввода параметров
        self.entries = {}
        for name, label, value in [
            ("x0", "Xнач", "-1"),
            ("x1", "Xкон", "1"),
            ("dx", "dx", "0.01"),
            ("eps", "eps", "0.001"),
            ("b", "b", "0"),
        ]:
            tk.Label(panel, text=label).pack(side=tk.LEFT, padx=(6, 2))
            entry = tk.Entry(panel, width=8)
            entry.insert(0, value)
            entry.pack(side=tk.LEFT)
            self.entries[name] = entry

        tk.Button(panel, text="Построить", command=self.build).pack(side=tk.LEFT, padx=10)

        # Полотно занимает всё оставшееся окно и масштабируется вместе с ним
        self.canvas = tk.Canvas(self.root, bg="white")
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Configure>", self.on_resize)

        self.xs = []
        self.y1 = []
        self.y2 = []

        self.root.mainloop()

    def read_params(self):
        # Читает все поля и проверяет корректность
        try:
            x0 = float(self.entries["x0"].get().replace(",", "."))
            x1 = float(self.entries["x1"].get().replace(",", "."))
            dx = float(self.entries["dx"].get().replace(",", "."))
            eps = float(self.entries["eps"].get().replace(",", "."))
            b = float(self.entries["b"].get().replace(",", "."))
        except ValueError:
            messagebox.showerror("Ошибка", "Все параметры должны быть числами")
            return None
        if dx <= 0:
            messagebox.showerror("Ошибка", "Шаг dx должен быть положительным")
            return None
        if eps <= 0:
            messagebox.showerror("Ошибка", "Точность eps должна быть положительной")
            return None
        if x1 <= x0:
            messagebox.showerror("Ошибка", "Xкон должен быть больше Xнач")
            return None
        if max(abs(x0), abs(x1)) > 1:
            messagebox.showerror("Ошибка", "Ряд сходится только при |x| <= 1")
            return None
        return x0, x1, dx, eps, b

    def build(self):
        # Расчёт кривых по введённым параметрам
        params = self.read_params()
        if params is None:
            return
        x0, x1, dx, eps, b = params

        self.xs = []
        x = x0
        while x <= x1 + dx / 2:
            self.xs.append(round(x, 10))
            x += dx
        self.y1 = [first_function(x, eps) for x in self.xs]
        self.y2 = [second_function(x, b) for x in self.xs]
        self.redraw()

    def on_resize(self, event):
        # При изменении размеров окна координаты пересчитываются
        self.redraw()

    def redraw(self):
        canvas = self.canvas
        canvas.delete("all")
        if not self.xs:
            return

        width = canvas.winfo_width()
        height = canvas.winfo_height()
        if width <= 2 * MARGIN or height <= 2 * MARGIN:
            return

        x_min, x_max = min(self.xs), max(self.xs)
        ys = self.y1 + self.y2
        y_min, y_max = min(ys), max(ys)
        if y_max - y_min < 1e-12:
            y_max = y_min + 1.0

        def px(x):
            return MARGIN + (x - x_min) / (x_max - x_min) * (width - 2 * MARGIN)

        def py(y):
            return height - MARGIN - (y - y_min) / (y_max - y_min) * (height - 2 * MARGIN)

        # Оси серым, если ноль попадает в диапазон
        if x_min <= 0 <= x_max:
            canvas.create_line(px(0), MARGIN, px(0), height - MARGIN, fill="gray")
        if y_min <= 0 <= y_max:
            canvas.create_line(MARGIN, py(0), width - MARGIN, py(0), fill="gray")

        points1 = [(px(x), py(y)) for x, y in zip(self.xs, self.y1)]
        points2 = [(px(x), py(y)) for x, y in zip(self.xs, self.y2)]

        # Первая кривая синяя (через ряд), вторая красная (со сдвигом b).
        # Плавность линий обеспечивает параметр smooth
        canvas.create_line(points1, fill="blue", width=2, smooth=True)
        canvas.create_line(points2, fill="red", width=2, smooth=True)


if __name__ == "__main__":
    App()
