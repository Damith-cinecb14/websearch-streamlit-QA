import streamlit as st
from transformers import pipeline
from duckduckgo_search import DDGS  # pip install duckduckgo-search

st.set_page_config(page_title="AI Search & QA App", layout="wide")


@st.cache_resource
def load_model():
    # Loading the mDeBERTa model
    return pipeline(task="question-answering", model="timpal0l/mdeberta-v3-base-squad2")


qa_model = load_model()

st.title("AI Search & Question Answering")

# Create three columns for a cleaner UI
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    st.subheader("Input")
    question = st.text_input("What do you want to know?", placeholder="e.g., What is the capital of France?")
    manual_context = st.text_area("Manual Context (Optional)", height=150,
                                  placeholder="Paste text here if not using Web Search...")

    use_web = st.checkbox("Use Web Search as Context", value=True)
    submit_btn = st.button("Get Answer", type="primary")

with col2:
    st.subheader("Search Settings")
    max_results = st.slider("Number of search snippets", 1, 5, 3)
    st.info("Web search aggregates top results to build a context for the AI.")

with col3:
    st.markdown("Credits")
    st.markdown("Powered by C-Clarke Institute students")

# Logic
if submit_btn and question:
    context_to_use = ""

    if use_web:
        with st.spinner("Searching the web..."):
            try:
                # Fetching snippets from DuckDuckGo
                with DDGS() as ddgs:
                    results = [r['body'] for r in ddgs.text(question, max_results=max_results)]
                    context_to_use = " ".join(results)
            except Exception as e:
                st.error(f"Search failed: {e}")
    else:
        context_to_use = manual_context

    if context_to_use:
        with st.spinner("Analyzing context for answers..."):
            result = qa_model(question=question, context=context_to_use)

            st.divider()
            st.subheader("The Answer")
            st.success(result['answer'])
            st.metric("Confidence Score", round(result["score"], 3))

            with st.expander("Show Source Context"):
                st.write(context_to_use)
    else:
        st.warning("Please provide manual context or enable Web Search.")