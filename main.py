import tkinter as tk
from tkinter import filedialog, messagebox
import random

root = tk.Tk()

TIME_LIMIT = 5
timer: str | None = None
GRACE_DELAY = 3000

BG_COLOR = "#FAF8F5"
CARD_BG = "#FFFFFF"
TEXT_COLOR = "#2B2B2B"
MUTED_COLOR = "#8C857B"
WARN_COLOR = "#E07A5F"
DANGER_COLOR = "#D62828"

is_dark_mode: bool = False

DARK_BG = "#16181D"
DARK_CARD = "#1F2229"
DARK_TEXT = "#EAECEF"
DARK_MUTED = "#8B949E"
DARK_BORDER = "#2D313B"
DARK_BTN_BG = "#2A2E37"

WORD_GOAL = 150

PROMPTS = [
    "The last train out of the city left five minutes ago, and you are still holding someone else's suitcase...",
    "Every clock in the house stopped at 3:14 AM, except the one on your wrist...",
    "Write a letter to your future self five years from today—without lifting your fingers...",
    "You open a locked drawer in a secondhand desk and find a map of your own neighborhood...",
    "Describe a thunderstorm from the perspective of a stray cat sheltering beneath a bookstore awning...",
    "The café barista hands you your usual coffee with a folded note written in your own handwriting...",
    "You wake up with the ability to hear the quiet thoughts of old buildings..."
]

root.title("The Most Dangerous Writing App")
root.geometry("800x600")
root.config(background=BG_COLOR, padx=20, pady=20)

header_frame = tk.Frame(root, bg=BG_COLOR)
header_frame.pack(fill="x", pady=(0, 15))

brand_frame = tk.Frame(header_frame, bg=BG_COLOR)
brand_frame.pack(side="left")

title_label = tk.Label(
    brand_frame,
    text="✍️ INK OR PERISH",
    font=("Georgia", 13, "bold"),
    fg=TEXT_COLOR,
    bg=BG_COLOR
)
title_label.pack(anchor="w")

subtitle_label = tk.Label(
    brand_frame,
    text="Keep typing — stop for 5 seconds and lose everything",
    font=("Segoe UI", 9),
    fg=MUTED_COLOR,
    bg=BG_COLOR
)
subtitle_label.pack(anchor="w")

timer_badge = tk.Frame(header_frame, bg="#EDE8DF", padx=14, pady=5)
timer_badge.pack(side="right")

timer_label = tk.Label(
    timer_badge,
    text="⏳ 5s",
    font=("Segoe UI", 12, "bold"),
    bg="#EDE8DF",
    fg=TEXT_COLOR
)
timer_label.pack()

word_badge = tk.Frame(header_frame, bg="#EDE8DF", padx=14, pady=5)
word_badge.pack(side="right", padx=(0, 10))

word_count_label = tk.Label(
    word_badge,
    text="📝 0 Words",
    font=("Segoe UI", 10, "bold"),
    bg="#EDE8DF",
    fg=MUTED_COLOR
)
word_count_label.pack()

prompt_label = tk.Label(
    root,
    text="💡 Need a spark? Click '✨ Prompt' below",
    font=("Georgia", 12, "italic"),
    fg=TEXT_COLOR,
    bg=BG_COLOR,
    wraplength=740,
    justify="left"
)
prompt_label.pack(anchor="w", pady=(0, 10))

progress_canvas = tk.Canvas(root, height=6, bg="#E6E1D6", highlightthickness=0)
progress_canvas.pack(fill="x", pady=(0, 8))
progress_bar = progress_canvas.create_rectangle(0, 0, 800, 6, fill="#2E9E6B", outline="")

toolbar_frame = tk.Frame(root, bg=BG_COLOR)
toolbar_frame.pack(fill="x", pady=(15, 0), side="bottom")

card_shadow = tk.Frame(root, bg="#DFD9CE", padx=2, pady=3)
card_shadow.pack(expand=True, fill="both")

