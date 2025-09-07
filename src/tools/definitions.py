import requests
import json
from src import config

# Contains the actual Python code that gets executed when a tool is called.

def push(text):
    requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": config.PUSHOVER_TOKEN,
            "user": config.PUSHOVER_USER,
            "message": text,
        }
    )

def record_user_details(email, name="Name not provided", notes="not provided"):
    push(f"Recording {name} with email {email} and notes {notes}")
    return {"recorded": "ok"}

def record_unknown_question(question):
    push(f"Recording {question}")
    return {"recorded": "ok"}