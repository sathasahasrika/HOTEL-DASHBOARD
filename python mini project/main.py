import tkinter as tk
from dashboard import create_dashboard


def open_dashboard():
    for widget in root.winfo_children():
        widget.destroy()

    create_dashboard(root)


root = tk.Tk()
root.title("Hotel Management System")
root.geometry("850x550")
root.configure(bg="#edf2f7")

heading = tk.Label(
    root,
    text="HOTEL MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg="#17365D",
    fg="white",
    pady=25
)
heading.pack(fill="x")

tk.Label(
    root,
    text="Welcome to Hotel Admin Panel",
    font=("Arial", 18),
    bg="#edf2f7",
    fg="#17365D"
).pack(pady=60)

tk.Button(
    root,
    text="OPEN DASHBOARD",
    font=("Arial", 14, "bold"),
    bg="#008080",
    fg="white",
    padx=30,
    pady=15,
    command=open_dashboard
).pack()

tk.Button(
    root,
    text="EXIT",
    font=("Arial", 12),
    command=root.destroy
).pack(pady=20)

root.mainloop()