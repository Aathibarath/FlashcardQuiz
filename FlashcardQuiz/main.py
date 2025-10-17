# Flashcard Quiz - main.py
import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import random
import os

DATA = "cards.json"
if not os.path.isfile(DATA):
    with open(DATA, "w") as f:
        json.dump([], f)

def load_cards():
    with open(DATA, "r") as f:
        return json.load(f)

def save_cards(cards):
    with open(DATA, "w") as f:
        json.dump(cards, f, indent=2)

def add_card():
    q = simpledialog.askstring("Question", "Enter question:")
    if not q: return
    a = simpledialog.askstring("Answer", "Enter answer:")
    if a is None: return
    cards = load_cards()
    cards.append({"q":q,"a":a})
    save_cards(cards)
    refresh_list()

def delete_card():
    sel = listbox.curselection()
    if not sel:
        messagebox.showwarning("Select","Select a card")
        return
    idx = sel[0]
    cards = load_cards()
    cards.pop(idx)
    save_cards(cards)
    refresh_list()

def refresh_list():
    listbox.delete(0, tk.END)
    for c in load_cards():
        listbox.insert(tk.END, c["q"][:60])

def start_quiz():
    cards = load_cards()
    if not cards:
        messagebox.showinfo("Info","No cards to quiz")
        return
    random.shuffle(cards)
    score = 0
    for i, c in enumerate(cards, start=1):
        ans = simpledialog.askstring(f"Q{i}", c["q"])
        if ans is None:
            break
        if ans.strip().lower() == c["a"].strip().lower():
            score += 1
            messagebox.showinfo("Correct", "Right!")
        else:
            messagebox.showinfo("Wrong", f"Correct answer: {c['a']}")
    messagebox.showinfo("Result", f"Your score: {score}/{len(cards)}")

root = tk.Tk()
root.title("Flashcard Quiz")

frame = tk.Frame(root)
frame.pack(pady=6)
tk.Button(frame, text="Add Card", command=add_card).grid(row=0, column=0, padx=4)
tk.Button(frame, text="Delete", command=delete_card).grid(row=0, column=1, padx=4)
tk.Button(frame, text="Start Quiz", command=start_quiz).grid(row=0, column=2, padx=4)

listbox = tk.Listbox(root, width=80, height=12)
listbox.pack(padx=10, pady=8)
refresh_list()

root.mainloop()
