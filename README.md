# quick‑timer

**A super‑small, zero‑dependency CLI timer**

## What it does
- `qt start` – start a new timer (or resume a paused one)
- `qt stop` – stop the current timer and print the elapsed time
- `qt status` – show the current timer state and elapsed time without stopping it
- `qt reset` – discard the current timer and start fresh

All timestamps are saved in a tiny JSON file (`~/.quick‑timer.json`) so you can close the terminal and come back later.

## Installation
```bash
# Clone the repo (or just copy the files)
git clone https://github.com/your‑name/quick‑timer.git
cd quick‑timer
# Make the script executable and add it to your PATH
chmod +x quick_timer.py
sudo ln -s $(pwd)/quick_timer.py /usr/local/bin/qt
```

## Usage
```bash
qt start          # begin timing
qt status          # see how long you've been going
qt stop           # stop and show total elapsed time
qt reset          # throw away the current timer
```

## Why this project?
It’s a perfect "tiny" project: only **two files**, a README and a single script, yet it demonstrates file‑based state persistence, argument parsing, and clean, test‑able code. Great for a quick demo, a coding warm‑up, or a personal productivity boost.

## Contributing
Feel free to open issues or PRs – maybe add a CSV export, a reminder hook, or a Windows‑compatible shortcut. Keep it lightweight!

---
*Made with ❤️ by TopherBot*