from flask import Flask, render_template, request, session, redirect, url_for
import random
import os

app = Flask(__name__)
app.secret_key = "rock,paper,scissors"

choices = ["rock", "paper", "scissors"]


def get_winner(user, computer):
    if user == computer:
        return "Draw!"

    if (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        return "User Wins!"

    return "Computer Wins!"


@app.route("/")
def home():

    if "wins" not in session:
        session["wins"] = 0
        session["losses"] = 0
        session["draws"] = 0

    return render_template(
        "index.html",
        user_choice=None,
        computer_choice=None,
        result=None,
        session=session,
    )


@app.route("/play", methods=["POST"])
def play():

    user_choice = request.form["choice"]
    computer_choice = random.choice(choices)

    result = get_winner(user_choice, computer_choice)

    if result == "User Wins!":
        session["wins"] += 1
    elif result == "Computer Wins!":
        session["losses"] += 1
    else:
        session["draws"] += 1

    return render_template(
        "results.html",
        user_choice=user_choice,
        computer_choice=computer_choice,
        result=result,
        session=session,
    )


@app.route("/reset")
def reset():

    session["wins"] = 0
    session["losses"] = 0
    session["draws"] = 0

    return redirect(url_for("home"))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)