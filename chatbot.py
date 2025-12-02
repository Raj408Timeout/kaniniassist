import vertexai
from vertexai.generative_models import GenerativeModel, Part, Content

# --- Configuration ---
# TODO: Replace with your Google Cloud project ID and location
PROJECT_ID = "kanassist"
LOCATION = "us-central1"  # e.g., "us-central1"

model = None

def initialize_vertex_ai():
    """Initializes the Vertex AI SDK with your project and location."""
    try:
        vertexai.init(project=PROJECT_ID, location=LOCATION)
        print("Vertex AI SDK initialized successfully.")
        global model
        # Corrected model name
        model = GenerativeModel("gemini-2.5-flash")
    except Exception as e:
        print(f"Error initializing Vertex AI SDK: {e}")
        print("Please ensure you have authenticated and the project/location are correct.")
        exit()

def get_bot_response(user_prompt, history=None):

    """
    Gets a response from the chatbot, maintaining conversation history.

    Args:
        user_prompt (str): The user's latest message.
        history (list, optional): The existing conversation history. 
                                  Defaults to None.

    Returns:
        tuple: A tuple containing:
            - str: The bot's response text.
            - list: The updated conversation history (a list of Content objects).
    """
    
    if history is None:
        history = []

    try:
        # Re-instantiate Content objects if history is just dicts from JSON session
        # The SDK expects Content objects, not plain dicts
        typed_history = [Content.from_dict(h) for h in history]

        # Start a chat session with the model using the existing history
        chat = model.start_chat(history=typed_history)

        # Send the new message
        response = chat.send_message(user_prompt)

        # The chat.history object is automatically updated by the SDK
        # We convert it to a list of dicts to store it in the Flask session (JSON serializable)
        updated_history = [h.to_dict() for h in chat.history]

        return response.text, updated_history

    except Exception as e:
        print(f"Error generating response from model: {e}")
        # Return the original history on error
        return "Sorry, I encountered an error while generating a response.", history


def chat_with_rajesh_bot():
    """
    Starts a command-line chat session for testing.
    """
    print("\nChatbot is ready! Type 'quit' or 'exit' to end the session.")
    print("-" * 20)

    chat_history = []


    while True:
        # Get input from the user
        user_prompt = input("You: ")

        # Check if the user wants to exit
        if user_prompt.lower() in ["quit", "exit"]:
            print("Bot: Goodbye!")
            break

        bot_response, chat_history = get_bot_response(user_prompt, chat_history)
        print(f"Bot: {bot_response}")

if __name__ == "__main__":
    # Before starting the chat, make sure to initialize Vertex AI
    initialize_vertex_ai()
    
    # Start the chat loop
    chat_with_rajesh_bot()