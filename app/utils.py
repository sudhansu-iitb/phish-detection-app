import json


def load_file(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def safe_parse_llm_output(text: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        cleaned = text.strip()

        if cleaned.startswith("```"):
            cleaned = cleaned.strip("```")
            cleaned = cleaned.replace("json", "").strip()

        return json.loads(cleaned)
    
import time


def timer():
    start = time.time()

    def stop():
        return time.time() - start

    return stop