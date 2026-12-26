# Multi-Agent Research System

A research assistant built with **LangChain, Groq, Tavily, Beautiful Soup, and Streamlit**. It coordinates specialized steps to search for information, extract source content, draft a report, and critique the result.

## Workflow

```text
Research topic
     |
     v
Search agent (Tavily web search)
     |
     v
Reader agent (scrapes a relevant URL)
     |
     v
Writer chain (creates a structured report)
     |
     v
Critic chain (scores the report and suggests improvements)
     |
     v
Final report + critic feedback
```

## Features

- Web search for recent information using Tavily.
- A reader agent that extracts readable page text.
- A writer chain that produces an introduction, key findings, conclusion, and source URLs.
- A critic chain that evaluates the report and provides actionable feedback.
- Streamlit interface with progress indicators and separate result tabs.
- Download the generated report as a Markdown file.
- A command-line pipeline is also available through `pipeline.py`.

## Project structure

```text
Multi-agent-research-system/
├── agents.py          # Search/reader agents, writer and critic chains
├── app.py             # Streamlit user interface
├── pipeline.py        # Command-line research pipeline
├── tools.py           # Tavily search and webpage scraping tools
├── pyproject.toml      # Project metadata and uv dependencies
├── requirements.txt   # Python dependencies
├── .env.example       # Required environment variable names
├── .gitignore
└── README.md
```

## Requirements

- Python 3.10 or newer
- A [Groq API key](https://console.groq.com/keys)
- A [Tavily API key](https://app.tavily.com/)

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/lebow67/Multi-agent-research-system.git
   cd Multi-agent-research-system
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell)**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Create your local environment file:

   **Windows (PowerShell)**
   ```powershell
   Copy-Item .env.example .env
   ```

   **macOS / Linux**
   ```bash
   cp .env.example .env
   ```

5. Open `.env` and add your own API keys:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

   Never commit `.env` or paste API keys into source code.

## Run the application

Launch the Streamlit interface:

```bash
streamlit run app.py
```

Enter a research topic and select **Run research**. The application runs the four stages and displays the report, critic feedback, search results, and scraped content.

To run the command-line version instead:

```bash
python pipeline.py
```

## Configuration

- The Groq chat model is configured in `agents.py` (currently `openai/gpt-oss-20b`).
- The pause between stages in the Streamlit app can be adjusted in the sidebar to help manage API rate limits.
- Tavily search currently requests up to five results.

## Notes and limitations

- The quality and freshness of research depend on search results, source accessibility, and the selected language model.
- Some websites block automated requests or render their content with JavaScript, so scraping may return incomplete text.
- The reader currently selects a relevant URL from the search-agent response; it does not crawl every result.
- The generated report should be fact-checked against its linked sources before being used for academic or professional decisions.
- API usage may be subject to Groq and Tavily rate limits and pricing.

## Future improvements

- Validate and extract URLs from search results instead of asking the model to select one from free-form text.
- Scrape and compare multiple sources.
- Add retries, structured outputs, and clearer error handling.
- Add automated tests for tools and pipeline stages.
- Store research runs and allow users to export reports with citations.

## License

No license has been specified yet. All rights remain with the repository owner unless a license is added.
