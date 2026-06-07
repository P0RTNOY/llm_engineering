# Week 2: Frontier Models, Gradio UIs, and AI Agents

## Overview
Week 2 of the "Become an LLM Engineer in 8 Weeks" course focuses on bridging the gap between raw LLM APIs and functional, interactive applications. I learned how to connect to top-tier "Frontier" models (OpenAI, Anthropic, Gemini), build User Interfaces using Gradio, maintain conversational state (Chatbots), and empower models with Tool Calling to act as autonomous Agents. 

## What I Built
- **Airline AI Assistant (Project):** Built an intelligent customer service assistant capable of using external tools (like checking flight statuses) to help users, demonstrating function/tool calling.
- **Interactive Chatbots:** Developed conversational AI apps that maintain memory and context using Gradio.
- **DALL-E Image Generator:** Integrated OpenAI's image generation capabilities into a custom UI.
- **Adversarial Chatbots:** Created an automated conversation between two different LLMs with opposing personas.

## What I Learned
- **Frontier Model APIs:** How to connect and interact with OpenAI, Anthropic, Gemini, Groq, and DeepSeek.
- **Local Models:** Running models locally using Ollama for privacy and cost-efficiency.
- **Abstraction Layers:** Using tools like LangChain and LiteLLM to easily switch between different LLM providers.
- **Prompt Caching:** Optimizing API costs and latency by caching system prompts and context.
- **Gradio Interfaces:** Building fast, shareable web UIs for machine learning models, including authentication and dark mode.
- **Tool Calling (Function Calling):** Giving LLMs the ability to trigger Python functions, enabling them to fetch real-time data or take actions.

## Technologies Used
- **Languages:** Python
- **APIs & Models:** OpenAI (GPT-4o-mini, DALL-E), Anthropic (Claude), Google (Gemini), Ollama (Llama 3.2)
- **Libraries/Frameworks:** Gradio, LiteLLM, LangChain, BeautifulSoup (Web Scraping)

## How to Run
1. Ensure you have Python installed and your virtual environment activated.
2. Install the required dependencies (e.g., `pip install openai gradio litellm langchain`).
3. Set up your API keys in a `.env` file (e.g., `OPENAI_API_KEY=your_key_here`).
4. Run any notebook using Jupyter or VS Code, or launch the Gradio scripts to view the web apps locally.
