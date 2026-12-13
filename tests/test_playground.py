from fastapi.testclient import TestClient

from src.api import app
from src.export_utils import generate_json_template, generate_python_snippet

client = TestClient(app)


def test_export_utils():
    config = {
        "model_name": "qwen3-vl:4b",
        "system_prompt": "You are a helpful assistant.",
        "temperature": 0.5,
        "top_p": 0.9,
        "max_tokens": 128,
    }
    user_input = "Hello world"

    json_output = generate_json_template(config, user_input)
    python_output = generate_python_snippet(config, user_input)

    assert "qwen3-vl:4b" in json_output
    assert "You are a helpful assistant." in python_output
    assert "client.chat.completions.create" in python_output


def test_benchmark_endpoint_schema():
    payload = {
        "user_input": "Test prompt",
        "configs": [
            {
                "model_name": "qwen3-vl:4b",
                "system_prompt": "Auditor",
                "temperature": 0.1,
                "top_p": 0.9,
                "max_tokens": 64,
            }
        ],
    }
    response = client.post("/api/benchmark", json=payload)
    assert response.status_code == 200
    assert isinstance(response.json(), list)
