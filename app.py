
import streamlit as st

from backend.hardware_parser import get_hardware_info
from backend.ai_engine import generate_answer
from backend.answers import get_recommendation

st.set_page_config(
    page_title="Hardware Q&A Assistant",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Hardware Q&A Assistant")
st.write("Your AI-powered computer hardware assistant.")

hardware = get_hardware_info()

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Hardware Information", "Ask AI", "Recommendations"]
)

if page == "Home":
    st.subheader("Welcome!")
    st.write("Understand your computer hardware with AI.")
    st.success("Hardware detection and Ollama AI are connected!")

elif page == "Hardware Information":
    st.subheader("Your Computer Hardware")

    for name, value in hardware.items():
        st.write(f"**{name}:** {value}")

elif page == "Ask AI":
    st.subheader("Ask Your Hardware Assistant")

    question = st.text_input(
        "Enter your question:",
        placeholder="Example: How much RAM does my computer have?"
    )

    if st.button("Ask AI"):
        if question.strip():
            with st.spinner("AI is thinking..."):
                answer = generate_answer(question, hardware)

            st.markdown("### AI Answer")
            st.write(answer)
        else:
            st.warning("Please enter a question.")

elif page == "Recommendations":
    st.subheader("Hardware Recommendations")

    task = st.selectbox(
        "What do you want to use your computer for?",
        [
            "Python programming",
            "Machine learning",
            "Deep learning",
            "Multitasking",
            "Gaming"
        ]
    )

    if st.button("Get Recommendation"):
        recommendation = get_recommendation(hardware, task)

        st.success(recommendation)
