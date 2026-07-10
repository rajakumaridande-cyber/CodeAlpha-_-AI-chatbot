from flask import Flask, render_template, request, jsonify
from chatbot import chatbot_response
from database import create_database, save_chat, get_chat_history

app = Flask(__name__)

# Create database when application starts
create_database()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    try:

        data = request.get_json()

        if not data or "message" not in data:
            return jsonify({
                "reply": "Invalid request."
            }), 400

        user_message = data["message"].strip()

        if user_message == "":
            return jsonify({
                "reply": "Please enter a message."
            })

        bot_reply = chatbot_response(user_message)

        # Save conversation
        save_chat(user_message, bot_reply)

        return jsonify({
            "reply": bot_reply
        })

    except Exception as e:

        print("Error:", e)

        return jsonify({
            "reply": "Sorry! Something went wrong."
        })


@app.route("/history")
def history():

    chats = get_chat_history()

    return render_template(
        "history.html",
        chats=chats
    )


@app.errorhandler(404)
def page_not_found(e):

    return "<h2>404 - Page Not Found</h2>",404


@app.errorhandler(500)
def internal_error(e):

    return "<h2>500 - Internal Server Error</h2>",500


if __name__ == "__main__":

    app.run(debug=True)