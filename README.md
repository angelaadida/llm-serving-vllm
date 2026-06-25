# ⚡ LLM Serving with vLLM

A Python project demonstrating how to serve and call **Large Language Models at high speed** using **vLLM** — an open-source LLM inference engine optimized for throughput and low latency. Uses the **OpenAI-compatible API**, making it a drop-in replacement for OpenAI in any existing application.

---

## 📌 Project Overview

| Item | Detail |
|---|---|
| **Task** | High-throughput LLM Serving & Inference |
| **Model** | Qwen/Qwen2.5-1.5B-Instruct |
| **Engine** | vLLM |
| **API** | OpenAI-compatible (`/v1/chat/completions`) |
| **Server** | Local HTTP server at `http://127.0.0.1:8000` |
| **Client** | OpenAI Python SDK pointed at local server |

---

## 🌍 Real-World Applications

vLLM solves one of the biggest challenges in production AI: serving LLMs to many users simultaneously with low latency and high throughput. It is used by companies that need to self-host AI at scale.

| Domain | Human Need | How vLLM Helps |
|---|---|---|
| 🏢 **Enterprise AI Platform** | Serve an internal LLM to hundreds of employees simultaneously | vLLM handles concurrent requests efficiently with PagedAttention — far more users per GPU than naive serving |
| 💰 **Cost Reduction at Scale** | Reduce the cost of AI inference when processing millions of requests per day | Self-hosting with vLLM eliminates per-token OpenAI costs — critical at high volume |
| 🔒 **Data Privacy & Compliance** | Run AI on sensitive data without exposing it to third-party APIs | vLLM serves models locally — data never leaves the organization |
| ⚡ **Low-Latency Applications** | Deliver real-time AI responses for customer-facing products | vLLM's PagedAttention and continuous batching minimize response time under load |
| 🔄 **OpenAI Migration** | Switch from OpenAI API to a self-hosted model without rewriting application code | vLLM exposes an OpenAI-compatible API — change only the `base_url`, keep all existing code |
| 🧪 **Model Evaluation & Research** | Test and benchmark open-source models quickly | vLLM makes it easy to swap and serve any HuggingFace model with one command |
| 🌐 **Multi-tenant SaaS** | Power an AI SaaS product serving many customers on a shared GPU infrastructure | vLLM's continuous batching serves multiple users on a single GPU more efficiently than any other serving framework |

> **The core insight:** Running a single LLM inference is easy. Running it for 1000 users simultaneously — fast, cheaply, and privately — is hard. vLLM solves this with **PagedAttention**, a memory management technique that dramatically increases GPU utilization and throughput. This is why companies like Mistral, Cohere, and major cloud providers use vLLM as their serving backbone.

---

## 🗂️ Project Structure

```
llm-serving-vllm/
├── vllm_text.py           # Client script — calls vLLM server via OpenAI SDK
├── notebook.ipynb         # End-to-end walkthrough
├── project_summary.md     # Technical summary
├── requirements.txt       # Required packages
├── .gitignore
└── README.md
```

---

## ⚙️ Installation

```bash
pip install -r requirements.txt
```

---

## 🚀 Usage

### Step 1 — Start the vLLM Server

```bash
python -m vllm.entrypoints.openai.api_server \
    --model Qwen/Qwen2.5-1.5B-Instruct \
    --port 8000
```

### Step 2 — Run the Client

```bash
python vllm_text.py
```

---

## 📄 Script — `vllm_text.py`

Uses the **OpenAI Python SDK** pointed at the local vLLM server:

```python
from openai import OpenAI

client = OpenAI(
    api_key='EMPTY',
    base_url='http://127.0.0.1:8000/v1'   # local vLLM server
)

response = client.chat.completions.create(
    model="Qwen/Qwen2.5-1.5B-Instruct",
    messages=[{
        "role": "user",
        "content": "Giải thích về Machine Learning bằng tiếng Việt"
    }],
    temperature=0.2
)

print(response.choices[0].message.content)
```

---

## 🧠 How It Works

```
vLLM Server (running locally)
    ↓
Loads Qwen2.5-1.5B-Instruct from HuggingFace
    ↓
Exposes OpenAI-compatible API at http://127.0.0.1:8000/v1
    ↓
Client (vllm_text.py) sends request via OpenAI SDK
    ↓
vLLM processes with PagedAttention (high throughput)
    ↓
Response returned as OpenAI ChatCompletion format
```

---

## 🔄 OpenAI API vs vLLM

| | OpenAI API | vLLM (Self-hosted) |
|---|---|---|
| **Cost** | Pay per token | Free after hardware |
| **Privacy** | Data sent to cloud | 100% local |
| **Throughput** | Limited by rate limits | Scales with hardware |
| **Model** | GPT only | Any HuggingFace model |
| **API format** | OpenAI standard | OpenAI-compatible |
| **Code change needed** | — | Only `base_url` |

---

## 🛠️ Requirements

```
vllm
openai
```

---

## 📚 References

- [vLLM Documentation](https://docs.vllm.ai/)
- [vLLM GitHub](https://github.com/vllm-project/vllm)
- [Qwen2.5 — Alibaba Cloud](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [PagedAttention Paper](https://arxiv.org/abs/2309.06180)
