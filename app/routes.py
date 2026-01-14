from fastapi import APIRouter
from app.schemas import TextRequest, QARequest, LLMResponse
from app.services import LLMService

router = APIRouter()
llm_service = LLMService()

@router.get("/health")
def health_check():
    return {"status": "ok"}

@router.post("/summarize", response_model=LLMResponse)
def summarize(request: TextRequest):
    result = llm_service.summarize(request.text)
    return {"output": result}

@router.post("/classify", response_model=LLMResponse)
def classify(request: TextRequest):
    result = llm_service.classify(request.text)
    return {"output": result}

@router.post("/qa", response_model=LLMResponse)
def question_answering(request: QARequest):
    result = llm_service.answer_question(
        context=request.context,
        question=request.question
    )
    return {"output": result}
