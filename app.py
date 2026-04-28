# ================================
# Imports
# ================================
import gradio as gr
import requests
import os
from dotenv import load_dotenv

# ================================
# Load Environment Variables
# ================================
load_dotenv()

MASTER_KEY = os.getenv("LITELLM_MASTER_KEY", "sk-1234")

# ================================
# LiteLLM Gateway Config
# Use environment variable for Docker, fallback for local
# ================================
BASE_URL = os.getenv("LITELLM_BASE_URL", "http://127.0.0.1:4000")

HEADERS = {
    "Authorization": f"Bearer {MASTER_KEY}"
}

# ================================
# Chat Function
# ================================
def predict(message, history):
    """
    Sends user message to LiteLLM proxy and returns model response.

    Args:
        message (str): Current user input
        history (list): Chat history (not used yet, but available)

    Returns:
        str: Model-generated response or error message
    """
    try:
        response = requests.post(
            f"{BASE_URL}/v1/chat/completions",
            headers={**HEADERS, "Content-Type": "application/json"},
            json={
                "model": "gemini-chat",
                "messages": [
                    {"role": "user", "content": message}
                ]
            }
        )
        response.raise_for_status()
        res_json = response.json()
        return res_json["choices"][0]["message"]["content"]

    except Exception as e:
        return f"❌ Error: {str(e)}"

# ================================
# Gradio UI
# ================================
demo = gr.ChatInterface(fn=predict)

# ================================
# Run App
# ================================
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",  # Required for Docker
        server_port=7860,
        debug=True
    )
