# 🧪 Prompt Engineering & Model Playground UI

[![CI](https://github.com/sohamdeokar101-coder/prompt-playground-ui/actions/workflows/ci.yml/badge.svg)](https://github.com/sohamdeokar101-coder/prompt-playground-ui/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/python-3.10%2B-blue) [![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)


[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-red.svg)](https://streamlit.io/)
[![PyTest](https://img.shields.io/badge/PyTest-Passed-brightgreen.svg)](https://docs.pytest.org/)

An interactive web-based playground for prompt engineers and AI developers to test, compare, and benchmark system prompts side-by-side across custom parameter configurations (Temperature, Top-P, Max Tokens).

---

## 🏛️ System Architecture

```text
┌──────────────────────────────────────────────────────────────────────────┐
│                          STREAMLIT PLAYGROUND UI                         │
│  • Side-by-Side Dual Pane Execution Layout                               │
│  • Configurable Parameters: Temperature, Top-P, Max Token Limit          │
│  • Template Exporters: JSON Configs & Python Code Snippets               │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ HTTP POST Benchmark Request
                                     ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                       FASTAPI BENCHMARK BACKEND API                      │
│  • Endpoint: `/api/benchmark`                                            │
│  • Latency & Token Usage Benchmark Tracker                               │
└────────────────────────────────────┬─────────────────────────────────────┘
                                     │ OpenAI Protocol Request
                                     ▼
┌──────────────────────────────────────────────────────────────────────────┐
│                        LOCAL / CLOUD LLM ENGINE                          │
│  • Ollama / Qwen / Llama 3 / OpenAI Inference API                        │
└──────────────────────────────────────────────────────────────────────────┘

Key Features

Side-by-Side Response Comparison: Visual multi-pane layout to compare LLM completions under differing system prompts and hyperparameter settings.

Latency & Token Benchmarking: Real-time logging of execution latency (seconds) and token consumption.

Code & Template Export: Export playground configurations directly into JSON templates or executable Python code snippets using the OpenAI SDK.

Granular Controls: Configurable sidebar sliders for Temperature, Top-P, and token limits.

Repository Layout
prompt-playground-ui/
├── src/
│   ├── __init__.py
│   ├── api.py           # FastAPI server with multi-config benchmarking endpoint
│   ├── ui.py            # Streamlit multi-pane comparative playground interface
│   └── export_utils.py  # Utilities generating JSON templates and Python code snippets
├── tests/
│   ├── __init__.py
│   └── test_playground.py # PyTest suite for API schemas and export utilities
├── main.py              # Master launcher managing concurrent server execution
├── requirements.txt     # Python dependencies
├── .env                 # Environment configuration template
├── .gitignore           # Git tracking exclusions
└── README.md            # System architecture and documentation

Quickstart Guide

1. Setup Environment
Bash
# Clone repository
git clone [https://github.com/sohamdeokar101-coder/prompt-playground-ui.git](https://github.com/sohamdeokar101-coder/prompt-playground-ui.git)
cd prompt-playground-ui

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

2. Launch Application
Run main.py to start both the FastAPI benchmarking backend and the Streamlit UI:
python main.py

---

## 🧪 Development

```bash
cp .env.example .env   # then fill in your local settings (never commit .env)
pip install ruff pytest
ruff check .      # lint
ruff format .     # auto-format
pytest            # run the test suite
```

Every push and pull request runs the same checks in GitHub Actions (`.github/workflows/ci.yml`).

## 📄 License

Released under the [MIT License](LICENSE).
