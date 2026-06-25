# Project Summary — LLM Serving with vLLM

## Objective
Serve a large language model (Qwen2.5-1.5B-Instruct) locally using vLLM — a high-throughput inference engine — and call it via an OpenAI-compatible API using the standard OpenAI Python SDK.

## Technical Stack

| Component | Detail |
|---|---|
| **Inference Engine** | vLLM |
| **Model** | Qwen/Qwen2.5-1.5B-Instruct (HuggingFace) |
| **API** | OpenAI-compatible `/v1/chat/completions` |
| **Server** | `http://127.0.0.1:8000` |
| **Client** | OpenAI Python SDK with custom `base_url` |
| **Key technique** | PagedAttention — high GPU memory efficiency |

## Implementation Details

### Server
- vLLM loads `Qwen2.5-1.5B-Instruct` from HuggingFace
- Exposes an OpenAI-compatible REST API
- Uses **PagedAttention** for efficient KV-cache management
- Supports **continuous batching** — serves multiple requests simultaneously

### Client (`vllm_text.py`)
- Uses the standard **OpenAI Python SDK**
- Only change from OpenAI: `base_url='http://127.0.0.1:8000/v1'` and `api_key='EMPTY'`
- `temperature=0.2` — slightly creative but mostly consistent responses
- Response format identical to OpenAI: `response.choices[0].message.content`

### Key Design
```python
client = OpenAI(
    api_key='EMPTY',                      # no real key needed for local server
    base_url='http://127.0.0.1:8000/v1'  # points to local vLLM server
)
```
This means any existing OpenAI-based application can switch to vLLM by changing **only these 2 lines**.

## Why vLLM over Ollama?

| | Ollama | vLLM |
|---|---|---|
| **Target** | Individual developers | Production / enterprise |
| **Throughput** | Moderate | Very high |
| **Batching** | Basic | Continuous batching |
| **API** | Ollama + OpenAI-compatible | OpenAI-compatible |
| **Use case** | Local dev, personal use | Serving many users |

## Project Structure

```
llm-serving-vllm/
├── vllm_text.py
├── notebook.ipynb
├── project_summary.md
├── requirements.txt
├── .gitignore
└── README.md
```

## References
- [vLLM Documentation](https://docs.vllm.ai/)
- [vLLM GitHub](https://github.com/vllm-project/vllm)
- [Qwen2.5 — Alibaba Cloud](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- [PagedAttention Paper](https://arxiv.org/abs/2309.06180)
