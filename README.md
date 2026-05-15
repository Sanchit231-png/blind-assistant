# Blind Assistant

A Python project exploring real-time computer vision as a foundation for building assistive tools for visually impaired users. The repository currently contains two components: a live webcam feed module and an interactive implementation of Conway's Game of Life.

---

## Components

### `day1_webcam.py` — Live Webcam Feed
An OpenCV-based script that captures and displays a real-time video feed from the system's default webcam. This serves as the base layer for future vision-based assistance features such as object detection, scene description, and obstacle identification.

**Key behaviour:**
- Opens the default webcam using `cv2.VideoCapture`
- Displays a continuous live feed in a named window (`Blind Assistant - Live Feed`)
- Gracefully releases camera resources on exit (`q` key)

### `ConwaysGameOfLife/game_of_life.py` — Interactive Game of Life
A fully interactive GUI implementation of Conway's Game of Life built with Python's `tkinter`. Demonstrates cellular automaton logic with user controls and file I/O.

**Features:**
- Click to toggle individual cells alive or dead
- Start, Pause, and Clear controls
- Adjustable simulation speed via slider
- Light/Dark theme toggle
- Export current grid state to `.txt` and import saved states

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| OpenCV (`cv2`) | Webcam capture and display |
| Tkinter | GUI for Game of Life |

---

## Getting Started

```bash
# Install dependencies
pip install opencv-python

# Run the webcam feed
python day1_webcam.py

# Run the Game of Life
python ConwaysGameOfLife/game_of_life.py
```

---

## Roadmap

- [ ] Integrate object detection (YOLO / MobileNet) into the webcam feed
- [ ] Add audio output to describe detected objects in real time
- [ ] Build obstacle proximity alerts using depth estimation

---

## Author

**Sanchit Mukherjee** — [LinkedIn](https://www.linkedin.com/in/sanchit-m-872819262/) · [GitHub](https://github.com/Sanchit231-png)
