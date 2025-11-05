import random
import string
import tkinter as tk
from tkinter import messagebox
import pygame


def generate_block():
    letters = [random.choice(string.ascii_uppercase) for _ in range(3)]
    digit = random.choice(string.digits)
    chars = letters + [digit]
    random.shuffle(chars)
    return "".join(chars)


def generate_key():
    blocks = [generate_block() for _ in range(4)]
    return "-".join(blocks)


def on_generate():
    key = generate_key()
    key_var.set(key)


def on_copy():
    key = key_var.get()
    if not key:
        messagebox.showinfo("Keygen", "Сначала сгенерируйте ключ.")
        return

    window.clipboard_clear()
    window.clipboard_append(key)
    messagebox.showinfo("Keygen", "Ключ скопирован в буфер обмена.")


def on_exit():
    pygame.mixer.music.stop()
    window.destroy()


def animate_title():
    current_color = title_label.cget("fg")
    if current_color == "#f8f8f8":
        new_color = "#7a0000"  
    else:
        new_color = "#f8f8f8"  

    title_label.config(fg=new_color)
    window.after(333, animate_title)


if __name__ == "__main__":
    window = tk.Tk()
    window.title("Bloodborne Keygen")
    window.geometry("900x500")
    window.resizable(False, False)

    pygame.mixer.init()
    pygame.mixer.music.load("bloodborne_8bit.mp3")  
    pygame.mixer.music.play(-1)  

    bg_image = tk.PhotoImage(file="bloodborne_bg.png")
    bg_label = tk.Label(window, image=bg_image)
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)

    overlay = tk.Frame(window, bg="#000000")
    overlay.place(relx=0.5, rely=0.7, anchor="center")

    title_label = tk.Label(
        window,
        text="Bloodborne Key Generator",
        font=("Papyrus", 26, "bold"),
        fg="#f8f8f8",
        bg="#000000",
    )
    title_label.place(relx=0.5, rely=0.15, anchor="center")

    key_var = tk.StringVar()

    key_entry = tk.Entry(
        overlay,
        textvariable=key_var,
        font=("Consolas", 18),
        width=23,
        justify="center",
    )
    key_entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

    generate_button = tk.Button(
        overlay,
        text="Generate key",
        font=("Papyrus", 14),
        command=on_generate,
        width=15,
    )
    generate_button.grid(row=1, column=0, padx=10, pady=10)

    copy_button = tk.Button(
        overlay,
        text="Copy",
        font=("Papyrus", 14),
        command=on_copy,
        width=15,
    )
    copy_button.grid(row=1, column=1, padx=10, pady=10)

    exit_button = tk.Button(
        overlay,
        text="Exit",
        font=("Papyrus", 12),
        command=on_exit,
        width=10,
    )
    exit_button.grid(row=2, column=0, columnspan=2, pady=(0, 10))

    animate_title()

    window.mainloop()
