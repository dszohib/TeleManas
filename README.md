# TeleManas: Hinglish Mental Health Chatbot

A chatbot that understands Hinglish queries and solves basic mental health problems. 
If it cannot solve the problem, it forwards the query to a human counselor.

## Python Version
Compatible with Python 3.14.1

## Installation

python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## Run Steps

1. Generate Hinglish dataset
python generate_dataset.py

2. Train Chatbot Model
python train_model.py

3. Chat with TeleManas
python chat.py

4. Check queries sent to counselor
models/human_queries.log

## Features

- Hinglish NLP chatbot for mental health
- Automated responses for common queries
- Human handoff for unsolved queries
- Fully Python 3.14.1 compatible

## Author
Zohib Khan# TeleManas
