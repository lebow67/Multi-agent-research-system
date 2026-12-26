import time
import streamlit as st
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

st.set_page_config(page_title="Research Pipeline", page_icon="🔎", layout="wide")

st.title("🔎 Multi-Agent Research Pipeline")
st.caption("Search agent → Reader agent → Writer → Critic")

# ---------- sidebar ----------
with st.sidebar:
    st.header("Settings")
    pause = st.slider(
        "Pause between steps (seconds)", 0, 30, 10,
        help="Helps avoid Groq's free-tier rate limit (429 errors).",
    )
    st.markdown("---")
    st.markdown(
        "**Steps**\n"
        "1. Search agent finds sources\n"
        "2. Reader agent scrapes the best one\n"
        "3. Writer drafts the report\n"
        "4. Critic reviews it"
    )

# ---------- input ----------
topic = st.text_input("Research topic", placeholder="e.g. recent advances in solid-state batteries")
run = st.button("Run research", type="primary", disabled=not topic.strip())

if "state" not in st.session_state:
    st.session_state.state = None


def run_pipeline(topic: str) -> dict:
    state = {}

    # step 1
    with st.status("Step 1 - Search agent is working...", expanded=True) as s:
        agent = build_search_agent()
        res = agent.invoke({
            "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
        })
        state["search_results"] = res["messages"][-1].content
        st.write(state["search_results"])
        s.update(label="Step 1 - Search complete", state="complete", expanded=False)
    time.sleep(pause)

    # step 2
    with st.status("Step 2 - Reader agent is scraping top resources...", expanded=True) as s:
        agent = build_reader_agent()
        res = agent.invoke({
            "messages": [("user",
                f"Based on the following search results about '{topic}', "
                f"pick the most relevant URL and scrape it for deeper content.\n\n"
                f"Search Results:\n{state['search_results'][:800]}"
            )]
        })
        state["scraped_content"] = res["messages"][-1].content
        st.write(state["scraped_content"])
        s.update(label="Step 2 - Scraping complete", state="complete", expanded=False)
    time.sleep(pause)

    # step 3
    with st.status("Step 3 - Writer is drafting the report...", expanded=False) as s:
        research = (
            f"SEARCH RESULTS : \n {state['search_results']} \n\n"
            f"DETAILED SCRAPED CONTENT : \n {state['scraped_content'][:3000]}"
        )
        state["report"] = writer_chain.invoke({"topic": topic, "research": research})
        s.update(label="Step 3 - Report drafted", state="complete")
    time.sleep(pause)

    # step 4
    with st.status("Step 4 - Critic is reviewing the report...", expanded=False) as s:
        state["feedback"] = critic_chain.invoke({"report": state["report"]})
        s.update(label="Step 4 - Review complete", state="complete")

    return state


if run:
    st.session_state.state = None
    try:
        st.session_state.state = run_pipeline(topic.strip())
    except Exception as e:
        st.error(f"Pipeline failed: {e}")

# ---------- results ----------
state = st.session_state.state
if state:
    st.success("Done!")
    tab_report, tab_feedback, tab_search, tab_scrape = st.tabs(
        ["📄 Final report", "🧐 Critic feedback", "🔍 Search results", "🌐 Scraped content"]
    )
    with tab_report:
        st.markdown(state["report"])
        st.download_button(
            "Download report (.md)", state["report"],
            file_name="report.md", mime="text/markdown",
        )
    with tab_feedback:
        st.markdown(state["feedback"])
    with tab_search:
        st.markdown(state["search_results"])
    with tab_scrape:
        st.markdown(state["scraped_content"])