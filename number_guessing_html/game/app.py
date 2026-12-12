
from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

# Store game data
game = {
    "secret_number": None,
    "max_number": 10,
    "max_attempts": 5,
    "attempts": 0,
    "total_score": 0,
    "base_points": 10,
    "game_over": False
}


@app.route("/start", methods=["POST"])
def start_game():
    data = request.json
    difficulty = data.get("difficulty", "easy")

    if difficulty == "easy":
        game["max_number"] = 10
        game["max_attempts"] = 5
        game["base_points"] = 10

    elif difficulty == "medium":
        game["max_number"] = 50
        game["max_attempts"] = 7
        game["base_points"] = 20

    elif difficulty == "hard":
        game["max_number"] = 100
        game["max_attempts"] = 10
        game["base_points"] = 30

    else:
        return jsonify({"error": "Invalid difficulty"}), 400

    game["secret_number"] = random.randint(1, game["max_number"])
    game["attempts"] = 0
    game["game_over"] = False

    return jsonify({
        "message": "New game started!",
        "max_number": game["max_number"],
        "max_attempts": game["max_attempts"],
        "attempts": 0,
        "total_score": game["total_score"]
    })


@app.route("/guess", methods=["POST"])
def check_guess():
    if game["secret_number"] is None or game["game_over"]:
        return jsonify({"error": "Start a new game first"}), 400

    data = request.json
    guess = data.get("guess")

    if type(guess) is not int or not 1 <= guess <= game["max_number"]:
        return jsonify({"error": "Enter a valid number"}), 400

    game["attempts"] += 1

    if guess == game["secret_number"]:
        bonus = (game["max_attempts"] - game["attempts"]) * 2
        round_score = game["base_points"] + bonus
        game["total_score"] += round_score
        game["game_over"] = True

        return jsonify({
            "message": f"Correct! You won {round_score} points!",
            "result": "won",
            "attempts": game["attempts"],
            "round_score": round_score,
            "total_score": game["total_score"]
        })

    if game["attempts"] >= game["max_attempts"]:
        game["game_over"] = True

        return jsonify({
            "message": f"Game Over! The number was {game['secret_number']}.",
            "result": "lost",
            "attempts": game["attempts"],
            "total_score": game["total_score"]
        })

    hint = "Too low! Try again." if guess < game["secret_number"] else "Too high! Try again."

    return jsonify({
        "message": hint,
        "result": "continue",
        "attempts": game["attempts"],
        "total_score": game["total_score"]
    })


if __name__ == "__main__":
    app.run(debug=True)
