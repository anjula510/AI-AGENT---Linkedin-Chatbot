import gradio as gr
from src.agent.core import Me

# This file is now only responsible for launching the user interface.
if __name__ == "__main__":
    print("Initializing Agent...")
    me_agent = Me()
    print("Launching Gradio Interface...")
    gr.ChatInterface(me_agent.chat, type="messages", title="Anjula's AI Assistant").launch()