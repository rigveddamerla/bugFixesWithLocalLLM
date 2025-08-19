from fastapi import FastAPI
from models import LogRequest, Explanation
from parsers import parse_logs
from ai_service import get_explanation

app = FastAPI()

@app.post("/explain", response_model=Explanation)
async def explain_error(payload: LogRequest):
    parsed = parse_logs(payload.logs)
    ai_response = await get_explanation(parsed)

    return Explanation(
        root_cause=ai_response["root_cause"],
        fix=ai_response["fix"],
        confidence=ai_response["confidence"]
    )
