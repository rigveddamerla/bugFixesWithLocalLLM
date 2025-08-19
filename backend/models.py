from pydantic import BaseModel

class LogRequest(BaseModel):
    logs: str

class Explanation(BaseModel):
    root_cause: str
    fix: str
    confidence: str
