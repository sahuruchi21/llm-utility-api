from pydantic import BaseModel

class TextRequest(BaseModel):
    text: str

class QARequest(BaseModel):
    context: str
    question: str

class LLMResponse(BaseModel):
    output: str
