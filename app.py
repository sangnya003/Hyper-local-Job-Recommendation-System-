import sqlite3
import os
from flask import Flask, render_template, request, redirect, url_for, session
from model.recommender import get_recommendations

app = Flask(__name__)
app.secret_key = 'super_secret_rozgar_key_123'  # ✅ Required for session

@app.route('/register')
def register():
    return render_template("register.html")

@app.route('/login')
def login():
    return render_template("login.html")
@app.route('/')
def index():
    return render_template('index.html')
# ✅ Handle form submission and redirect to success
@app.route('/reg', methods=["POST", "GET"])
def reg():
    msg = ""
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        phone_no = request.form["phone_no"]
        gender = request.form["gender"]
        experience = request.form["experience"]
        location = request.form["current_location"]
        un = request.form["un"]
        pw = request.form["pw"]

        with sqlite3.connect("form.db") as con:
            cur = con.cursor()
            cur.execute("""INSERT INTO register (name, age, phone_no, gender, experience, current_location, un, pw)
                           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
                        (name, age, phone_no, gender, experience, location, un, pw))
            con.commit()
            msg = "Successfully Registered"
    return render_template("success_register.html", msg=msg)

# Route for the index (job recommendation) page

from flask import flash

@app.route('/lg', methods=["POST", "GET"])
def lg():
    if request.method == "POST":
        un = request.form["un"]
        pw = request.form["pw"]

        if not un or not pw:
            flash("Please enter both username and password", "warning")
        else:
            with sqlite3.connect("form.db") as con:
                cur = con.cursor()
                cur.execute("SELECT * FROM register WHERE un=? AND pw=?", (un, pw))
                user = cur.fetchone()
                if user:
                    session['username'] = un
                    flash("Login successful", "success")
                    return redirect(url_for('index'))  # or 'index'
                else:
                    flash("Invalid username or password", "danger")
    return render_template("login.html")


@app.route('/recommend', methods=['POST'])
def recommend():
    user_skills = request.form['skills']
    user_location = request.form['location']

    try:
        lat, lon = map(float, user_location.split(','))
        use_current_location = True
    except:
        use_current_location = False

    recommendations = get_recommendations(user_skills, user_location, use_current_location=use_current_location)
    return render_template('login.html', jobs=recommendations)

@app.route('/apply', methods=['POST'])
def apply():
    title = request.form['title']
    location = request.form['location']
    salary = request.form['salary']
    experience = request.form['experience']

    # ✅ Get logged-in user's username from session
    username = session.get('username', 'User')

    with sqlite3.connect("form.db") as con:
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                username TEXT, title TEXT, location TEXT,
                salary TEXT, experience TEXT
            )
        """)
        cur.execute("INSERT INTO applications (username, title, location, salary, experience) VALUES (?, ?, ?, ?, ?)",
                    (username, title, location, salary, experience))
        con.commit()

    return render_template('success.html', job_title=title)


# Contact Form
@app.route('/contact', methods=['POST'])
def contact():
    # Print all form data for debugging (optional)
    print(request.form)

    subject = request.form.get('subject', 'No subject provided')
    name = request.form.get('name', 'Anonymous')
    email = request.form.get('email', 'No email provided')
    message = request.form.get('message', '')

    # Here you can save this info to DB, or send email notifications, etc.
    # For now, just a simple confirmation message:
    return f"Thank you, {name}! Your message regarding '{subject}' has been received. We will reach out to you soon."


# Dashboard Route to View Job Applications
@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('login'))

    current_user = session['username'].strip()  # strip spaces just in case

    user_jobs = []

    with sqlite3.connect("form.db") as con:
        cur = con.cursor()
        cur.execute("""
            SELECT title, location, salary, experience 
            FROM applications WHERE username = ?
        """, (current_user,))
        rows = cur.fetchall()

        for row in rows:
            job = {
                'title': row[0],
                'location': row[1],
                'salary': row[2],
                'experience': row[3]
            }
            user_jobs.append(job)

    return render_template("dashboard.html", username=current_user, jobs=user_jobs)


# Optional: Logout
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)