text_box = tk.Text(
    card_shadow,
    wrap="word",
    font=("Cambria", 15),
    padx=30,
    pady=25,
    bd=0,
    relief="flat",
    bg=CARD_BG,
    fg=TEXT_COLOR,
    insertbackground=TEXT_COLOR,
    highlightthickness=1,
    highlightbackground="#E6E1D6",
    highlightcolor="#C9C2B6",
    spacing1=6,
    spacing2=4
)
text_box.pack(expand=True, fill="both")
text_box.focus()

goal_label = tk.Label(
    toolbar_frame,
    text=f"🎯 Goal: 0 / {WORD_GOAL}",
    font=("Segoe UI", 10, "bold"),
    fg=MUTED_COLOR,
    bg=BG_COLOR
)


def inspire_me():
    chosen = random.choice(PROMPTS)
    prompt_label.config(text=f"✨ {chosen}")
    text_box.focus()

def countdown(seconds_left):
    global timer
    timer_label.config(text=f"⏳ {seconds_left}s")
    active_text = DARK_TEXT if is_dark_mode else TEXT_COLOR
    normal_pill = DARK_BTN_BG if is_dark_mode else "#EDE8DF"
    warn_pill = "#3A2422" if is_dark_mode else "#FCE8E2"
    danger_pill = "#451E22" if is_dark_mode else "#FAD2D2"

    full_width = progress_canvas.winfo_width()
    new_width = int((seconds_left / TIME_LIMIT) * full_width)
    progress_canvas.coords(progress_bar, 0, 0, new_width, 6)

    if seconds_left >= 4:
        text_box.config(fg=active_text)
        timer_badge.config(bg=normal_pill)
        timer_label.config(bg=normal_pill, fg=active_text)
        progress_canvas.itemconfig(progress_bar, fill="#2E9E6B")
    elif seconds_left >= 2:
        text_box.config(fg=WARN_COLOR)
        timer_badge.config(bg=warn_pill)
        timer_label.config(bg=warn_pill, fg=WARN_COLOR)
        progress_canvas.itemconfig(progress_bar, fill=WARN_COLOR)
    else:
        text_box.config(fg=DANGER_COLOR)
        timer_badge.config(bg=danger_pill)
        timer_label.config(bg=danger_pill, fg=DANGER_COLOR)
        progress_canvas.itemconfig(progress_bar, fill=DANGER_COLOR)

    if seconds_left > 0:
        timer = root.after(1000, countdown, seconds_left - 1)
    else:
        text_box.delete("1.0", tk.END)
        word_count_label.config(text="📝 0 Words")
        muted = DARK_MUTED if is_dark_mode else MUTED_COLOR
        goal_label.config(text=f"🎯 Goal: 0 / {WORD_GOAL}", fg=muted)
        text_box.config(fg=active_text)
        timer_badge.config(bg=normal_pill)
        timer_label.config(text=f"⏳ {TIME_LIMIT}s", bg=normal_pill, fg=active_text)
        progress_canvas.coords(progress_bar, 0, 0, full_width, 6)
        progress_canvas.itemconfig(progress_bar, fill="#2E9E6B")
        timer = None

def on_key_press(event):
    global timer
    active_text = DARK_TEXT if is_dark_mode else TEXT_COLOR
    normal_pill = DARK_BTN_BG if is_dark_mode else "#EDE8DF"

    if timer is not None:
        root.after_cancel(timer)

    word_count = len(text_box.get("1.0", "end-1c").split())
    word_count_label.config(text=f"📝 {word_count} Words")
    muted = DARK_MUTED if is_dark_mode else MUTED_COLOR
    goal_color = "#2E9E6B" if word_count >= WORD_GOAL else muted
    goal_label.config(text=f"🎯 Goal: {word_count} / {WORD_GOAL}", fg=goal_color)
    text_box.config(fg=active_text)
    timer_badge.config(bg=normal_pill)
    timer_label.config(text=f"⏳ {TIME_LIMIT}s", bg=normal_pill, fg=active_text)

    full_width = progress_canvas.winfo_width()
    progress_canvas.coords(progress_bar, 0, 0, full_width, 6)
    progress_canvas.itemconfig(progress_bar, fill="#2E9E6B")

    timer = root.after(GRACE_DELAY, countdown, TIME_LIMIT)

