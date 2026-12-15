from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from questions_and_answers import return_questions
import sqlite3
import random
import os
from datetime import date, timedelta
import math
import statistics

# Goals
# Develop a way for the questions to be chosen with probability based on user's stats
#   Difficulty
#       Based on last 20-30 questions
#       Normal distribution around user's average/median difficulty?
#   Topic

# Constants
# Adaptive difficulty parameters
RECENT_WINDOW = 25
MIN_HISTORY = 5
TARGET_ACCURACY = 0.6
SHIFT_FRACTION = 1.0
SIGMA_FRACTION = 0.25

# Initialize database for user accounts and attempt tracking
def init_db():
    conn = sqlite3.connect("users.db") # Connect to user database (creates if not exists)
    cursor = conn.cursor()
    
    # Create users table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS attempts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        question_num INTEGER NOT NULL,
        correct INTEGER NOT NULL
    )
    """)

    cursor.execute("PRAGMA table_info(attempts)")
    attempt_columns = {row[1] for row in cursor.fetchall()}

    if "attempted_on" not in attempt_columns:
        cursor.execute("ALTER TABLE attempts ADD COLUMN attempted_on TEXT")

    conn.commit()
    conn.close()

# Call database initialization
init_db()

app = Flask(__name__, template_folder="template") # Set template folder
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "dev-change-me") # Needed for session management

# Math questions and answers
questions = return_questions()

# Map question id to diff
difficulty_by_id = {q_id: q.difficulty for q_id, q in questions.items()}


# Create a User object with methods to record attempts and calculate stats
class User:

    # Initialize with username
    def __init__(self, username):
        self.username = username

    # Record an attempt for a question
    def record_attempt(self, question_num, correct):
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # Store the attempt with username, question number, correctness, and date
        cursor.execute("""
            INSERT INTO attempts (username, question_num, correct, attempted_on)
            VALUES (?, ?, ?, ?)
        """, (self.username, question_num, int(correct), date.today().isoformat()))

        conn.commit()
        conn.close()
     # Get user stats from database
    def get_stats(self):
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COUNT(*), SUM(correct)
            FROM attempts
            WHERE username = ?
        """, (self.username,))

        result = cursor.fetchone() # result[0] = total attempts, result[1] = correct attempts (can be None if no attempts)

        total = result[0] if result[0] else 0
        correct = result[1] if result[1] else 0

        accuracy = (correct / total * 100) if total > 0 else 0 # Calculate accuracy percentage

        cursor.execute("""
            SELECT DISTINCT attempted_on
            FROM attempts
            WHERE username = ? AND attempted_on IS NOT NULL
            ORDER BY attempted_on DESC
        """, (self.username,))
        attempt_days = [row[0] for row in cursor.fetchall()]
        conn.close()

        current_streak = 0
        best_streak = 0

        # Keep track of streak for user
        if attempt_days:
            # Convert strings to date objects and sort
            day_set = {date.fromisoformat(day_str) for day_str in attempt_days}
            sorted_days = sorted(day_set)

            # Calculate best streak by iterating through sorted unique attempt days
            streak_run = 1
            for idx in range(1, len(sorted_days)):
                if (sorted_days[idx] - sorted_days[idx - 1]).days == 1:
                    streak_run += 1
                else:
                    best_streak = max(best_streak, streak_run)
                    streak_run = 1
            best_streak = max(best_streak, streak_run)

            # Calculate current streak by checking from the most recent attempt day backwards
            latest_day = max(day_set)
            today = date.today()
            if latest_day in {today, today - timedelta(days=1)}:
                current_streak = 1
                pointer = latest_day
                while (pointer - timedelta(days=1)) in day_set:
                    current_streak += 1
                    pointer -= timedelta(days=1)

        # Return stats as a dict to be used in website
        return {
            "questions_answered": total,
            "correct_answers": correct,
            "accuracy": round(accuracy, 2),
            "current_streak": current_streak,
            "best_streak": best_streak
        }

    def get_recent_attempts(self, limit):
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()
        cursor.execute("""
            SELECT question_num, correct
            FROM attemps
            WHERE username = ?
            ORDER BY id DESC
            LIMIT ?
        """, (self.username,limit))
        rows = cursor.fetchall()
        conn.close()
        return rows

    # Pick a question id, with difficulty drawn from normal distrib around user's target
    def pick_adaptive_question(self, candidate_ids, difficulty_by_id):
        levels = list(difficulty_by_id.values())
        low, high = min(levels), max(levels)
        spread = max(high - low, 1)

        recent = [
            (difficulty_by_id[q], c)
            for q, c in self.get_recent_attemps(RECENT_WINDOW)
            if q in difficulty_by_id
        ]

        if len(recent) < MIN_HISTORY:
            # Pick middle not enough data
            target = (low+high)/2
        else:
            center = statistics.median(d for d, _ in recent)
            accuracy = sum(c for _, c in recent) / len(recent)

            # Adjust target based on accuracy
            target = center + (accuracy - TARGET_ACCURACY) * SHIFT_FRACTION * spread
            target = max(low, min(high, target))

        sigma = SIGMA_FRACTION * spread
        weight = [
            math.exp(-((difficulty_by_id[q] - target)**2) / (2 * sigma ** 2)) + 1e-9
            for q in candidate_ids
        ]
        return random.choices(candidate_ids, weights=weight, k=1)[0]

