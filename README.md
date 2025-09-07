---
title: LinkedIn_Chatbot
app_file: app.py
sdk: gradio
sdk_version: 5.42.0
---
my_agent_project/
├── .env                  # Store secrets like API keys. Never commit this to git.
├── .gitignore            # Specify files/directories for git to ignore.
├── README.md             # High-level description of your project.
├── requirements.txt      # List of Python dependencies (e.g., openai, gradio, pypdf).
├── app.py                # The main entry point to launch the Gradio web application.
├── build_vector_store.py # A one-time script to create and save your RAG index.
│
├── data/                 # All raw source documents for your agent's knowledge base.
│   ├── Profile.pdf
│   └── summary.txt
│
├── vector_store/         # The output directory for the generated RAG index.
│   └── faiss_index       # (This will be created by build_vector_store.py)
│
└── src/                  # The main source code for your application.
    ├── __init__.py       # Makes 'src' a Python package.
    │
    ├── agent/
    │   ├── __init__.py
    │   └── core.py       # Contains the main Agent class (your `Me` class) and the chat loop.
    │
    ├── config.py         # Handles loading configurations and environment variables.
    │
    ├── rag/
    │   ├── __init__.py
    │   ├── indexer.py    # Logic for loading data, chunking, embedding, and saving the index.
    │   └── retriever.py  # Logic for loading the saved index and retrieving documents.
    │
    └── tools/
        ├── __init__.py
        ├── definitions.py # The actual Python functions for your tools (e.g., check_availability).
        └── schemas.py     # The JSON schemas that describe your tools to the LLM.