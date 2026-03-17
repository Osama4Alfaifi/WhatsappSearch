import re
import tkinter as tk
from tkinter import filedialog, scrolledtext, messagebox
from PIL import Image, ImageTk  # pip install pillow
from collections import OrderedDict

# Colors
BG_DARK = "#4a4e0b"
BG_LIGHT = "#dbd692"
BG_WHITE = "#ffffff"
BG_BLACK = "#000000"
ACCENT = "#0d6efd"

LOGO_FILE = "logo.png"

# WhatsApp line pattern
line_pattern = re.compile(
    r"^(\d{1,2}/\d{1,2}/\d{2,4}),\s+(.*?\s?[APap]\.?M\.?)\s+-\s+(.*?):\s+(.*)$"
)

def parse_words_raw(raw: str):
    raw = raw.strip()
    if not raw:
        return []
    if "," in raw:
        parts = [p.strip() for p in raw.split(",")]
    else:
        parts = [p.strip() for p in raw.split()]
    return [p for p in parts if p]

def matches_any(text: str, any_words):
    t = text.lower()
    return any(w.lower() in t for w in any_words)

def matches_combinations(text: str, combos):
    t = text.lower()
    for combo in combos:
        if all(w.lower() in t for w in combo):
            return True
    return False

def normalize_message(text):
    """تنظيف النص للمقارنة"""
    # remove extra spaces and symbols
    clean = re.sub(r'\s+', ' ', text.strip().lower())
    clean = re.sub(r'[^\w\s]', '', clean)  # remove symbols
    return clean

# Global variables
chat_path_var = None
any_entry = None
combo_entry = None
result_box = None

