import tkinter as tk
from tkinter import messagebox

time  = 1000
timeAfter = 100
# === Магічні квадрати ===
MAGIC_SQUARES = {
    3: [
        [8, 1, 6],
        [3, 5, 7],
        [4, 9, 2]
    ],
    4: [
        [16, 3, 2, 13],
        [5, 10, 11, 8],
        [9, 6, 7, 12],
        [4, 15, 14, 1]
    ]
}


def encrypt_text_stepwise(text, result_box, root, encrypt_btn, decrypt_btn):
    text = text  # пробіли зберігаємо
    length = len(text)
    if length <= 9:
        n = 3
    elif length <= 16:
        n = 4
    else:
        messagebox.showerror("Помилка", "Текст занадто довгий (макс. 16 символів).")
        return

    square = MAGIC_SQUARES[n]
    matrix = ['_' for _ in range(n * n)] 

    encrypt_btn.config(state=tk.DISABLED)
    decrypt_btn.config(state=tk.DISABLED)

    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"Магічний квадрат (числа):\n")
    for row in square:
        result_box.insert(tk.END, f"{row}\n")
    result_box.insert(tk.END, "\nЗаповнення квадрату літерами (покроково):\n")

    matrix_start_index = result_box.index(tk.END)

    total = n * n

    def step(num):
        for i in range(n):
            for j in range(n):
                if square[i][j] == num:
                    idx = num - 1
                    if num <= length:
                        ch = text[idx]
                    else:
                        ch = '_'
                    pos_in_row_major = i * n + j
                    matrix[pos_in_row_major] = ch

                    result_box.delete(matrix_start_index, tk.END)

                    result_box.insert(tk.END, "\n")
                    for r in range(n):
                        row_slice = matrix[r * n:(r + 1) * n]
                        result_box.insert(tk.END, f"{row_slice}\n")

                    result_box.insert(tk.END, f"\nКрок {num}: вставлено '{ch}' у клітинку з номером {num}\n")
                    result_box.see(tk.END)
                    break
            else:
                continue
            break

        if num < total:
            root.after(time, lambda: step(num + 1))
        else:
            encrypted = ''.join(matrix)
            result_box.insert(tk.END, "\nЗашифрований текст:\n")
            result_box.insert(tk.END, encrypted + "\n")

            encrypt_btn.config(state=tk.NORMAL)
            decrypt_btn.config(state=tk.NORMAL)
    root.after(timeAfter, lambda: step(1))


def decrypt_text_stepwise(text, result_box, root, encrypt_btn, decrypt_btn):
    encrypted = text
    length = len(encrypted)
    if length <= 9:
        n = 3
    elif length <= 16:
        n = 4
    else:
        messagebox.showerror("Помилка", "Текст занадто довгий (макс. 16 символів).")
        return

    square = MAGIC_SQUARES[n]
    matrix = [['_' for _ in range(n)] for _ in range(n)]
    idx = 0
    for i in range(n):
        for j in range(n):
            if idx < length:
                matrix[i][j] = encrypted[idx]
                idx += 1

    decrypt_btn.config(state=tk.DISABLED)
    encrypt_btn.config(state=tk.DISABLED)

    result_box.delete(1.0, tk.END)
    result_box.insert(tk.END, f"Магічний квадрат (числа):\n")
    for row in square:
        result_box.insert(tk.END, f"{row}\n")
    result_box.insert(tk.END, "\nПочатковий квадрат шифротексту:\n")
    for row in matrix:
        result_box.insert(tk.END, f"{row}\n")
    result_box.insert(tk.END, "\nПокрокове відновлення тексту:\n")

    output = ['_'] * (n * n)
    matrix_start_index = result_box.index(tk.END)
    total = n * n

    def step(num):
        for i in range(n):
            for j in range(n):
                if square[i][j] == num:
                    pos = num - 1
                    ch = matrix[i][j]
                    output[pos] = ch

                    result_box.delete(matrix_start_index, tk.END)
                    result_box.insert(tk.END, "\n")
                    for r in range(n):
                        result_box.insert(tk.END, f"{output[r * n:(r + 1) * n]}\n")
                    result_box.insert(tk.END, f"\nКрок {num}: розшифровано '{ch}' із клітинки {num}\n")
                    result_box.see(tk.END)
                    break
            else:
                continue
            break

        if num < total:
            root.after(time, lambda: step(num + 1))
        else:
            decrypted = ''.join(ch for ch in output if ch != '_')
            result_box.insert(tk.END, "\nРозшифрований текст:\n")
            result_box.insert(tk.END, decrypted + "\n")
            decrypt_btn.config(state=tk.NORMAL)
            encrypt_btn.config(state=tk.NORMAL)

    root.after(timeAfter, lambda: step(1))

root = tk.Tk()
root.title("Шифр магічного квадрата — покрокове шифрування / розшифрування")
root.geometry("600x600")
root.resizable(False, False)

tk.Label(root, text="Введіть текст (до 16 символів):").pack(pady=5)
entry = tk.Entry(root, width=50)
entry.pack(pady=5)

result_box = tk.Text(root, width=70, height=24)
result_box.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack(pady=5)

encrypt_btn = tk.Button(
    button_frame,
    text="Покрокове шифрування",
    width=25,
    command=lambda: encrypt_text_stepwise(entry.get(), result_box, root, encrypt_btn, decrypt_btn)
)
encrypt_btn.pack(side=tk.LEFT, padx=5)

decrypt_btn = tk.Button(
    button_frame,
    text="Покрокове розшифрування",
    width=25,
    command=lambda: decrypt_text_stepwise(entry.get(), result_box, root, encrypt_btn, decrypt_btn)
)
decrypt_btn.pack(side=tk.LEFT, padx=5)

for widget in [entry, result_box]:
    widget.bind('<Control-c>', lambda e: widget.event_generate('<<Copy>>'))
    widget.bind('<Control-C>', lambda e: widget.event_generate('<<Copy>>'))

    widget.bind('<Control-v>', lambda e: widget.event_generate('<<Paste>>'))
    widget.bind('<Control-V>', lambda e: widget.event_generate('<<Paste>>'))

    widget.bind('<Control-x>', lambda e: widget.event_generate('<<Cut>>'))
    widget.bind('<Control-X>', lambda e: widget.event_generate('<<Cut>>'))

root.mainloop()
