
AI Search & Question Answering Hub
An intelligent, real-time Question Answering (QA) dashboard that leverages live web search to provide factual answers. This application goes beyond traditional LLMs by fetching current web context via DuckDuckGo and extracting precise answers using a specialized DeBERTa-v3 model.

Core Functionalities
Live Web Context: Uses the duckduckgo-search engine to pull real-time snippets from the internet based on your query.

Dual-Mode Operation:

Web Search Mode: Automatically gathers context from the top search results.

Manual Mode: Allows users to paste their own custom documents or articles for analysis.

Extractive Intelligence: Powered by timpal0l/mdeberta-v3-base-squad2, a model specifically trained to find exact spans of text that answer a question.

Performance Optimized: Implements @st.cache_resource to ensure the 300MB+ model is loaded only once, keeping the interface snappy.

Source Transparency: Includes an "Expander" section that shows the exact text the AI used to generate its answer.

Tech Stack
Layer       Technology
Frontend UI Streamlit
Search Engine   DuckDuckGo Search (DDGS)
NLP Framework   Hugging Face Transformers
QA Model    mdeberta-v3-base-squad2
Language    Python 3.10+

Installation & SetupClone the Repository:
git clone https://github.com/your-username/ai-search-qa.git
cd ai-search-qa
Install Dependencies:Note: Ensure your file is named requirements.txt (with an 'n') so the system recognizes it.
pip install -r requirements.txt
Run the Application:
streamlit run app.py
Usage GuideSelect Mode: Toggle the "Use Web Search" checkbox.Input Query: Type a factual question (e.g., "What are the latest developments in AI in Sri Lanka?").Adjust Settings: Use the slider to determine how many web snippets the AI should read.Analyze: Hit "Get Answer" and view the confidence score to verify reliability.