def choose_file():
    global chat_path_var
    path = filedialog.askopenfilename(
        title="Select WhatsApp chat txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if path:
        chat_path_var.set(path)

def run_search():
    global chat_path_var, any_entry, combo_entry, result_box
    
    chat_path = chat_path_var.get().strip()
    if not chat_path:
        messagebox.showerror("Error", "يرجى اختيار ملف الشات أولاً")
        return

    any_raw = any_entry.get("1.0", tk.END).strip()
    combos_raw = combo_entry.get("1.0", tk.END).strip()

    any_words = parse_words_raw(any_raw)
    combos = []
    for line in combos_raw.splitlines():
        words = parse_words_raw(line)
        if words:
            combos.append(words)

    if not any_words and not combos:
        messagebox.showwarning("تحذير", "أدخل كلمات البحث أو المجموعات")
        return

    result_box.config(state="normal")
    result_box.delete("1.0", tk.END)
    
    #  keep newest and remove duplicates
    seen_messages = OrderedDict()
    
    matches_count = 0

    try:
        with open(chat_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.rstrip("\n")
                m = line_pattern.match(line)
                if not m:
                    continue

                date_str, time_str, sender, text = m.groups()
                
                # converting date for comparison
                date_key = f"{date_str}_{time_str}"

                ok_any = matches_any(text, any_words) if any_words else False
                ok_combo = matches_combinations(text, combos) if combos else False

                if ok_any or ok_combo:
                    # 🔥 فحص التكرار
                    msg_hash = normalize_message(text)
                    
                    if msg_hash not in seen_messages:
                        seen_messages[msg_hash] = (date_key, date_str, time_str, sender, text)
                    else:
                        # إذا كان تاريخ هذا أحدث، استبدله
                        old_date = seen_messages[msg_hash][0]
                        if date_key > old_date:
                            seen_messages[msg_hash] = (date_key, date_str, time_str, sender, text)
                    
                    matches_count += 1

        # عرض النتائج النهائية (الأحدث فقط)
        display_count = 0
        for msg_hash, (date_key, date_str, time_str, sender, text) in seen_messages.items():
            display_count += 1
            
            result_box.insert(
                tk.END,
                f"📅 {date_str} | {time_str} ✅ (الأحدث)\n"
                f"👤 {sender}\n"
                f"📄 {text}\n"
                + "─" * 70 + f"\n({display_count}/{matches_count} فريدة)\n\n"
            )

    except Exception as e:
        messagebox.showerror("خطأ", f"فشل قراءة الملف:\n{str(e)}")
        return

    result_box.config(state="disabled")
    
    unique_count = len(seen_messages)
    stats = f"✅ {matches_count} إجمالي | 🎯 {unique_count} فريدة (الأحدث فقط)"
    messagebox.showinfo("Search Ended", stats)

# GUI Setup
root = tk.Tk()
root.title("Whatsapp Search Engine")
root.geometry("1000x800")
root.configure(bg=BG_LIGHT)
root.resizable(True, True)

chat_path_var = tk.StringVar()

header_frame = tk.Frame(root, bg=BG_DARK, height=120)
header_frame.pack(fill="x", padx=10, pady=(10, 5))
header_frame.pack_propagate(False)

try:
    logo_img = Image.open(LOGO_FILE)
    logo_img = logo_img.resize((100, 80), Image.Resampling.LANCZOS)
    logo = ImageTk.PhotoImage(logo_img)
    tk.Label(header_frame, image=logo, bg=BG_DARK).pack(side="left", padx=20, pady=20)
except:
    pass

title_label = tk.Label(
    header_frame, text="واتساب فلتر البحث - بدون تكرارات 🎯", 
    font=("Tahoma", 20, "bold"), fg=BG_WHITE, bg=BG_DARK
)
title_label.pack(side="right", padx=20, pady=20)

# File selector
file_frame = tk.Frame(root, bg=BG_WHITE, relief="raised", bd=2)
file_frame.pack(fill="x", padx=20, pady=10)

tk.Label(file_frame, text="📁 ملف الشات:", font=("Tahoma", 12, "bold"), 
         bg=BG_WHITE).pack(side="left", padx=15, pady=10)
tk.Entry(file_frame, textvariable=chat_path_var, font=("Tahoma", 11), 
         width=55, bg="#f8f9fa").pack(side="left", padx=10, pady=10)
tk.Button(file_frame, text="تصفح...", command=choose_file, bg=ACCENT, fg="white", 
          font=("Tahoma", 11, "bold"), relief="flat", padx=20).pack(side="left", padx=10, pady=10)

# Search inputs
any_frame = tk.LabelFrame(root, text="🔍 كلمات OR (أي كلمة تطابق):", 
                         font=("Tahoma", 12, "bold"), bg=BG_WHITE, fg=BG_BLACK, padx=10, pady=5)
any_frame.pack(fill="both", padx=20, pady=5, expand=True)
any_entry = tk.Text(any_frame, height=3, font=("Tahoma", 11), bg="#f8f9fa", wrap="word")
any_entry.pack(fill="both", padx=10, pady=5)

combo_frame = tk.LabelFrame(root, text="⛓️ مجموعات AND (كل سطر مجموعة كاملة):", 
                           font=("Tahoma", 12, "bold"), bg=BG_WHITE, fg=BG_BLACK, padx=10, pady=5)
combo_frame.pack(fill="both", padx=20, pady=5, expand=True)
combo_entry = tk.Text(combo_frame, height=4, font=("Tahoma", 11), bg="#f8f9fa", wrap="word")
combo_entry.pack(fill="both", padx=10, pady=5)

# Buttons
btn_frame = tk.Frame(root, bg=BG_LIGHT)
btn_frame.pack(fill="x", padx=20, pady=10)

tk.Button(btn_frame, text="🔍 ابحث بدون تكرارات", command=run_search, 
          bg=ACCENT, fg="white", font=("Tahoma", 14, "bold"), 
          relief="raised", bd=0, padx=40, pady=12).pack(pady=5)

# Results
result_frame = tk.LabelFrame(root, text="📊 النتائج الفريدة (الأحدث فقط)", 
                            font=("Tahoma", 12, "bold"), bg=BG_WHITE, fg=BG_BLACK, padx=10, pady=5)
result_frame.pack(fill="both", padx=20, pady=5, expand=True)

result_box = scrolledtext.ScrolledText(result_frame, height=18, font=("Consolas", 10), 
                                      bg="#f8f9fa", state="disabled", wrap="word")
result_box.pack(fill="both", padx=10, pady=5, expand=True)

root.mainloop()