# Make function to generate question based on filter
def generate_question():
    # Get current filter settings from website
    topic = session.get("topic_filter", "all")
    difficulty_lower = session.get("difficulty_lower")
    difficulty_upper = session.get("difficulty_upper")

    # Get filtered question pool
    filtered_questions = return_questions(topic, difficulty_lower, difficulty_upper)

    # If no questions match filter
    if not filtered_questions:
        session["question_id"] = None
        return None

    used = set(session.get("used_ques", []))
    available_ids = set(filtered_questions.keys())

    used = used & available_ids  # remove invalid IDs
    session["used_ques"] = list(used)

    # Create list of questions user haven't answered
    unused = list(available_ids - used)

    # If user has gone through all questions, reset cycle
    if not unused:
        session["used_ques"] = []
        unused = list(available_ids)

    if "user" in session: # Select optimized question from unused pool
        q_id = User(session["user"]).pick_adaptive_question(unused, difficulty_by_id)
    else:
        q_id = random.choice(unused)

    # Store current question ID and mark it as used in session
    session["used_ques"].append(q_id)
    session["question_id"] = q_id

    return filtered_questions[q_id] # Return the question object to be displayed on website



@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    solution = None

    # Initialize session storage

    if "used_ques" not in session: # Track used questions to avoid repeats until all questions are answered
        session["used_ques"] = []

    if "topic_filter" not in session: # Track current topic filter (default to "all")
        session["topic_filter"] = "all"

    if "difficulty_lower" not in session: # Track lower difficulty bound
        session["difficulty_lower"] = None

    if "difficulty_upper" not in session: # Track upper difficulty bound
        session["difficulty_upper"] = None
    
    # Handle various types of inputs from website
    if request.method == "POST":

        # --- Apply Filter ---
        if "apply_filter" in request.form:

            # Store all inputed filter settings into session for use in question generation
            session["topic_filter"] = request.form.get("topic", "all")

            difficulty_lower = request.form.get("difficulty_lower") # Get lower difficulty
            session["difficulty_lower"] = int(difficulty_lower) if difficulty_lower else None

            difficulty_upper = request.form.get("difficulty_upper") # Get upper difficulty
            session["difficulty_upper"] = int(difficulty_upper) if difficulty_upper else None

            session["used_ques"] = []  # reset cycle
            question = generate_question()

        # --- Submit Answer ---
        elif "submit_answer" in request.form:

            if "question_id" not in session: # If no current question, generate one
                question = generate_question()

            else:
                # Get filtered question ids based on current filter settings
                filtered = return_questions(
                    session["topic_filter"],
                    session["difficulty_lower"],
                    session["difficulty_upper"]
                )

                question = filtered.get(session["question_id"])

            user_answer = request.form.get("answer") # Get user's answer for question

            # If question exists and user provided an answer, check if it's correct
            if question and user_answer:
                # Use try-except to handle non-numeric input since all answers should be ints
                try:
                    user_answer = float(user_answer)
                    is_correct = user_answer == question.answer
                    
                    # If user is logged in, record their attempt in the database
                    if "user" in session:
                        user_obj = User(session["user"])
                        user_obj.record_attempt(question.id, is_correct)

                    # Check if answer is correct, generate question, else let user try again
                    if is_correct:
                        result = "Correct!"
                        question = generate_question()
                    else:
                        result = f"Incorrect"

                except ValueError:
                    result = "Please enter a valid number."
        
        # --- See Solution ---
        elif "see_solution" in request.form:
            if "question_id" in session:
                # Get question id from session and return question object based on current filter settings
                filtered = return_questions(
                    session["topic_filter"],
                    session["difficulty_lower"],
                    session["difficulty_upper"]
                )
                question = filtered.get(session["question_id"])
            else:
                # If no current question, generate one
                question = generate_question()

            if question:
                result = "Solution shown"
                solution = question.explanation

        # --- Next Question ---
        elif "next_question" in request.form: # If user wants to skip question, generate new one
            question = generate_question()

    # GET request OR fallback
    if "question_id" not in session: # If no current question, generate one
        question = generate_question()

    else:
        # Get question id from session and return question object based on current filter settings
        filtered = return_questions(
            session["topic_filter"],
            session["difficulty_lower"],
            session["difficulty_upper"]
        )
        question = filtered.get(session["question_id"])

        # If question doesn't exist (can happen if filter settings changed), generate new one
        if question is None:
            question = generate_question()

    # Render the html page with needed variables
    return render_template(
        "math_comp_prac.html",
        question=question,
        result=result,
        solution=solution
    )


