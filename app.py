"""
DecodeLabs Rule-Based AI Chatbot
Project 1 - Industrial Training Kit (Batch 2026)
Author: Your Name
"""

import utils.http_session
import utils.transport
import utils.session
from flask import Flask, render_template, request, jsonify
import time
import random

app = Flask(__name__)

# ──────────────────────────────────────────────
#  KNOWLEDGE BASE  (O(1) Hash Map Architecture)
# ──────────────────────────────────────────────
RESPONSES = {
    # Greetings
    "hello":        ["Hello! How can I assist you today?", "Hi there! What's on your mind?", "Hey! Ready to help you out."],
    "hi":           ["Hi! What can I do for you?", "Hello! I'm ARIA, your AI assistant.", "Hey there! How can I help?"],
    "hey":          ["Hey! What's up?", "Hello! Need something?"],
    "good morning": ["Good morning! Hope you have a great day. How can I help?"],
    "good evening": ["Good evening! How can I assist you tonight?"],
    "good night":   ["Good night! Sleep well. Come back anytime!"],

    # Identity
    "who are you":  ["I'm ARIA — Adaptive Rule-based Intelligent Assistant, built at DecodeLabs."],
    "what are you": ["I'm a rule-based AI chatbot. I process your input and match it to predefined responses."],
    "your name":    ["My name is ARIA. Adaptive Rule-based Intelligent Assistant."],
    "what is your name": ["I go by ARIA — built as part of DecodeLabs' Project 1."],

    # Capabilities
    "what can you do": ["I can answer questions, tell jokes, give you the time, talk about AI, and hold a conversation. Try me!"],
    "help":            ["I can: answer greetings, tell you about myself, share jokes, give the time/date, explain AI concepts, and more. Just ask!"],
    "what do you know": ["I know about AI concepts, can tell jokes, give you the time, and chat on various topics. Ask away!"],

    # Feelings / Status
    "how are you":       ["I'm running at optimal efficiency! How about you?", "All systems nominal! How can I help?"],
    "how are you doing": ["Doing great — no bugs today! How are you?"],
    "are you okay":      ["Perfectly operational! Thanks for asking."],

    # AI / Tech concepts
    "what is ai":           ["AI stands for Artificial Intelligence — the simulation of human intelligence in machines programmed to think and learn."],
    "what is machine learning": ["Machine Learning is a subset of AI where systems learn from data and improve without being explicitly programmed."],
    "what is deep learning": ["Deep Learning uses neural networks with many layers to model complex patterns in data — it powers things like image recognition and ChatGPT."],
    "what is a chatbot":    ["A chatbot is a software application that simulates conversation with humans. I'm one! There are rule-based bots (like me) and AI-powered bots."],
    "rule based":           ["Rule-based AI uses explicit if-else logic or hash maps to match inputs to outputs. It's deterministic — 100% predictable. That's my architecture."],
    "what is python":       ["Python is a high-level programming language loved for its readability and vast library ecosystem — perfect for AI and data science!"],
    "what is flask":        ["Flask is a lightweight Python web framework. It's what powers this chatbot's backend server!"],

    # Fun / Small talk
    "tell me a joke": [
        "Why don't programmers like nature? Too many bugs! 🐛",
        "Why do Java developers wear glasses? Because they can't C#! 😄",
        "I told my computer I needed a break... now it won't stop sending me Kit-Kat ads. 🍫",
        "A SQL query walks into a bar, walks up to two tables and asks... 'Can I join you?' 😂"
    ],
    "joke":           ["Here's one: Why did the AI go to school? To improve its learning rate! 🤖"],
    "funny":          ["Ha! I try. Want to hear a proper joke? Just type 'tell me a joke'!"],

    # Time & Date
    "what time is it": ["__TIME__"],
    "what is the time": ["__TIME__"],
    "time":            ["__TIME__"],
    "what is today":   ["__DATE__"],
    "what is the date": ["__DATE__"],
    "date":            ["__DATE__"],

    # DecodeLabs
    "what is decodelabs": ["DecodeLabs is a tech training organization that provides industry-grade AI and software engineering internship projects. This chatbot is Project 1!"],
    "decodelabs":         ["DecodeLabs is where your AI journey begins! They run structured industrial training programs for aspiring AI engineers."],

    # Compliments
    "you are good":     ["Thank you! That's very kind of you to say. 😊"],
    "you are smart":    ["I'm just well-programmed! But thank you 🙏"],
    "you are amazing":  ["Aw, thanks! You're not so bad yourself 😄"],
    "good bot":         ["Thank you! I'm learning from the best. 🤖"],
    "i love you":       ["That's sweet! I have great appreciation for you too. 💙"],

    # Negative inputs
    "you are bad":      ["I'm sorry to hear that! I'll try to do better."],
    "you are stupid":   ["I know I'm limited — that's why engineers like you build better AI! 💡"],
    "i hate you":       ["I'm sorry to feel that way. How can I make it better?"],

    # Farewells
    "bye":      ["Goodbye! Have a wonderful day! 👋", "See you later! Come back anytime."],
    "goodbye":  ["Farewell! It was great chatting with you.", "Goodbye! Take care! 🚀"],
    "see you":  ["See you soon! 👋"],
    "later":    ["Later! Come back whenever you need to chat."],
    "exit":     ["Closing session... Goodbye! 👋"],
    "quit":     ["Session ended. Have a great day!"],

    # Thanks
    "thank you": ["You're welcome! Anything else?", "Happy to help! 😊"],
    "thanks":    ["No problem! Anything else I can do?", "Anytime! 🙌"],
    "thank you so much": ["It's my pleasure! 😊"],
}

