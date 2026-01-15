from flask import Flask, render_template
from cbc_topics import cbc_topics

app = Flask(__name__)

# Welcome page
@app.route("/")
def index():
    return render_template("index.html")

# Select grade page
@app.route("/home")
def home():
    grades = list(cbc_topics.keys())
    return render_template("home.html", grades=grades)

# Show lessons/questions for a grade
@app.route("/lessons/<grade_name>")
def lessons(grade_name):
    topics = cbc_topics.get(grade_name, {})
    return render_template("lesson.html", grade_name=grade_name, topics=topics)

if __name__ == "__main__":
    app.run(debug=True)