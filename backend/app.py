from flask import Flask, request, jsonify
from flask_cors import CORS

from chatbot.intents import intents
from chatbot.responses import responses

app = Flask(__name__)
CORS(app)

def detect_intent(message):
    message = message.lower()
    scores = {}

    for intent, keywords in intents.items():
        scores[intent] = 0
        for word in keywords:
            if word in message:
                scores[intent] += 1

    # Find intent with highest score
    best_intent = max(scores, key=scores.get)

    if scores[best_intent] == 0:
        return "default"

    return best_intent

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data['message']

    intent = detect_intent(user_message)
    reply = responses[intent]

    return jsonify({"reply": reply})

if __name__ == '__main__':
    app.run(debug=True)