from flask import Flask, request, jsonify
from flask_cors import CORS
from recommender import recommend_recipes

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return "Food Recommender API Running"

@app.route("/recommend")
def recommend():
    ing = request.args.get("ing")

    if not ing:
        return jsonify([])

    results = recommend_recipes(ing)
    return jsonify(results)

if __name__ == "__main__":
    app.run(debug=True)