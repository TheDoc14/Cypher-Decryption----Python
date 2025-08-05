import tkinter as tk
from tkinter import filedialog, messagebox
from tkinter import Canvas
import string

COMMON_WORDS = ["the", "and", "is", "message", "secret"]
VOWELS = "aeiou"

def caesar_encrypt(text, shift):
    result = []
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

def brute_force_decrypt(text):
    for shift in range(26):
        decrypted = caesar_decrypt(text, shift)
        if any(word in decrypted.lower() for word in COMMON_WORDS):
            return shift, decrypted
    return None, "Failed to decrypt."

def analyze_text(text):
    words = text.split()
    num_words = len(words)
    longest = max(words, key=len) if words else ''
    shortest = min(words, key=len) if words else ''
    unique_chars = len(set(text))
    vowel_count = sum(1 for c in text.lower() if c in VOWELS)
    total_chars = len(text)
    vowel_percent = round((vowel_count / total_chars) * 100, 2) if total_chars else 0
    sorted_words = sorted(words, key=len)
    all_lower = all(w.islower() for w in words)
    any_long = any(len(w) > 7 for w in words)
    enumerated = list(enumerate(words))
    zipped = list(zip(words, map(len, words)))

    return {
        "num_words": num_words,
        "longest": longest,
        "shortest": shortest,
        "unique_chars": unique_chars,
        "vowel_percent": vowel_percent,
        "sorted_words": sorted_words,
        "all_lower": all_lower,
        "any_long": any_long,
        "enumerated": enumerated,
        "zipped": zipped
    }

def save_to_file(text):
    path = filedialog.asksaveasfilename(defaultextension=".txt")
    if path:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Saved", "File saved successfully.")

def reencrypt_text():
    global decrypted_text
    try:
        new_shift = int(shift_entry.get())
        reencrypted = caesar_encrypt(decrypted_text, new_shift)
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, reencrypted)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

def draw_chart(canvas, word_lengths):
    canvas.delete("all")
    bar_width = 30
    spacing = 10
    total_bars = len(word_lengths)
    graph_width = total_bars * (bar_width + spacing) - spacing
    canvas_width = int(canvas["width"])
    offset_x = (canvas_width - graph_width) // 2

    for i, length in enumerate(word_lengths):
        x0 = offset_x + i * (bar_width + spacing)
        y0 = 150 - length * 5
        x1 = x0 + bar_width
        y1 = 150
        canvas.create_rectangle(x0, y0, x1, y1, fill="skyblue")
        canvas.create_text(x0 + bar_width // 2, y0 - 10, text=str(length), font=("Arial", 8))

def decrypt_and_analyze():
    global decrypted_text, analysis
    encrypted_input = input_text.get("1.0", tk.END).strip()
    if not encrypted_input:
        messagebox.showwarning("Input Required", "Please enter encrypted text")
        return

    shift, decrypted_text = brute_force_decrypt(encrypted_input)
    if shift is None:
        result_text.delete("1.0", tk.END)
        result_text.insert(tk.END, "Failed to decrypt.")
        return

    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, decrypted_text)

    analysis = analyze_text(decrypted_text)
    analysis_text = f"""
Decryption shift: {shift}
Words: {analysis['num_words']}
Longest: {analysis['longest']}
Shortest: {analysis['shortest']}
Unique Characters: {analysis['unique_chars']}
Vowel %: {analysis['vowel_percent']}%
All lowercase: {analysis['all_lower']}
Any word > 7 chars: {analysis['any_long']}
"""
    analysis_label.config(text=analysis_text)
    word_lengths = [length for _, length in analysis['zipped'][:15]]
    draw_chart(canvas, word_lengths)

# התחלת GUI
root = tk.Tk()
root.title("Spy Decoder")

# שדה להזנת ההודעה המוצפנת
input_label = tk.Label(root, text="Enter encrypted message:")
input_label.pack()
input_text = tk.Text(root, height=5, width=60)
input_text.pack()
input_text.insert(tk.END, "Ymj vznhp gwtbs ktc ozruji tajw ymj qfed itl.")  # ברירת מחדל לבדיקה

# כפתור פענוח
decrypt_btn = tk.Button(root, text="Decrypt & Analyze", command=decrypt_and_analyze)
decrypt_btn.pack(pady=5)

# תיבת תוצאה
result_label = tk.Label(root, text="Decrypted Message:")
result_label.pack()
result_text = tk.Text(root, height=5, width=60)
result_text.pack()

# כפתור שמירה
save_btn = tk.Button(root, text="Save Decrypted", command=lambda: save_to_file(result_text.get("1.0", tk.END)))
save_btn.pack(pady=5)

# הצפנה מחדש
shift_label = tk.Label(root, text="Re-encrypt with shift:")
shift_label.pack()
shift_entry = tk.Entry(root)
shift_entry.pack()
reencrypt_btn = tk.Button(root, text="Re-encrypt", command=reencrypt_text)
reencrypt_btn.pack(pady=5)

# תיבת ניתוח
analysis_label = tk.Label(root, text="", justify="left")
analysis_label.pack(pady=5)

# גרף אורכי מילים
canvas = Canvas(root, width=600, height=200, bg="white")
canvas.pack()

# משתנים גלובליים
analysis = {}
decrypted_text = ""

root.mainloop()
