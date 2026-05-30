# ResearchMind 🔬

Four AI agents collaborate — searching, scraping, writing, and critiquing — to deliver a polished research report on any topic.

## Architecture

```
User Input → Search Agent → Reader Agent → Writer Chain → Critic Chain → Report + Feedback
```

- **Search Agent** — Searches the web via Tavily for recent information
- **Reader Agent** — Scrapes the most relevant URL for deep content
- **Writer Chain** — Drafts a structured research report
- **Critic Chain** — Reviews and scores the report (6-10 scale)

## Tech Stack

- **Frontend**: Streamlit
- **Agents**: LangGraph + LangChain
- **LLM**: Groq (Llama 3.1 70B) — free tier
- **Search**: Tavily API — free tier
- **Scraping**: BeautifulSoup + Requests

## Setup

1. Clone the repo
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file:
   ```
   TAVILY_API_KEY="your_tavily_key"
   GROQ_API_KEY="your_groq_key"
   ```
4. Run the app:
   ```bash
   streamlit run app.py
   ```

Get free API keys at [console.groq.com](https://console.groq.com) and [app.tavily.com](https://app.tavily.com).

## Usage

1. Enter a research topic
2. Click "Run Research Pipeline"
3. Watch agents work in real-time
4. Read the final report and critic feedback
5. Download as `.md`

## What I Learned

- Building multi-agent LLM systems with LangGraph
- Tool-binding and forced tool execution in agents
- Error handling in Streamlit + async pipelines
- Working with free LLM APIs (Groq, Tavily)
