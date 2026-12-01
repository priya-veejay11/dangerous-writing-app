# ✍️ Ink or Perish — The Most Dangerous Writing App

A high-stakes, distraction-free desktop writing studio built with Python and Tkinter. Inspired by *The Most Dangerous Writing App*, **Ink or Perish** forces continuous creative momentum: keep typing to stay safe, or stop for more than a few seconds and watch your entire draft vanish.

---

## ✨ Features

- **⏳ Inactivity Grace Window & Countdown:** A 3-second grace buffer triggers a 5-second danger countdown whenever typing pauses. Resuming typing immediately resets the timer and restores your safety bar.
- **📊 Real-Time Visual Danger Bar & Reactive Pill Badges:**
  - Smooth shrinking `Canvas` progress bar transitioning from emerald green (`#2E9E6B`) → terracotta amber (`#E07A5F`) → crimson red (`#D62828`).
  - Dynamic timer pill badge that shifts text and background tint as danger escalates.
- **🌓 Dual Studio Themes (Warm Paper & Midnight Studio):** One-click theme toggle (`☀️ Light Mode` / `🌙 Dark Mode`) updating the window, layered card elevation shadow, writing sheet, progress track, and toolbar badges.
- **💡 Creative Writing Prompt Spark Generator:** Built-in `✨ Prompt` button cycles through evocative story starters to beat writer's block instantly.
- **🎯 Live Word Count & Session Goal Tracker:** Real-time word counter paired with a 150-word session goal indicator that turns celebratory emerald green once reached.
- **💾 Safe `.txt` Export:** Pauses the deletion timer while exporting your draft via native file dialog (`UTF-8` encoded `.txt`). Canceling the save dialog resumes the countdown so the stakes remain intact.

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **GUI Framework:** `tkinter` (Standard Library — zero external dependencies)
- **Utilities:** `tkinter.filedialog`, `tkinter.messagebox`, `random`

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher installed (includes `tkinter` by default on Windows and macOS; on Linux, install via `sudo apt install python3-tk`).

### Installation & Running

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/](https://github.com/)priya-veejay11/dangerous-writing-app.git
   cd dangerous-writing-app