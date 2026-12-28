import streamlit as st
from pipelines import build_research_pipeline

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🔎",
    layout="wide",
)

st.title("🔎 Multi-Agent Research Assistant")
st.caption("Research powered by Gemini, Tavily, and your LangChain agents.")

with st.sidebar:
    st.header("About")
    st.write(
        "Enter a research topic. The system will search the web, "
        "read relevant pages, write a report, and critique the report."
    )
    st.divider()
    st.caption("Make sure your API keys are configured in the project's .env file.")

st.subheader("Start a research task")
topic = st.text_area(
    "Research topic",
    placeholder="Example: IIT placement trends for 2026–2027",
    height=100,
)

run_research = st.button(
    "🚀 Run research",
    type="primary",
    use_container_width=True,
    disabled=not topic.strip(),
)

if run_research:
    try:
        with st.spinner("Your agents are researching, reading, writing, and reviewing..."):
            result = build_research_pipeline(topic.strip())

        st.success("Research completed!")

        search_result = result.get("search_result", "No search results were returned.")
        reader_result = result.get("reader_result", "No page content was returned.")
        report = result.get("report", "No report was generated.")
        feedback = result.get("feed_back", "No critic feedback was generated.")

        st.header("Research results")

        with st.expander("1. Web search results", expanded=False):
            st.write(search_result)

        with st.expander("2. Reader agent findings", expanded=False):
            st.write(reader_result)

        st.header("📄 Final research report")
        st.markdown(report)

        st.header("📝 Critic review")
        st.markdown(feedback)

        st.download_button(
            label="⬇️ Download report as TXT",
            data=f"TOPIC\n{topic.strip()}\n\nFINAL REPORT\n{report}\n\nCRITIC REVIEW\n{feedback}",
            file_name="research_report.txt",
            mime="text/plain",
        )

    except Exception as exc:
        st.error("The research pipeline failed.")
        st.exception(exc)

st.divider()
st.caption("Multi-Agent Research System")
