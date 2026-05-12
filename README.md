# Email Phishing Detection using Gemini LLM

This project analyzes email data using a Large Language Model (Google Gemini) to detect phishing attempts and extract structured security signals.

---

## 🚀 Features

- Batch processing of email JSON files
- LLM-based phishing classification
- Structured JSON output
- Risk scoring (phishing probability + confidence)
- Signal extraction (header, body, UI analysis)
- Token usage + latency tracking
- Structured logging

---

## 🧠 Architecture

- `pipeline.py` → orchestration layer
- `llm_client.py` → Gemini API wrapper
- `utils.py` → parsing + helpers
- `config.py` → centralized configuration
- `logger.py` → structured logging

---

## 📂 Input Format

Each email is a JSON file stored in `data/`.

Example:
```json
{
  "subject": "...",
  "body": "...",
  "sender": "..."
}