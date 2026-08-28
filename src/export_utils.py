import json
from typing import Dict, Any


def generate_json_template(config: Dict[str, Any], user_input: str) -> str:
    """Exports model playground settings and prompt into a standardized JSON template."""
    payload = {
        "playground_version": "1.0",
        "configuration": {
            "model": config.get("model_name", "qwen3-vl:4b"),
            "temperature": config.get("temperature", 0.7),
            "top_p": config.get("top_p", 0.9),
            "max_tokens": config.get("max_tokens", 256),
        },
        "prompts": {
            "system_prompt": config.get("system_prompt", ""),
            "user_input": user_input,
        },
    }
    return json.dumps(payload, indent=2)


def generate_python_snippet(config: Dict[str, Any], user_input: str) -> str:
    """Generates an executable Python script snippet using the OpenAI SDK."""
    model = config.get("model_name", "qwen3-vl:4b")
    temp = config.get("temperature", 0.7)
    top_p = config.get("top_p", 0.9)
    max_tokens = config.get("max_tokens", 256)
    sys_prompt = config.get("system_prompt", "").replace('"', '\\"')
    user_prompt = user_input.replace('"', '\\"')

    snippet = f"""import os
from openai import OpenAI

client = OpenAI(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1"),
    api_key="ollama"
)

response = client.chat.completions.create(
    model="{model}",
    messages=[
        {{"role": "system", "content": "{sys_prompt}"}},
        {{"role": "user", "content": "{user_prompt}"}}
    ],
    temperature={temp},
    top_p={top_p},
    max_tokens={max_tokens}
)

print(response.choices[0].message.content)
"""
    return snippet