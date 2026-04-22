# 🎮 Guessing Game
This is a simple guessing game where the player must discover a hidden word by guessing letters.

# Features
- System with letter tracking
- Input validation to ensure correct user input
- Sound effects for game events (start, correct, wrong, win, lose, replay)
- Non-blocking audio using threading 
- Replay system (possible to play again)

# Tools
- Python
- Pygame (for sound effects)
- Threading (for non-blocking execution)

# How to Run
1. Clone the repository:

   ```
   git clone https://github.com/GabrielObuti/Guessing-game
   
   cd Guessing-game
   ```
   
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the program
   ```
   python main.py
   ```
# What I learned
- Usage of input validation
- How to integrate sound effects using pygame
- How to use threading to avoid blocking the main program
- To structure a simple game loop

# Future Improvements
- Create difficulties levels (easy, medium, hard)
- Store words in an external file
   
