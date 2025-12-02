# /home/rajeshcsepec/kaniniassist/test_vertex_ai.py
import vertexai
from vertexai.generative_models import GenerativeModel
import os

PROJECT_ID = "kanassist"
LOCATION = "us-central1"

def test_model_access():
    print(f"Attempting to initialize Vertex AI for project: {PROJECT_ID}, location: {LOCATION}")
    
    # Check if GOOGLE_APPLICATION_CREDENTIALS is set
    credentials_path = os.environ.get("GOOGLE_APPLICATION_CREDENTIALS")
    if credentials_path:
        print(f"Using GOOGLE_APPLICATION_CREDENTIALS from: {credentials_path}")
        if not os.path.exists(credentials_path):
            print(f"Error: Credentials file not found at {credentials_path}")
            return
    else:
        print("Warning: GOOGLE_APPLICATION_CREDENTIALS environment variable is NOT set.")
        print("Ensure you have authenticated or set the variable correctly.")
        # This will likely fail if not set, but we proceed to see the error
        
    try:
        vertexai.init(project=PROJECT_ID, location=LOCATION)
        print("Vertex AI SDK initialized successfully.")
    except Exception as e:
        print(f"Error initializing Vertex AI SDK: {e}")
        print("This indicates an issue with project ID, location, or authentication.")
        return

    try:
        model = GenerativeModel("gemini-2.5-flash")
        print("Gemini 2.5 Flash model loaded successfully.")
        
        print("Sending a test prompt...")
        response = model.generate_content("Hello, what is your purpose?")
        
        print("\n--- Model Response ---")
        print(response.text)
        print("----------------------")
        print("Model access successful!")

    except Exception as e:
        print(f"Error generating response from model: {e}")
        print("This indicates an issue with model access permissions or availability.")

if __name__ == "__main__":
    test_model_access()
