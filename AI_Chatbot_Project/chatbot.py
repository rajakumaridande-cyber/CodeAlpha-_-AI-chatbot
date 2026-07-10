import json
import random
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# -----------------------------
# Load Training Data
# -----------------------------

with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)


questions = []
tags = []

for intent in data["intents"]:

    for pattern in intent["patterns"]:

        questions.append(pattern)

        tags.append(intent["tag"])


# -----------------------------
# Text Cleaning
# -----------------------------

def preprocess(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9 ]", "", text)

    return text.strip()


clean_questions = [preprocess(q) for q in questions]


# -----------------------------
# Train TF-IDF Model
# -----------------------------

vectorizer = TfidfVectorizer()

training_vectors = vectorizer.fit_transform(clean_questions)


# -----------------------------
# Default Responses
# -----------------------------

fallback_responses = [

    "I'm sorry, I couldn't understand your question. Could you please rephrase it?",

    "Can you explain your question differently?",

    "I don't have an answer for that yet. Please ask another internship-related question.",

    "I'm still learning. Try asking about internships, certificates, projects or services."

]


# -----------------------------
# Main Chatbot Function
# -----------------------------

def chatbot_response(user_message):

    user_message = preprocess(user_message)

    user_vector = vectorizer.transform([user_message])

    similarity = cosine_similarity(
        user_vector,
        training_vectors
    )

    best_match = similarity.argmax()

    confidence = similarity[0][best_match]

    # Confidence threshold
    if confidence < 0.35:

        return random.choice(fallback_responses)

    matched_tag = tags[best_match]

    for intent in data["intents"]:

        if intent["tag"] == matched_tag:

            return random.choice(intent["responses"])

    return random.choice(fallback_responses)