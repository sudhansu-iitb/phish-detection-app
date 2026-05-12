import os
import json

from config import (
    DATA_DIR,
    OUTPUT_FILE,
    SYSTEM_PROMPT_PATH,
    OUTPUT_SCHEMA_PATH
)

from utils import load_file, load_json, safe_parse_llm_output, timer
from llm_client import call_llm
from logger import get_logger


logger = get_logger()

SYSTEM_PROMPT = load_file(SYSTEM_PROMPT_PATH)
OUTPUT_SCHEMA = load_file(OUTPUT_SCHEMA_PATH)


def build_prompt(email_json):
    return f"""
{SYSTEM_PROMPT}

### OUTPUT SCHEMA
{OUTPUT_SCHEMA}

### EMAIL INPUT JSON
{json.dumps(email_json, indent=2)}
"""


def process_emails():
    results = []

    for file_name in os.listdir(DATA_DIR):
        if not file_name.endswith(".json"):
            continue

        file_path = os.path.join(DATA_DIR, file_name)
        email_json = load_json(file_path)

        prompt = build_prompt(email_json)

        stop_timer = timer()

        try:
            logger.info(f"START processing {file_name}")

            llm_result = call_llm(prompt)

            raw_text = llm_result["text"]
            usage = llm_result["usage"]

            parsed = safe_parse_llm_output(raw_text)

            latency = round(stop_timer(), 3)

            # results.append({
            #     "file": file_name,
            #     "output": parsed,
            #     "meta": {
            #         "status": "success",
            #         "latency_sec": latency
            #     }
            # })

            results.append({
                "file": file_name,
                "output": parsed,
                "meta": {
                    "status": "success",
                    "latency_sec": latency,
                    "tokens": {
                        "input": getattr(usage, "prompt_token_count", None),
                        "output": getattr(usage, "candidates_token_count", None),
                        "total": getattr(usage, "total_token_count", None)
                    }
                }
            })
            
            logger.info(f"SUCCESS {file_name} | latency={latency}s")

        except Exception as e:
            latency = round(stop_timer(), 3)

            logger.error(f"FAILED {file_name} | error={str(e)}")

            results.append({
                "file": file_name,
                "error": str(e),
                "meta": {
                    "status": "failed",
                    "latency_sec": latency
                }
            })

    return results


def save_results(results):
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)


def run_pipeline():
    logger.info("PIPELINE STARTED")

    results = process_emails()
    save_results(results)

    logger.info(f"PIPELINE DONE | output={OUTPUT_FILE}")