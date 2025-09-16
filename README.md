# 🏹 Wumpus World Game (Python)

This project is a **text-based implementation** of the classic AI problem **Wumpus World**, built in Python.  
The game simulates a dangerous cave environment where an agent (here called the **Minion**) must explore, avoid hazards, and find the gold while scoring maximum points.

---

## 🎮 Gameplay
- The cave is represented as a **grid** of rooms (default: 4x4 playable area, surrounded by walls).
- The **Minion** starts at position `(1,1)` and can:
  - Move (`UP`, `DOWN`, `LEFT`, `RIGHT`)
  - Look in directions (`LOOK UP`, `LOOK DOWN`, etc.)
  - Shoot an arrow to kill the Wumpus (`SHOOT`)
- Hazards & perceptions:
  - **Wumpus (🧟)** → deadly monster (stench nearby).
  - **Pit (p)** → bottomless pit (breeze nearby).
  - **Gold (G)** → the treasure to find.
  - **Walls (I)** → impassable barriers.
  - **Screams** → indicate the Wumpus has been killed.
- The game ends if:
  - The Minion finds the **Gold** ✅
  - The Minion falls into a **Pit** or is eaten by the **Wumpus** ❌

---

## ⚙️ Features
- Random world generation with pits, Wumpus, and gold.
- **BFS search** ensures the generated world is always solvable.
- Dynamic text-based visualization of:
  - The full **Scary World** (ground truth).
  - The **Minion’s Knowledge Map** (what the agent has discovered).
- Real-time game interaction using keyboard input.
- Scoring system:
  - -1 point per move
  - -10 points per arrow shot
  - +1000 points for finding the gold
  - -1000 points if killed

---

## 🛠️ Requirements
- Python **3.7+**
- Install dependencies:
```bash
pip install -r requirements.txt
```

---

## ▶️ How to Play
Run the game in your terminal:
```bash
python wumpus_world.py
```

---

### 🎮 MENU Options
- MOVEMENT: UP | DOWN | RIGHT | LEFT  
- LOOK: LOOK UP | LOOK RIGHT | LOOK DOWN | LOOK LEFT  
- ACTIONS: SHOOT | RESET | EXIT