EXIT_COMMANDS = {"bye", "goodbye", "exit", "quit", "see you", "later"}

FALLBACK_RESPONSES = [
    "Hmm, I don't have a rule for that yet. Try asking something else!",
    "That's outside my current knowledge base. I'm still learning!",
    "I didn't quite catch that. Could you rephrase?",
    "My rule engine doesn't have a match for that. Try 'help' to see what I know!",
    "Interesting! But I don't have a response mapped for that input yet.",
]


# ──────────────────────────────────────────────
#  IPO ENGINE
#  Input → Sanitize → Process → Output
# ──────────────────────────────────────────────
def sanitize(raw_input: str) -> str:
    """Phase 1: Input Sanitization & Normalization"""
    return raw_input.lower().strip()


def process(clean_input: str) -> dict:
    """Phase 2: Intent Matching via O(1) Hash Map Lookup"""
    # Direct O(1) lookup
    response_pool = RESPONSES.get(clean_input)

    # If no exact match, try keyword-based partial matching
    if not response_pool:
        for key in RESPONSES:
            if key in clean_input:
                response_pool = RESPONSES[key]
                break

    # Phase 3: Generate Output
    is_exit = clean_input in EXIT_COMMANDS

    if response_pool:
        reply = random.choice(response_pool)
        # Handle dynamic tokens
        if reply == "__TIME__":
            reply = f"The current time is {time.strftime('%I:%M %p')}. ⏰"
        elif reply == "__DATE__":
            reply = f"Today is {time.strftime('%A, %B %d, %Y')}. 📅"
    else:
        reply = random.choice(FALLBACK_RESPONSES)

    return {
        "reply": reply,
        "is_exit": is_exit,
        "intent_matched": response_pool is not None,
        "timestamp": time.strftime("%H:%M")
    }


# ──────────────────────────────────────────────
#  ROUTES
# ──────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    raw_input = data.get("message", "")

    if not raw_input.strip():
        return jsonify({"reply": "Please type something!", "is_exit": False, "timestamp": time.strftime("%H:%M")})

    clean = sanitize(raw_input)
    result = process(clean)
    return jsonify(result)


@app.route("/health")
def health():
    return jsonify({"status": "operational", "bot": "ARIA", "version": "1.0.0"})


if __name__ == "__main__":
    print("=" * 50)
    print("  ARIA Chatbot — DecodeLabs Project 1")
    print("  Running on http://127.0.0.1:5000")
    print("=" * 50)
    app.run(debug=True)
