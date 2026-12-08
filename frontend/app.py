
import os

import httpx
import streamlit as st


API_URL = os.getenv(
    "API_BASE_URL",
    "http://127.0.0.1:8000",
)

st.set_page_config(
    page_title="AI Text Assistant",
    page_icon="🤖",
    layout="centered",
)

st.title("AI Text Assistant")
st.caption(
    "Summarize, explain, or rewrite text with safety checks."
)

task = st.selectbox(
    "Choose a task",
    options=["summarize", "explain", "rewrite"],
    format_func=lambda value: {
        "summarize": "Summarize",
        "explain": "Explain simply",
        "rewrite": "Rewrite professionally",
    }[value],
)

text = st.text_area(
    "Enter your text",
    max_chars=5000,
    height=220,
    placeholder="Paste your text here...",
)

if st.button("Process text", type="primary"):
    if not text.strip():
        st.warning("Please enter some text.")
    else:
        try:
            with st.spinner("Checking input and generating response..."):
                response = httpx.post(
                    f"{API_URL}/chat",
                    json={
                        "text": text,
                        "task": task,
                    },
                    timeout=40.0,
                )

            if response.status_code == 200:
                result = response.json()

                if result["status"] == "blocked":
                    st.warning(result["message"])
                else:
                    st.subheader("AI Response")
                    st.write(result["answer"])
                    st.caption(result["message"])

            elif response.status_code == 422:
                st.error(
                    "The input is invalid or exceeds the allowed limit."
                )
            else:
                st.error(
                    "The request could not be completed. "
                    "Please try again."
                )

        except httpx.TimeoutException:
            st.error("The request timed out. Please try again.")
        except httpx.RequestError:
            st.error(
                "Cannot connect to the backend. "
                "Check that FastAPI is running."
            )
