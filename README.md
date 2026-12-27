# Generative AI Mastery — Hands-On Projects

Notebooks and scripts I built while taking the Udemy course
**[Generative AI Mastery: LangChain](https://www.udemy.com/course/generative-ai-mastery-langchain/)**.

> **Note:** This is a personal learning repository. The projects follow the course topics, and I extend and adapt the examples as I go (different models, providers and small experiments of my own). It is not an official companion repo of the course.

## What's inside

| Project | Topic | What you learn |
|---|---|---|
| [`sales_brochure_generator.ipynb`](sales_brochure_generator.ipynb) | LLM pipelines | Scrape a company site, let the LLM pick the relevant pages (structured JSON output), then stream a finished brochure. |
| [`Multi-Model Architecture/universal_connectors.ipynb`](Multi-Model%20Architecture/universal_connectors.ipynb) | Multi-provider APIs | Use one OpenAI SDK client to call OpenAI, DeepSeek and Grok and compare their answers. |
| [`Multi-Model Architecture/local_decentralized_ai.ipynb`](Multi-Model%20Architecture/local_decentralized_ai.ipynb) | Local + cloud models | Run a small model locally with Ollama, call free hosted models through OpenRouter, and fall back from one to the other. |
| [`UI and RAG/gradio_interface.ipynb`](UI%20and%20RAG/gradio_interface.ipynb) | Python UIs | Build a summarizer, a chat app and a model comparison lab with Gradio and LiteLLM. |
| [`UI and RAG/text_embeding.ipynb`](UI%20and%20RAG/text_embeding.ipynb) | Embeddings | Turn text into vectors, measure meaning with cosine similarity and build a tiny semantic search. |
| [`UI and RAG/rag_pipeline.ipynb`](UI%20and%20RAG/rag_pipeline.ipynb) | RAG | Chunk, embed and retrieve passages from *Hamlet*, then answer questions grounded in the text in a streaming chat UI. |
| [`web_scraper.py`](web_scraper.py) | Helper | Small BeautifulSoup scraper used by the brochure generator. |

### Project structure

```
.
├── sales_brochure_generator.ipynb
├── web_scraper.py
├── Multi-Model Architecture/
│   ├── universal_connectors.ipynb
│   └── local_decentralized_ai.ipynb
├── UI and RAG/
│   ├── gradio_interface.ipynb
│   ├── text_embeding.ipynb
│   ├── rag_pipeline.ipynb
│   └── hamlet.txt
└── pyproject.toml
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- [uv](https://docs.astral.sh/uv/) (package manager)
- API keys for the providers you want to try (see below)
- Optional: [Ollama](https://ollama.com/) for the local-model notebook

### Install

```bash
git clone <your-repo-url>
cd langchain-genai-projects
uv sync
```

Then open any notebook in VS Code or Jupyter and select the `.venv` kernel.

### Configure API keys

Create a `.env` file in the project root. It is listed in `.gitignore`, so your keys are never committed.

```env
OPENAI_API_KEY=...
DEEPSEEK_API_KEY=...
XAI_API_KEY=...
OPENROUTER_API_KEY=...
```

You only need the keys for the notebooks you run. `OPENAI_API_KEY` covers most of them.

| Notebook | Keys needed |
|---|---|
| `sales_brochure_generator` | `OPENAI_API_KEY` |
| `universal_connectors` | `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `XAI_API_KEY` |
| `local_decentralized_ai` | `OPENROUTER_API_KEY` (and a running Ollama) |
| `gradio_interface` | `OPENAI_API_KEY`, `DEEPSEEK_API_KEY` (last cell only) |
| `text_embeding`, `rag_pipeline` | `OPENAI_API_KEY` |

### Local model (optional)

```bash
ollama pull smollm:1.7b
```

## Tech stack

Python · OpenAI SDK · LiteLLM · Gradio · Ollama · OpenRouter · NumPy · BeautifulSoup · python-dotenv · uv

## Troubleshooting

- **`module 'litellm' has no attribute 'types'`** — a lazy-import problem in some litellm versions. Add `import litellm.types.utils` next to the litellm import, restart the kernel, or upgrade litellm.
- **Ollama connection errors** — make sure Ollama is running (`ollama serve`) and the model has been pulled.

## Acknowledgements

Built while following the [Generative AI Mastery: LangChain](https://www.udemy.com/course/generative-ai-mastery-langchain/) course on Udemy. All credit for the original teaching material goes to the course instructor.
