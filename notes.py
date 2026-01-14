import tkinter as tk
import os
from tkinter import messagebox


root = tk.Tk()
root.title("BCA Notes")
root.geometry("600x400")
root.configure(bg="#F4F1FF")
root.resizable(False, False)

heading = tk.Label(
    root,
    text="BCA NOTES",
    font=("Helvetica", 26, "bold"),
    bg="#F4F1FF",
    fg="#4B3F72"
)
heading.pack(pady=40)

sub = tk.Label(
    root,
    text="Your BCA Study Companion",
    font=("Helvetica", 12),
    bg="#F4F1FF",
    fg="#2E2E2E"
)
sub.pack()

# PDFs folder ka relative path
pdf_folder = "pdfs"

# Function to open PDF
def open_pdf(subject):
    path = os.path.join(pdf_folder, f"{subject}.pdf")
    if os.path.exists(path):
        os.startfile(path)  # Windows
    else:
        print(f"{subject}.pdf not found!")
        tk.messagebox.showerror("Error", f"{subject}.pdf not found!\nCheck your PDF location.")

# Function to open subjects window
def open_notes():
    notes_win = tk.Toplevel(root)
    notes_win.title("Subjects")
    notes_win.geometry("500x350")
    notes_win.configure(bg="#F4F1FF")

    heading_sub = tk.Label(
        notes_win,
        text="Select Subject",
        font=("Helvetica", 20, "bold"),
        bg="#F4F1FF",
        fg="#4B3F72"
    )
    heading_sub.pack(pady=20)

    # Subjects
    subjects = ["dbms", "python", "os", "cn", "r_programming"]
    for sub_name in subjects:
        btn = tk.Button(
            notes_win,
            text=sub_name.upper(),
            font=("Helvetica", 14),
            bg="#6C63FF",
            fg="white",
            activebackground="#857DFF",
            bd=0,
            width=20,
            pady=5,
            command=lambda s=sub_name: open_pdf(s)
        )
        btn.pack(pady=5)

open_btn = tk.Button(
    root,
    text="Open Notes",
    font=("Helvetica", 14),
    bg="#6C63FF",
    fg="white",
    activebackground="#857DFF",
    bd=0,
    width=15,
    command=open_notes
)
open_btn.pack(pady=40)

root.mainloop()
