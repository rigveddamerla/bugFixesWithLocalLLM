import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

def analyze_logs_with_ollama(log_text: str, model: str = "deepseek-coder:1.3b"):
    prompt = f"Explain the root cause of this error log and suggest fixes:\n\n{log_text}"
    
    response = requests.post(
        OLLAMA_URL,
        json={"model": model, "prompt": prompt},
        stream=True  # important!
    )

    if response.status_code == 200:
        # output = []
        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode("utf-8"))
                    if "response" in data:
                        print(data["response"],end="",flush=True)
                        # output.append(data["response"])
                    
                    if data.get("done", False):
                        break
                except json.JSONDecodeError:
                    continue
        return "".join(output).strip() or "No response from model"
    else:
        return f"Error {response.status_code}: {response.text}"


if __name__ == "__main__":
    logs = "AttributeError: 'NoneType' object has no attribute 'split'"
    print(analyze_logs_with_ollama(logs))
