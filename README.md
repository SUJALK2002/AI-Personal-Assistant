# 🤖 AI Personal Assistant

<img width="1068" height="847" alt="image" src="https://github.com/user-attachments/assets/23f681ec-62fe-429b-9816-2b18d93b05ef" />

An AI-powered web application built with **Flask** and **Groq LLM API** that allows users to:

- 💬 Ask general questions
- 📧 Summarize emails into concise 2–3 sentence summaries

The application features a clean and responsive web interface and uses the Groq API for fast AI inference.

---

## 🚀 Features

- AI-powered chatbot
- Email summarization
- Fast responses using Groq LLM
- Simple Flask backend
- Responsive UI using HTML, CSS, and JavaScript
- REST API endpoints

---

## 🛠️ Tech Stack

### Backend
- Python
- Flask
- Groq API
- python-dotenv

### Frontend
- HTML
- CSS
- JavaScript

---

## 📂 Project Structure

```
AI-Personal-Assistant/
│
├── app.py
├── .env
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/AI-Personal-Assistant.git

cd AI-Personal-Assistant
```

### 2. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

You can generate your API key from:

https://console.groq.com/keys

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📌 API Endpoints

### Home

```
GET /
```

Loads the web interface.

---

### Ask AI

```
POST /ask
```

Request

```
question=What is Artificial Intelligence?
```

Response

```json
{
    "response": "Artificial Intelligence (AI) is..."
}
```

---

### Summarize Email

```
POST /summarize
```

Request

```
email=Paste your email here...
```

Response

```json
{
    "response": "The email discusses..."
}
```

---

## 📸 Features

✔ Ask any question

✔ Email summarization

✔ Fast AI responses

✔ Clean UI

✔ RESTful API

---

## 📦 Requirements

- Python 3.10+
- Flask
- Groq
- python-dotenv

---

## 📄 requirements.txt

```
Flask
groq
python-dotenv
```

---

## 🔮 Future Improvements

- Chat history
- Conversation memory
- Dark mode
- Streaming AI responses
- File upload support
- PDF summarization
- Multiple LLM support (OpenAI, Groq, Gemini)

---

## 👨‍💻 Author

**Sujal Kalamkar**

GitHub: https://github.com/SUJALK2002


