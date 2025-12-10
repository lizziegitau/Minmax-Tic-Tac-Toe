Tic-Tac-Toe vs AI (Minimax) - Flask demo
---------------------------------------

What you will find in this folder:
- app.py            -> Flask application running the game logic (Minimax AI)
- static/index.html -> Frontend game UI
- static/script.js  -> Frontend logic that talks to the Flask backend
- static/style.css  -> Basic styles
- README.md         -> This file

Requirements:
- Python 3.8+
- Flask

Setup and run (local):
1. Create and activate a virtual environment (recommended):
     python -m venv venv
     source venv/bin/activate   # Linux/Mac
     venv\Scripts\activate    # Windows

2. Install Flask:
     pip install Flask

3. Run the app:
     python app.py

4. Open your browser at:
     http://127.0.0.1:5000

Notes:
- This is a simple single-user demo. The board is stored in-memory for demo purposes.
- Do not use this code as-is in a multi-user production environment.

