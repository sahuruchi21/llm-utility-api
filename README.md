# LLM Utility API (FastAPI)

A lightweight, production-style FastAPI backend that exposes common LLM-powered utilities such as text summarization, classification, and question answering.

The project is designed with clean architecture, easy testability, and SDK abstraction in mind, making it simple to integrate with ChatGPT (OpenAI), Gemini, vLLM, or any other LLM provider.

---

## 🚀 Features

- RESTful API built with FastAPI
- Clean separation of concerns (routes, services, schemas, config)
- LLM service abstraction (easy to plug in any SDK)
- Safe mock implementation (runs without API keys)
- Automatic Swagger UI for testing
- Basic test coverage using pytest

---

## 🛠 Tech Stack

- Python 3.11
- FastAPI
- Pydantic
- Uvicorn
- Pytest
- python-dotenv

---

## 📁 Project Structure

llm-utility-api/
├── app/
│ ├── main.py # FastAPI entry point
│ ├── routes.py # API endpoints
│ ├── schemas.py # Request/response models
│ ├── services.py # LLM abstraction layer
│ ├── config.py # Environment configuration
│ └── init.py
├── tests/
│ ├── test_health.py
│ └── conftest.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md


---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone <your-github-repo-url>
cd llm-utility-api

##2️⃣ Create virtual environment
python3.11 -m venv venv
source venv/bin/activate

##3️⃣ Install dependencies
pip install -r requirements.txt

Environment Variables

Create a .env file (optional, only if using a real LLM):

LLM_API_KEY=your_openai_api_key
MODEL_NAME=gpt-4o-mini
▶️ Run the API
uvicorn app.main:app


Open Swagger UI:
👉 http://127.0.0.1:8000/docs

📌 API Endpoints
Health Check
GET /health


Response:

{
  "status": "ok"
}

Summarize Text
POST /summarize


Request:

{
  "text": "FastAPI is a modern Python framework for building APIs."
}


Response:

{
  "output": "Summary: FastAPI is a modern Python framework for building APIs...."
}

Classify Text
POST /classify

Question Answering
POST /qa


Request:

{
  "context": "FastAPI is a web framework for building APIs.",
  "question": "What is FastAPI used for?"
}

🧪 Running Tests
pytest


Expected output:

1 passed

🧠 Design Decisions

Service abstraction: LLM logic is isolated in services.py to allow easy SDK replacement.

Environment-based configuration: No secrets are hardcoded.

Fail-safe design: API runs even without external LLM access.

Testability: Pytest setup ensures API reliability.

🔄 Extending the Project

Integrate ChatGPT, Gemini, or vLLM in LLMService

Add streaming responses

Add authentication or rate limiting

Containerize using Docker

📄 License

MIT


---

## ✅ What to do next
1. Paste this into `README.md`
2. `git add README.md`
3. `git commit -m "Add project README"`

If you want, I can now help you:
- ✍️ Write the **submission description**
- 💬 Prepare **interview explanation**
- 🔍 Do a **final repo review**

Just tell me 👍

till expected output inshould include in the readme

Good question 👍
Yes — include examples up to the “Expected output” in your README, but do it selectively and cleanly.

Here’s the rule reviewers follow and what you should include.

✅ What you SHOULD include in README
✔️ Include these sections (important)

API Endpoints

Sample Request

Sample / Expected Response

These make your project:

easy to understand

easy to test

reviewer-friendly

👉 This is exactly what they meant by “Ensure the project is easy to test”.

❌ What you should NOT include

Internal debugging logs

Stack traces

Very long outputs

Raw Swagger screenshots (optional)

✅ Best practice structure (ideal)

For each important endpoint, do this:

### Summarize Text

**Endpoint**


POST /summarize


**Request**
```json
{
  "text": "FastAPI is a modern Python framework for building APIs."
}


Expected Response

{
  "output": "Summary: FastAPI is a modern Python framework for building APIs...."
}


🧪 Running Tests
pytest


Expected output:

1 passed