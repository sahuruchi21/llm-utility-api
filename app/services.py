from app.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.LLM_API_KEY
        self.model = settings.MODEL_NAME

    def summarize(self, text: str) -> str:
        # Mock implementation (safe fallback)
        return f"Summary: {text[:100]}..."

    def classify(self, text: str) -> str:
        # Mock classification
        return "Neutral"

    def answer_question(self, context: str, question: str) -> str:
        return f"Answer to '{question}' based on provided context."
