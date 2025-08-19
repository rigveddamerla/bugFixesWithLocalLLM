# import httpx
# import os

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# async def get_explanation(parsed_logs: str) -> dict:
#     """
#     Call OpenAI API with structured prompt.
#     """
#     prompt = f"""
#     You are an AI error explainer. 
#     Given the following logs/stack trace, identify:
#     1. Root cause (simple terms)
#     2. Suggested fix (actionable)
#     3. Confidence level (low/medium/high)

#     Logs:
#     {parsed_logs}
#     """

#     async with httpx.AsyncClient(timeout=30) as client:
#         response = await client.post(
#             "https://api.openai.com/v1/chat/completions",
#             headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
#             json={
#                 "model": "gpt-4o-mini",
#                 "messages": [{"role": "user", "content": prompt}],
#                 "temperature": 0.2
#             }
#         )
#         data = response.json()
#         content = data["choices"][0]["message"]["content"]

#     # crude parsing — in v1 we expect structured format
#     return {
#         "root_cause": content,
#         "fix": "Check above explanation for fix details.",
#         "confidence": "medium"
#     }

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_logs_with_ollama(log_text: str, model: str = "deepseek-coder:6.7b"):
    prompt = f"Explain the root cause of this error log and suggest fixes:\n\n{log_text}"
    
    response = requests.post(
        OLLAMA_URL,
        json={"model": model, "prompt": prompt}
    )

    if response.status_code == 200:
        return response.json().get("response", "No response from model")
    else:
        return f"Error {response.status_code}: {response.text}"