#Route to about page
@app.route("/about")
def about():
    return render_template("about.html")

#Route to resources page
@app.route("/resources")
def resources():
    return render_template("resources.html")

#Route to register page
@app.route("/register", methods=["GET", "POST"])
def register():
    # Handle registration form submission
    if request.method == "POST":
        # Get username and password from form
        username = request.form.get("username")
        password = request.form.get("password")

        # Hash the password for secure storage
        hashed_pw = generate_password_hash(password)

        # Connect to database and attempt to insert new user
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed_pw)
            )
            conn.commit()

        # Handle case where username already exists
        except sqlite3.IntegrityError:
            return "Username already exists"

        conn.close()
        return redirect(url_for("login"))

    # Render registration page for GET request
    return render_template("register.html")

#Route to login page
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        # Get username and password from form
        username = request.form.get("username")
        password = request.form.get("password")

        # Connect to database and retrieve user with matching username
        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password FROM users WHERE username = ?",
            (username,)
        )

        user = cursor.fetchone()
        conn.close()

        # Check if user exists and password is correct using hashed password verification
        if user and check_password_hash(user[0], password):
            session["user"] = username
            return redirect(url_for("home"))
        
        # If credentials are invalid, show error message
        else:
            return "Invalid credentials"

    # Render login page for GET request
    return render_template("login.html")

#Route to logout
@app.route("/logout")
def logout():
    # Remove user from sessions to log them out and redirect to login page
    session.pop("user", None)
    return redirect(url_for("login"))

#Route to lessons page
@app.route("/lessons")
def lessons():
    return render_template("lessons.html")

#Routes to specific lessons

# Algebra
@app.route("/algebra_polynomials")
def algebra_polynomials():
    return render_template("algebra_lessons/algebra_polynomials.html")

# Combinatorics
@app.route("/combinatorics_stars_and_bars")
def combinatorics_stars_and_bars():
    return render_template("combinatorics_lessons/combo_stars_and_bars.html")

# Geometry
@app.route("/geometry_law_of_cos")
def geometry_law_of_cos():
    return render_template("geometry_lessons/geometry_law_of_cos.html")

# Number Theory
@app.route("/num_theory_lcm_and_gcd")
def num_theory_lcm_and_gcd():
    return render_template("number_theory_lessons/num_theory_lcm_and_gcd.html")

# Route to user analysis page
@app.route("/analysis")
def analysis():
    # If user is not logged in, redirect to login page since analysis is for logged in users only
    if "user" not in session:
        return redirect(url_for("login"))

    # Get user stats from database and pass to template for rendering
    current_user = User(session["user"])
    stats = current_user.get_stats()

    # Render analysis page with user stats (questions answered, accuracy, streaks, etc.)
    return render_template("analysis.html", stats=stats)

# Difficulty Scale Page

@app.route("/difficulty_scale")
def difficulty_scale():
    return render_template("difficulty_scale.html")

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
