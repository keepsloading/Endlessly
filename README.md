# Endlessly 🏃

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-lightgrey?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)
[![Hackathon](https://img.shields.io/badge/Hackathon-GenAI_Hackathon-orange?style=for-the-badge)](https://github.com/keepsloading)

**Endlessly** is a lightweight Python **Tkinter endless-runner game prototype** built during the opening hours of the **IIT Bombay GenAI Hackathon**. It features clean game loop mechanics, physics simulation, and speed scaling implemented entirely using Python's standard library.

---

## 🌟 Key Features

* 🎮 **Pure Python & Tkinter:** Built entirely within the standard library using a canvas component for rendering (no heavy external dependencies like Pygame).
* 🦘 **Physics-Driven Gameplay:** Implements basic **gravity**, **jump velocity**, and bounding-box **collision detection** to simulate fluid jump mechanics.
* 📈 **Dynamic Difficulty:** Obstacle generation speed and movement speed **slowly ramp up** as your score increases, testing your reflexes.
* 🔄 **Clean Reset Loop:** Displays a **game over screen** showing your final score with an instant `R` key restart mechanism to jump straight back into the action.

---

## ⚡ How to Run

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/keepsloading/Endlessly.git
   cd Endlessly
   ```
2. **Launch the Game:**
   Make sure you have Python installed, then execute:
   ```bash
   python endlessly.py
   ```
3. **Controls:**
   * `Spacebar` - Jump/Leap over obstacles.
   * `R` - Restart the game after a Game Over.

---

## 🧠 Core Game Mechanics
* **Jumping & Gravity:** When you press `Spacebar`, the player is given an upward velocity. Each frame, gravity pulls the player downward until they land back on the ground platform.
* **Collision Detection:** Bounding boxes of the player and moving obstacles are evaluated on each tick. If they overlap, the game loop halts and triggers the game over screen.
