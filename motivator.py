import tkinter as tk
import random
import smtplib
from email.message import EmailMessage
from tkinter import messagebox
import json
import os

# ---------- MOTIVATIONAL QUOTES ----------
QUOTES = [
    "Believe in yourself and all that you are. 💪",
    "The harder you work for something, the greater you’ll feel when you achieve it.",
    "Don’t watch the clock; do what it does. Keep going. ⏰",
    "Push yourself, because no one else is going to do it for you.",
    "Success doesn’t just find you. You have to go out and get it.",
    "Dream it. Wish it. Do it.",
    "Great things never come from comfort zones.",
    "Wake up with determination. Go to bed with satisfaction.",
    "Don’t stop when you’re tired. Stop when you’re done.",
    "It always seems impossible until it’s done. 🌟"
]

# ---------- LOAD CONFIG ----------
CONFIG_FILE = "config.json"

def load_config():
    """Load email credentials from config.json."""
    if not os.path.exists(CONFIG_FILE):
        messagebox.showerror("Error", f"Missing {CONFIG_FILE}. Please create it first.")
        return None

    try:
        with open(CONFIG_FILE, "r") as file:
            config = json.load(file)
            return config
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load config.json:\n{e}")
        return None


# ---------- FUNCTIONS ----------
def get_random_quote():
    """Return a random motivational quote."""
    return random.choice(QUOTES)

def show_new_quote():
    """Display a new quote on screen."""
    quote_label.config(text=get_random_quote())

def send_quote_via_gmail():
    """Send the current quote via Gmail using config.json credentials."""
    config = load_config()
    if not config:
        return

    sender_email = config.get("sender_email")
    app_password = config.get("app_password")
    receiver_email = config.get("receiver_email")
    quote = quote_label.cget("text")

    if not (sender_email and app_password and receiver_email):
        messagebox.showerror("Error", "Incomplete config.json — please fill in all fields.")
        return

    try:
        msg = EmailMessage()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = "Your Daily Motivator 🌟"
        msg.set_content(quote)

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)

        messagebox.showinfo("Success", f"Motivational quote sent to {receiver_email}! ✅")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email:\n{e}")


# ---------- GUI ----------
root = tk.Tk()
root.title("Motivator Quotes 💫")
root.geometry("550x400")
root.config(bg="#f2f2f2")

title_label = tk.Label(root, text="Your Daily Motivator", font=("Helvetica", 18, "bold"), bg="#f2f2f2", fg="#333")
title_label.pack(pady=15)

quote_label = tk.Label(root, text=get_random_quote(), wraplength=480, justify="center",
                       font=("Helvetica", 14), bg="#f2f2f2", fg="#444")
quote_label.pack(pady=25)

new_quote_button = tk.Button(root, text="✨ New Quote", command=show_new_quote,
                             font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", padx=15, pady=5)
new_quote_button.pack(pady=10)

send_button = tk.Button(root, text="📨 Send to Gmail", command=send_quote_via_gmail,
                        font=("Helvetica", 12, "bold"), bg="#2196F3", fg="white", padx=20, pady=5)
send_button.pack(pady=20)

root.mainloop()
