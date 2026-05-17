# AI Summarizer

An AI-powered article and document summarizer built with **FastAPI**. It leverages multiple prompting techniques to generate concise summaries via a large language model hosted on Hugging Face Inference.

## Features

- **Three prompting techniques** — choose the approach that fits your needs:
  | Technique | Description |
  |-----------|-------------|
  | **Zero-Shot** | Direct summarization with no examples — relies purely on clear instructions |
  | **Few-Shot** | Includes example article–summary pairs to guide output quality and format |
  | **Chain of Thought** | Step-by-step reasoning (classify → extract → analyze → synthesize) before producing the final summary |
- **Web UI** — clean, dark-mode frontend to paste articles and view summaries instantly
- **REST API** — `POST /api/summarize` endpoint for programmatic access
- **Language-aware** — summaries match the language of the input text

## Project Structure

```
ai-summerizer/
├── app.py                  # FastAPI application (routes + template serving)
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (HF_TOKEN)
│
├── enums/
│   └── prompt_techniques.py  # PromptTechnique enum
│
├── schemas/
│   └── summarize_schema.py   # Pydantic request model
│
├── services/
│   └── summarize_service.py  # LLM client, prompt loading, summarization logic
│
├── prompts/
│   ├── zero_shot.txt         # Zero-shot system prompt
│   ├── few_shot.txt          # Few-shot system prompt (with examples)
│   └── cot.txt               # Chain-of-thought system prompt
│
├── templates/
│   └── index.html            # Frontend HTML (Jinja2 template)
│
├── static/
│   └── style.css             # Frontend styles
│
└── utils/
    └── config.py             # Path constants (BASE_DIR, PROMPTS_DIR)
```

## Getting Started

### Prerequisites

- Python 3.10+
- A [Hugging Face](https://huggingface.co/) account with an API token

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/ai-summerizer.git
   cd ai-summerizer
   ```

2. **Create a virtual environment and activate it**

   ```bash
   python -m venv .venv

   # Windows
   .\.venv\Scripts\activate

   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```env
   HF_TOKEN=your_huggingface_api_token
   ```

### Running the App

```bash
fastapi dev app.py
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

## API Usage

### `POST /api/summarize`

**Request body:**

```json
{
  "content": "Your article or document text here...",
  "prompt_technique": "zero_shot"
}
```

**Valid `prompt_technique` values:** `zero_shot`, `few_shot`, `chain_of_thought`

**Response:**

```json
{
  "summary": "A concise summary of the provided content."
}
```

### Example (cURL)

```bash
curl -X POST http://localhost:8000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Artificial intelligence has transformed the healthcare industry...",
    "prompt_technique": "few_shot"
  }'
```

## Tech Stack

- **Backend:** [FastAPI](https://fastapi.tiangolo.com/) + [Uvicorn](https://www.uvicorn.org/)
- **LLM Provider:** [Hugging Face Inference API](https://huggingface.co/docs/api-inference/) (via OpenAI-compatible client)
- **Frontend:** HTML, CSS, vanilla JavaScript
- **Templating:** Jinja2

## License

This project is for personal/educational use.
