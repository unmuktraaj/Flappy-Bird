# Flappy Bird 🐦

A recreation of the classic Flappy Bird game featuring **two playable versions**: a browser-ready **HTML/CSS/JS** edition hosted on GitHub Pages and a refactored **Python (Pygame)** desktop edition.

## Live Demo
Play directly in your browser (desktop & mobile friendly):  
👉 **[Play Flappy Bird Live](https://unmuktraaj.github.io/Flappy-Bird/)**

## Preview
![Flappy Bird Gameplay Preview](demo.jpg)

## Features
- **Web Version (`index.html`):** Single-file HTML5 Canvas game with tilt physics, animated custom bird, responsive controls, and persistent high score via `localStorage`.
- **Desktop Version (`main.py`):** Built with Python & Pygame featuring modular OOP design, high-score tracking in `highscore.txt`, modern HUD, pause overlay, and Game Over card.
- **Dynamic Difficulty:** Pipe scrolling speed gradually increases every 5 points.
- **Pause & Quick Restart:**  Pause anytime with `P`, and restart instantly using `R`, `Space`, `Enter`, or by clicking Restart.

## Controls
| Action | Web Version | Python Version |
| :--- | :--- | :--- |
| **Start Game** | `Space` / `Up Arrow` / Click | `Enter` |
| **Flap / Jump** | `Space` / `Up Arrow` / Click / Tap | `Space` |
| **Pause / Resume** | `P` | `P` |
| **Restart** | `R` / `Space` / Click Restart | `R` / `Space` / `Enter` / Click Restart |

## How to Run Locally

### Option 1: Web Version
Open `index.html` directly in any web browser—no installation required.

### Option 2: Python (Pygame) Version
```bash
pip install pygame
python main.py
