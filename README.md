# Movie Recommender
Flask + MySQL + HTML/CSS/JavaScript. Content-based recommendations from genres and director.

## Run
1. Open `database/schema.sql` in MySQL Workbench and execute the whole script.
2. `python -m venv venv`, then activate it
   (Windows: `venv\Scripts\activate`, macOS/Linux: `source venv/bin/activate`).
3. `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set your MySQL password.
5. `python app.py` and open http://127.0.0.1:5000
