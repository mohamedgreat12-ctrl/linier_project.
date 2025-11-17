# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 00:26:27 2025

@author: Mohamed
"""

import tkinter as tk
from tkinter import messagebox, ttk

# دالة الحذف الغاوسي مع عرض الخطوات بالتفصيل
def gaussian_elimination(a, b):
    rows = len(a)
    cols = len(a[0])
    steps = []

    if cols > rows:
        steps.append(["النظام له عدد لا نهائي من الحلول"])
        return steps

    steps.append(["المصفوفة الاساسيه:"])
    steps.extend(print_matrix(a, b))

    for i in range(min(rows, cols)):
        diag = a[i][i]

        if diag == 0:
            for j in range(i + 1, rows):
                if a[j][i] != 0:
                    a[i], a[j] = a[j], a[i]
                    b[i], b[j] = b[j], b[i]
                    diag = a[i][i]
                    steps.append([f"تبديل الصف {i + 1} مع الصف {j + 1}."])
                    steps.extend(print_matrix(a, b))
                    break

        if diag == 0:
            steps.append(["النظام ليس له حل"])
            return steps

        if diag != 1:
            factor = diag
            for k in range(i, cols):
                a[i][k] /= factor
            b[i] /= factor
            steps.append([f"تقسيم الصف {i + 1} على {factor} لتحويل العنصر القطري إلى 1."])
            steps.extend(print_matrix(a, b))

        for j in range(i + 1, rows):
            factor = a[j][i]
            if factor != 0:
                for k in range(i, cols):
                    a[j][k] -= factor * a[i][k]
                b[j] -= factor * b[i]
                steps.append([f"طرح {factor} من الصف {j + 1} لتصفير العناصر تحت العنصر القطري."])
                steps.extend(print_matrix(a, b))

    for i in range(rows):
        if all(coef == 0 for coef in a[i]) and b[i] != 0:
            steps.append(["النظام ليس له حل"])
            return steps
        elif all(coef == 0 for coef in a[i]) and b[i] == 0:
            steps.append(["النظام له عدد لا نهائي من الحلول"])
            return steps

    x = [0 for _ in range(cols)]
    for i in range(min(rows, cols) - 1, -1, -1):
        if a[i][i] != 0:
            x[i] = b[i] - sum(a[i][j] * x[j] for j in range(i + 1, cols))

    steps.append(["الحل النهائي:"])
    for i in range(cols):
        steps.append([f"x{i + 1} = {x[i]}"])

    return steps

def print_matrix(a, b):
    matrix_representation = []
    for i, row in enumerate(a):
        row_str = " | ".join(f"{coef:.2f}" for coef in row) + f" | {b[i]:.2f}"
        matrix_representation.append([row_str])
    return matrix_representation

def input_equations():
    try:
        rows = int(entry_rows.get())
        cols = int(entry_cols.get())
        a = []
        for i in range(rows):
            row = list(map(float, entry_coefficients[i].get().split()))
            a.append(row)

        b = list(map(float, entry_constants.get().split()))

        if len(b) != rows:
            messagebox.showerror("خطأ في الإدخال", f"يجب إدخال {rows} ثوابت بالضبط.")
            return None, None, False

        return a, b, False

    except ValueError:
        messagebox.showerror("خطأ في الإدخال", "يرجى إدخال أرقام صحيحة.")
        return None, None, False

def solve_equations():
    a, b, should_exit = input_equations()
    if should_exit:
        return
    elif a is not None and b is not None:
        if tree.get_children():
            tree.insert("", tk.END, values=["----------------------- بداية حل مصفوفه جديده ------------------------"])

        steps = gaussian_elimination(a, b)

        for step in steps:
            tree.insert("", tk.END, values=step)

def create_input_fields():
    for widget in frame_coefficients.winfo_children():
        widget.destroy()
    
    global entry_coefficients
    entry_coefficients = []

    for i in range(int(entry_rows.get())):
        tk.Label(frame_coefficients, text=f"معاملات المعادلة {i + 1}", bg="#3e4b57", fg="white").pack(pady=5)
        entry = tk.Entry(frame_coefficients, width=50)
        entry.pack()
        entry_coefficients.append(entry)

def clear_all():
    entry_rows.delete(0, tk.END)
    entry_cols.delete(0, tk.END)
    entry_constants.delete(0, tk.END)

    for widget in frame_coefficients.winfo_children():
        widget.destroy()

    for item in tree.get_children():
        tree.delete(item)

root = tk.Tk()
root.title(" GAUSSIAN ELIMINATION حل المعادلات باستخدام")
root.geometry("1600x1000")  # تعديل الحجم ليشمل الشريط الجانبي
root.configure(bg="#1b263b")

header = tk.Label(root, text="GAUSSIAN ELIMINATION حل المعادلات باستخدام", font=("Urban Jungle", 20, "bold"), bg="#4c5c68", fg="red")
header.pack(fill=tk.X)

# إضافة مربع لعرض الأسماء بمقدار حجم الأسماء فقط
names_frame = tk.Frame(root, bg="#1b263b")
names_frame.pack(anchor="center", pady=5)

# إضافة قائمة بأسماء التيم
names = [
  ("Mohamed AbdElsamad Elsayed AbdElsamad                 Mohamed Adel Mohamed Metwally              "),
  ("  Group_2                       Section_26              ")
]

# إضافة الأسماء في المربع
for i, name in enumerate(names):
    name_label = tk.Label(names_frame, text=name, bg="#1b263b", fg="red", font=("Georgia", 13, "bold"))
    name_label.grid(row=i, column=0, sticky="w", padx=10, pady=5)

# إضافة الخانات المطلوبة للمصفوفات والمعادلات
tk.Label(root, text="عدد المعادلات (الصفوف)", bg="#1b263b", fg="white").pack(pady=5)
entry_rows = tk.Entry(root, bg="#e6e6e6", font=("Georgia", 12))
entry_rows.pack(pady=5)

tk.Label(root, text="عدد المتغيرات (الأعمدة)", bg="#1b263b", fg="white").pack(pady=5)
entry_cols = tk.Entry(root, bg="#e6e6e6", font=("Georgia", 12))
entry_cols.pack(pady=5)

frame_coefficients = tk.Frame(root, bg="#1b263b")
frame_coefficients.pack(pady=10)

entry_coefficients = []

button_create = tk.Button(root, text="إنشاء المعادلات", command=create_input_fields, bg="#3e4b57", fg="white", font=("Arial", 12))
button_create.pack(pady=10)

tk.Label(root, text="الثوابت", bg="#1b263b", fg="white").pack(pady=5)
entry_constants = tk.Entry(root, bg="#e6e6e6", font=("Georgia", 12))
entry_constants.pack(pady=5)

button_solve = tk.Button(root, text="حل المعادلات", command=solve_equations, bg="green", fg="white", font=("Arial", 12))
button_solve.pack(pady=10)

# إعداد Treeview مع Scrollbar ليغطي الشاشة بالكامل
frame_content = tk.Frame(root, bg="#1b263b")
frame_content.pack(fill=tk.BOTH, expand=True)

# إضافة Treeview أولًا
columns = ["خطوات حل المعادلات"]
tree = ttk.Treeview(frame_content, columns=columns, show='headings', height=20)
tree.heading(0, text="الخطوات")  # التعديل هنا
tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# إضافة Scrollbar تغطي الشاشة بالكامل
scrollbar = tk.Scrollbar(frame_content, orient=tk.VERTICAL, command=tree.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

tree.configure(yscrollcommand=scrollbar.set)

# إضافة زر "تنظيف المدخلات والنتائج"
button_clear = tk.Button(root, text="تنظيف المدخلات والنتائج", command=clear_all, bg="red", fg="white", font=("Arial", 12))
button_clear.pack(pady=10)

root.mainloop()