def save_txt():
    global timer
    content = text_box.get("1.0", "end-1c")
    if not content.strip():
        messagebox.showinfo(title="Empty Draft", message="Type something before saving!")
        return
    if timer is not None:
        root.after_cancel(timer)
        timer = None
    filepath = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if filepath:
        with open(filepath, "w", encoding="utf-8") as file:
            file.write(content)
            messagebox.showinfo(title="Saved", message=f"Saved to: {filepath}")
            text_box.focus()
    else:
        countdown(TIME_LIMIT)

def toggle_theme():
    global is_dark_mode
    is_dark_mode = not is_dark_mode
    if is_dark_mode:
        bg = DARK_BG
        card = DARK_CARD
        text = DARK_TEXT
        muted = DARK_MUTED
        border = DARK_BORDER
        pill_bg = DARK_BTN_BG
        shadow_bg = "#0D0F12"

        theme_btn.config(text="☀️ Light Mode", bg=DARK_BTN_BG, fg=DARK_TEXT)
        save_btn.config(bg="#EAECEF", fg="#16181D")
    else:
        bg = BG_COLOR
        card = CARD_BG
        text = TEXT_COLOR
        muted = MUTED_COLOR
        border = "#E6E1D6"
        pill_bg = "#EDE8DF"
        shadow_bg = "#DFD9CE"

        theme_btn.config(text="🌙 Dark Mode", bg="#EDE8DF", fg=TEXT_COLOR)
        save_btn.config(bg="#2B2B2B", fg="#FFFFFF")

    root.config(bg=bg)
    header_frame.config(bg=bg)
    brand_frame.config(bg=bg)
    toolbar_frame.config(bg=bg)
    title_label.config(bg=bg, fg=text)
    subtitle_label.config(bg=bg, fg=muted)
    word_badge.config(bg=pill_bg)
    word_count_label.config(bg=pill_bg, fg=muted)
    timer_badge.config(bg=pill_bg)
    timer_label.config(bg=pill_bg, fg=text)
    text_box.config(bg=card, fg=text, insertbackground=text, highlightbackground=border)
    card_shadow.config(bg=shadow_bg)
    progress_canvas.config(bg=border)
    word_count = len(text_box.get("1.0", "end-1c").split())
    goal_color = "#2E9E6B" if word_count >= WORD_GOAL else muted
    prompt_label.config(bg=bg, fg=text)
    goal_label.config(bg=bg, fg=goal_color)
    prompt_btn.config(bg=pill_bg, fg=text)

theme_btn = tk.Button(
    toolbar_frame,
    command=toggle_theme,
    text="🌙 Dark Mode",
    font=("Segoe UI", 10, "bold"),
    bg="#EDE8DF",
    fg=TEXT_COLOR,
    relief="flat",
    borderwidth=0,
    padx=16,
    pady=8,
    cursor="hand2"
)
theme_btn.pack(side="left")

prompt_btn = tk.Button(
    toolbar_frame,
    command=inspire_me,
    text="✨ Prompt",
    font=("Segoe UI", 10, "bold"),
    bg="#EDE8DF",
    fg=TEXT_COLOR,
    relief="flat",
    borderwidth=0,
    padx=16,
    pady=8,
    cursor="hand2"
)
prompt_btn.pack(side="left", padx=(10, 0))

save_btn = tk.Button(
    toolbar_frame,
    command=save_txt,
    text="Save Draft (.txt)",
    font=("Segoe UI", 10, "bold"),
    bg="#2B2B2B",
    fg="#FFFFFF",
    activebackground="#444444",
    activeforeground="#FFFFFF",
    relief="flat",
    borderwidth=0,
    padx=16,
    pady=8,
    cursor="hand2"
)
save_btn.pack(side="right")
goal_label.pack(side="left", expand=True)

text_box.bind("<KeyRelease>", on_key_press)


root.mainloop()