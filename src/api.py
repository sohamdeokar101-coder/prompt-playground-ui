import os
import time
from typing import Any

from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="Prompt Playground Benchmarking Backend")


class ModelConfig(BaseModel):
    model_name: str
    system_prompt: str
    temperature: float = 0.7
    top_p: float = 0.9
    max_tokens: int = 256


class ExecutionRequest(BaseModel):
    user_input: str
    configs: list[ModelConfig]


def get_openai_client():
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    return OpenAI(base_url=base_url, api_key="ollama")


@app.post("/api/benchmark")
def run_benchmark(req: ExecutionRequest) -> list[dict[str, Any]]:
    """Executes prompt against multiple configurations and computes response metrics."""
    client = get_openai_client()
    results = []

    for config in req.configs:
        start_time = time.time()
        try:
            response = client.chat.completions.create(
                model=config.model_name,
                messages=[
                    {"role": "system", "content": config.system_prompt},
                    {"role": "user", "content": req.user_input},
                ],
                temperature=config.temperature,
                top_p=config.top_p,
                max_tokens=config.max_tokens,
            )
            elapsed_time = round(time.time() - start_time, 3)
            completion_text = response.choices[0].message.content.strip()
            tokens_used = response.usage.total_tokens if response.usage else 0

            results.append(
                {
                    "model_name": config.model_name,
                    "system_prompt": config.system_prompt,
                    "temperature": config.temperature,
                    "top_p": config.top_p,
                    "max_tokens": config.max_tokens,
                    "output_text": completion_text,
                    "latency_seconds": elapsed_time,
                    "tokens_used": tokens_used,
                    "status": "success",
                }
            )
        except Exception as e:
            elapsed_time = round(time.time() - start_time, 3)
            results.append(
                {
                    "model_name": config.model_name,
                    "system_prompt": config.system_prompt,
                    "temperature": config.temperature,
                    "top_p": config.top_p,
                    "max_tokens": config.max_tokens,
                    "output_text": f"Error: {str(e)}",
                    "latency_seconds": elapsed_time,
                    "tokens_used": 0,
                    "status": "error",
                }
            )

    return results
