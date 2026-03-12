import tkinter as tk

root = tk.Tk()
root.title("Moja Aplikacja")
root.geometry("300x200")

label = tk.Label(root, text="Witaj w GUI!")
label.pack(pady=20)

button = tk.Button(root, text="Kliknij mnie", command=lambda: print("Cześć!"))
button.pack()

root.mainloop()