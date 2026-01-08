import tkinter as tk

def process_text():
    msg = entry_text.get()
    shift = int(entry_shift.get())
    choice = var.get()

    result = ""

    for letter in msg:
        if letter.islower():
            base = 97
            value = shift if choice == "Encrypt" else -shift
            result = result + chr((ord(letter) - base + value) % 26 + base)

        elif letter.isupper():
            base = 65
            value = shift if choice == "Encrypt" else -shift
            result = result + chr((ord(letter) - base + value) % 26 + base)

        else:
            result = result + letter

    output_label.config(text=result)


root = tk.Tk()
root.title("Caesar Cipher")
root.geometry("350x300")
root.configure(bg="#f1f2f6")

tk.Label(root, text="Caesar Cipher", bg="#f1f2f6",
         fg="#2f3542", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Message", bg="#f1f2f6").pack()
entry_text = tk.Entry(root, width=35)
entry_text.pack(pady=5)

tk.Label(root, text="Shift Value", bg="#f1f2f6").pack()
entry_shift = tk.Entry(root, width=10)
entry_shift.pack(pady=5)

var = tk.StringVar(value="Encrypt")

tk.Radiobutton(root, text="Encrypt", variable=var, value="Encrypt",
               bg="#f1f2f6").pack()
tk.Radiobutton(root, text="Decrypt", variable=var, value="Decrypt",
               bg="#f1f2f6").pack()

tk.Button(root, text="Submit", command=process_text,
          bg="#1e90ff", fg="white", width=15).pack(pady=10)

output_label = tk.Label(root, text="", bg="#f1f2f6",
                        fg="#2ed573", font=("Arial", 10, "bold"))
output_label.pack(pady=10)

root.mainloop()
