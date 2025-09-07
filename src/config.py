import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv(override=True)

# Centralized access to all environment variables
PUSHOVER_TOKEN = os.getenv("PUSHOVER_TOKEN")
PUSHOVER_USER = os.getenv("PUSHOVER_USER")
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')