from fastapi import FastAPI,HTTPException

from backend.schemas import TextRequest,TextResponse
from backend.guardrails import check_input,check_output
from backend.services.llm_service import generate_text


app=FastAPI(
    title="AI Text Assistant",
    description="Text processing API with input and output guardrails",
    version="1.0.0",

)

@app.get("/health")
def health_check():
    return {"status":"ok"}

@app.post("/chat",response_model=TextResponse)
def process_text(request: TextRequest) -> TextResponse:
    input_result=check_input(request.text)
    if not input_result.allowed:
        return TextResponse(
            answer='',
            status="blocked",
            message="Ther request was blocked by input seafty check",
        )
    try:
        generated_answer=generate_text(
            input_result.text,
            request.task,

        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="The AI service could not process your request",
        ) from None
    output_result=check_output(generated_answer)

    if not output_result.allowed:
        return TextResponse(
            answer="",
            status="blocked",
            message="The output was blocked by output seafty check",
        )
    message = "Completed successfully."

    if input_result.reasons or output_result.reasons:
        message = (
            "Completed with sensitive patterns redacted. "
            "Review the result before using it."
        )

    return TextResponse(
        answer=output_result.text,
        status="success",
        message=message,
    )    

