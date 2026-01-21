from flask import Flask, render_template, request
from model import recommend
from database import init_db, save_user

app = Flask(__name__)

init_db()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/recommend', methods=['POST'])
def get_recommendation():
    name = request.form['name']
    skill = request.form['skill']
    goal = request.form['goal']

    save_user(name, skill, goal)

    recommendations = recommend(goal, skill)

    return render_template(
        "result.html",
        name=name,
        skill=skill,
        goal=goal,
        path=recommendations
    )

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
