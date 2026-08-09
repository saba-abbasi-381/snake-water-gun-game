# 🐍💧🔫 Snake Water Gun Game

An interactive **Snake Water Gun Game** built with Python and Streamlit. The player chooses Snake, Water, or Gun, and the computer randomly selects one of the three choices. The application then determines the winner based on the game rules.

## 📌 Overview

The **Snake Water Gun Game** is a beginner-friendly interactive application developed to practice Python conditional logic, random selection, functions, and Streamlit UI development.

The game is based on these rules:

```text
Snake beats Water
Water beats Gun
Gun beats Snake
Same choice = Tie
```

The player selects a weapon and plays against the computer.

## ✨ Features

* 🐍 Choose Snake
* 💧 Choose Water
* 🔫 Choose Gun
* 🤖 Computer makes a random choice
* 🏆 Automatically determines the winner
* 🤝 Detects a tie
* 🖼️ Displays images for player and computer choices
* 🖥️ Interactive Streamlit interface

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **random module**
* **Python Functions**
* **Conditional Statements**

## 🧩 Project Structure

```text
snake-water-gun-game/
│
├── app.py
├── game.py
├── snake.png
├── water.png
├── gun.png
├── requirements.txt
└── README.md
```

### `app.py`

Contains the Streamlit frontend and handles:

* Displaying game choices
* Receiving the player's selection
* Generating the computer's choice
* Displaying player and computer selections
* Showing the game result

### `game.py`

Contains the `game()` function responsible for comparing the player's choice with the computer's choice and determining the result.

### Image Files

* `snake.png` — Snake game image
* `water.png` — Water game image
* `gun.png` — Gun game image

### `requirements.txt`

Contains the Python dependency required to run the Streamlit application.

## 🔄 How It Works

The application follows this workflow:

```text
Start Game
    ↓
Display Snake / Water / Gun
    ↓
Player Selects Choice
    ↓
Computer Selects Random Choice
    ↓
Compare Choices
    ↓
Determine Result
    ↓
Display Winner / Tie
```

## 🎮 Game Rules

| Player             | Computer    | Result         |
| ------------------ | ----------- | -------------- |
| Snake              | Water       | 🏆 Player Wins |
| Gun                | Snake       | 🏆 Player Wins |
| Water              | Gun         | 🏆 Player Wins |
| Same Choice        | Same Choice | 🤝 Tie         |
| Other combinations | —           | ❌ Player Loses |

## ⚙️ Installation & Usage

### 1. Clone the repository

```bash
git clone https://github.com/saba-abbasi-381/snake-water-gun-game.git
```

### 2. Open the project directory

```bash
cd snake-water-gun-game
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The game will open in your browser.

## 🧠 Python Concepts Practiced

This project helped me practice:

* Importing Python modules
* Using the `random` module
* Functions
* Function parameters
* Conditional statements
* Lists
* Dictionaries
* User interaction
* Streamlit buttons
* Displaying images with Streamlit

## 📚 What I Learned

Through this project, I practiced converting a simple Python game into an interactive Streamlit application.

I learned how to:

* Generate random choices using Python
* Separate game logic into a backend function
* Connect game logic with a Streamlit frontend
* Use buttons for user interaction
* Display dynamic images based on user and computer choices
* Handle different game outcomes using conditional logic

## 🔮 Future Improvements

Possible future improvements include:

* Add a score counter
* Add multiple rounds
* Display player and computer scores
* Add a "Play Again" feature
* Improve the game interface
* Add animations or additional visual feedback
* Store game statistics

## 👩‍💻 Author

**Saba Abbasi**

Aspiring AI Engineer | Python Developer
