from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    user = {
        "name": "Rama",
        "age": 22,
        "is_admin": True
    }

    skills = ["Python", "Flask", "HTML", "CSS"]

    return render_template(
        "index.html",
        user=user,
        skills=skills
    )

@app.route("/about")
def about():
    company = {
        "name": "Flask",
        "year": 2026
    }
    return render_template("about.html", company=company)

@app.route("/team")
def team():
    members = [
        {"name": "Rama", "role": "Backend", "active": True},
        {"name": "Ahmad", "role": "Frontend", "active": False},
        {"name": "Sara", "role": "UI/UX", "active": True},
    ]
    return render_template("team.html", members=members)

if __name__ == "__main__":
    app.run(debug=True)
