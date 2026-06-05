# ARIA — Rule-Based AI Chatbot
### DecodeLabs Industrial Training Kit · Project 1 · Batch 2026

> A professional, publishable rule-based AI chatbot built with Python Flask and a dark cyberpunk web UI.

---

## Project Structure

```
decodelabs-chatbot/
├── app.py                  # Flask backend + IPO chatbot engine
├── requirements.txt        # Python dependencies
├── Procfile                # For Render/Railway deployment
├── templates/
│   └── index.html          # Chat UI (HTML)
└── static/
    ├── css/
    │   └── style.css       # Dark cyberpunk design
    └── js/
        └── chat.js         # Frontend chat logic
```

---

## How to Run Locally

### Step 1 — Make sure Python is installed
```bash
python --version
# Should show Python 3.9 or higher
```

### Step 2 — Create a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac / Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Run the app
```bash
python app.py
```

### Step 5 — Open in browser
```
http://127.0.0.1:5000
```

---

## How to Deploy Online (Free)

### Option A — Render.com (Recommended, Free)
1. Push this project to GitHub
2. Go to https://render.com → New → Web Service
3. Connect your GitHub repo
4. Set:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Click **Deploy** → Get a live public URL!

### Option B — Railway.app
1. Push to GitHub
2. Go to https://railway.app → New Project → Deploy from GitHub
3. It auto-detects Flask. Click Deploy.
4. Get a public URL instantly.

### Option C — PythonAnywhere (Free, beginner friendly)
1. Create free account at https://pythonanywhere.com
2. Upload all files via Files tab
3. Go to Web tab → Add new web app → Flask
4. Set source directory to your project folder

---

## Architecture Overview

```
USER INPUT
    │
    ▼
[ SANITIZATION ]  →  raw.lower().strip()
    │
    ▼
[ O(1) HASH MAP LOOKUP ]  →  responses.get(clean_input)
    │
    ├── Match Found → random.choice(response_pool)
    └── No Match    → random.choice(FALLBACK_RESPONSES)
    │
    ▼
[ OUTPUT ]  →  JSON response → rendered in browser
```

**Why Dictionary over if-elif?**
- if-elif ladder: O(n) — gets slower as rules grow
- Dictionary lookup: O(1) — always instant, regardless of how many rules you add

---

## Expanding the Bot

To add new intents, simply add to `RESPONSES` in `app.py`:

```python
"your intent": ["Response option 1", "Response option 2"],
```

Example:
```python
"tell me about python": [
    "Python is a high-level language known for simplicity and power.",
    "Python is the most popular language for AI and data science!"
],
```

---

## Tech Stack

| Layer    | Technology          |
|----------|---------------------|
| Backend  | Python 3 + Flask    |
| Engine   | Dictionary (O(1))   |
| Frontend | HTML + CSS + JS     |
| Deploy   | Gunicorn + Render   |
| Design   | Dark Cyberpunk UI   |

---

*DecodeLabs · Batch 2026 · Project 1 Complete*
