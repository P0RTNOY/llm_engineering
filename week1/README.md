# Week 1: LLM Fundamentals & AI Agents

This directory contains my projects and exercises for Week 1 of the "Become an LLM Engineer in 8 Weeks" bootcamp. 

## 🚀 What I Built
During this week, I transitioned from using ChatGPT as an end-user to building applications programmatically using the OpenAI API and local open-source models. 

**Key Projects:**
1. **Webpage Summarizer (`day1.ipynb`)**: A tool that scrapes raw HTML from a given URL, cleans it using `BeautifulSoup`, and uses GPT-4o-mini to generate a concise summary.
2. **Local AI Integration (`day2.ipynb`)**: Ported the summarizer to run entirely locally, offline, and for free using `Ollama` (Llama 3.2).
3. **Company Brochure Generator (`day5.ipynb`)**: A multi-agent workflow that visits a company's website, identifies relevant internal links (e.g., Careers, About Us), extracts their content, and synthesizes a professional, markdown-formatted company brochure.
4. **Interactive AI Tutor (`week1 EXERCISE.ipynb`)**: Built an AI tutor application that retains conversational memory ("statelessness" handling) and streams responses back to the user token-by-token.

## 🧠 Concepts Mastered
* **LLM API Endpoints:** Mastering the Chat Completions API and structuring `system` vs. `user` prompts.
* **Retrieval & Context:** Injecting real-world scraped data into the LLM context window to ground responses.
* **Conversational Memory:** Overcoming LLM statelessness by managing and appending message history dictionaries.
* **Local Models:** Serving OpenAI-compatible endpoints locally via Ollama to ensure data privacy and reduce API costs.

## 💻 Technologies Used
* **Languages:** Python
* **APIs & Models:** OpenAI (GPT-4o-mini), Ollama (Llama 3.2)
* **Libraries:** `openai`, `beautifulsoup4`, `requests`, `python-dotenv`

## 🛠️ How to Run
1. Install requirements: `pip install openai beautifulsoup4 requests python-dotenv`
2. Ensure you have a `.env` file in the root directory with your `OPENAI_API_KEY` (if using cloud models).
3. For local models, ensure [Ollama](https://ollama.com/) is installed and running (`ollama run llama3.2`).
4. Execute the Jupyter notebooks chronologically.
