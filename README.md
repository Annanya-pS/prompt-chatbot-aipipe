# Prompt-Driven Chatbot (AIpipe)

## Overview
This project implements a text-only chatbot using a Large Language Model via AIpipe.org.  
It demonstrates prompt engineering, temperature control, token limits, and simulated state.

## Features
- System prompt customization
- Multi-turn chat history
- Temperature control
- Stateless LLM with manual memory
- Streamlit-based UI

## Tech Stack
- Python
- Streamlit
- AIpipe (OpenAI-compatible API)

## Key Concepts
- LLM APIs
- Prompt roles (system, user, assistant)
- Stateless vs stateful chat
- Sampling temperature
- Token limits

## How to Run
```bash
pip install -r requirements.txt
streamlit run app.py
