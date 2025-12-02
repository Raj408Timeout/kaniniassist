from flask import Flask, render_template, request, jsonify, session
from chatbot import initialize_vertex_ai, get_bot_response
import os

# --- Initialization ---
# Initialize Vertex AI
initialize_vertex_ai()

app = Flask(__name__, template_folder='templates', static_folder='static')
# A secret key is required for Flask session management
app.secret_key = os.urandom(24)


@app.route("/")
def index():
    """Renders the main chat page."""
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    """Handles chat requests."""
    user_message = request.json.get("prompt")
    if not user_message:
        return jsonify({"error": "Prompt is required"}), 400

    # Retrieve chat history from session or initialize it
    chat_history = session.get("chat_history", [])

    # Get bot response (passing the history)
    bot_response, updated_history = get_bot_response(user_message, chat_history)

    # Update session with the new history
    session["chat_history"] = updated_history

    return jsonify({"response": bot_response})

@app.route("/reset", methods=["POST"])
def reset():
    """Resets the chat session."""
    session.pop("chat_history", None)
    return jsonify({"status": "success", "message": "Chat session reset."})


if __name__ == "__main__":
    # Note: Use a production-ready WSGI server like Gunicorn or Waitress for deployment.
    # Example: gunicorn --bind 0.0.0.0:8080 app:app
    app.run(debug=True, port=8081)