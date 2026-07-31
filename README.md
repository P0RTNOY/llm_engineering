# LLM Engineering Portfolio

Hands-on work from the **Become an LLM Engineer in 8 Weeks** bootcamp. This repository records my completed work through Week 5, from calling foundation models to building and evaluating retrieval-augmented generation (RAG) systems.

## Progress

| Week | Focus | Selected work |
| --- | --- | --- |
| [Week 1](./week1/) | LLM fundamentals | Webpage summarization, local models with Ollama, company brochure generation, and a conversational tutor. |
| [Week 2](./week2/) | Frontier models and agents | Gradio chat interfaces, multi-provider model experiments, image generation, and tool-calling assistants. |
| [Week 3](./week3/) | Model foundations and multimodality | Hugging Face pipelines, tokenizers, model inference, and a meeting-minutes creator. |
| [Week 4](./week4/) | Code generation | Code-generation workflows, generated tests and documentation, plus optimization experiments. |
| [Week 5](./week5/) | Retrieval-augmented generation | Document ingestion, Chroma vector stores, retrieval and reranking, answer evaluation, and an Insurellm expert assistant. |

## Technology Stack

- Python and Jupyter notebooks
- OpenAI, Anthropic, Gemini, Groq, and Ollama models
- Gradio for interactive applications
- LangChain, LiteLLM, and Chroma for RAG workflows
- Hugging Face, PyTorch, and scikit-learn for model and data experiments

## Getting Started

This project uses Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

Create a local `.env` file for the credentials required by the notebook or application you want to run. For example, OpenAI-backed exercises require `OPENAI_API_KEY`. Keep this file local: it is ignored by Git.

Open the relevant notebook in a Jupyter environment configured for this project. Where a week includes a Gradio application, run it from that week’s directory with `uv run python app.py`. Week 5 applications also require their local vector store to be built by the matching ingestion workflow first.

## Repository Layout

```text
week1/ … week5/       Completed course work and exercises
community-contributions/  Community examples supplied with the course
guides/ and setup/     Course guidance and environment setup materials
```

## Course Material

For the original course instructions and supporting material, see [COURSE_README.md](./COURSE_README.md).
