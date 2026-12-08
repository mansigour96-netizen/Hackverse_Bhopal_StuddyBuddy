# Frontend: Study Buddy (Streamlit)
import streamlit as st
from gemini_helper import ask_gemini

st.set_page_config(page_title="Study Buddy", page_icon="📚", layout="wide")

# Banner and styling
st.markdown(
    """
<style>
.stButton > button { border-radius: 10px; font-weight: 600; padding: 0.5rem 1.5rem; }
.chip { display:inline-block; padding:4px 12px; margin:8px 6px 0 0; border-radius:20px; background:rgba(255,255,255,0.22); font-size:14px; }
footer {visibility: hidden;}
</style>
<div style="padding:24px; border-radius:14px; background:linear-gradient(90deg,#6C63FF,#8E7CFF); color:white;">
<h1 style="margin:0;">📚 Study Buddy</h1>
<p style="margin:4px 0 0 0;">Your AI Learning Buddy: turn notes into study material in any language.</p>
<span class="chip">📝 Summary</span><span class="chip">🔑 Key Terms</span><span class="chip">❓ Questions</span><span class="chip">📄 Cheat Sheet</span><span class="chip">🧠 Quiz</span>
</div>
    """,
    unsafe_allow_html=True
)
st.write("")

with st.expander("🧩 How it works"):
    st.graphviz_chart(
        '''
        digraph {
            rankdir=LR;
            node [shape=box, style="rounded,filled", fillcolor="#E8E6FF", fontname="Helvetica"];
            "User\\n(notes + language)" -> "Frontend\\napp.py (Streamlit)" -> "Backend\\ngemini_helper.py" -> "Gemini API";
        }
        '''
    )

# Sidebar settings
with st.sidebar:
    st.header("⚙️ Settings")
    L = st.text_input("Language for the answer:", placeholder="English, Hindi, Hinglish, French...")
    level = st.selectbox("Study level:", ["School", "College", "Exam revision"])
    st.info("💡 Tip: type any language, such as Hindi, French or Spanish.")

if L.strip() == "":
    Lang = "English"
else:
    Lang = L

# Notes input
text = st.text_area("📝 Paste your notes here:", height=250)
if text.strip() != "":
    st.caption(str(len(text.split())) + " words")

instructions = {
    "Summary": "Create a short summary of the following notes",
    "Key Terms": "Create a table of key terms with meanings from the following notes",
    "Important Questions": "List the important exam questions from the following notes",
    "Cheat Sheet": "Create a one-page cheat sheet from the following notes"
}

tab1, tab2 = st.tabs(["📖 Study Tools", "🧠 Interactive Quiz"])

# Tab 1: study tools (controls on the left, result on the right)
with tab1:
    left, right = st.columns([1, 2])

    with left:
        task = st.radio("Choose a study tool:", list(instructions.keys()))
        generate = st.button("✨ GENERATE", type="primary")

    with right:
        if generate:
            if text.strip() == "":
                st.warning("Please paste your notes first.")
            else:
                prompt = instructions[task] + ". Answer in " + Lang + ", suitable for a " + level + " level student. Format the answer with clear headings, bullet points, bold key terms and a few relevant emojis.\n\nNotes: " + text
                with st.spinner("Thinking..."):
                    answer = ask_gemini(prompt)
                if answer is None:
                    st.error("Gemini is busy right now. Please try again in a moment.")
                else:
                    st.session_state["answer"] = answer
                    st.session_state["answer_notes"] = text

        if "answer" in st.session_state and st.session_state.get("answer_notes") == text:
            with st.container(border=True):
                st.write(st.session_state["answer"])
            st.download_button(
                "⬇️ Download as text file",
                st.session_state["answer"],
                file_name="study_buddy_output.txt",
                on_click="ignore"
            )

# Tab 2: interactive quiz
with tab2:
    if st.button("🎯 START QUIZ", type="primary"):
        if text.strip() == "":
            st.warning("Please paste your notes first.")
        else:
            quiz_prompt = "Create 5 multiple-choice questions from the following notes, for a " + level + " level student, written in " + Lang + ". Number them 1 to 5, and give 4 options (A, B, C, D) for each. Do not include the answers.\n\nNotes: " + text
            with st.spinner("Preparing your quiz..."):
                quiz = ask_gemini(quiz_prompt)
            if quiz is None:
                st.error("Gemini is busy right now. Please try again in a moment.")
            else:
                st.session_state["quiz"] = quiz
                st.session_state["quiz_notes"] = text

    if "quiz" in st.session_state and st.session_state.get("quiz_notes") == text:
        with st.container(border=True):
            st.write(st.session_state["quiz"])
        my_answers = st.text_area("✍️ Type your answers (for example: 1-A, 2-C, 3-B, 4-D, 5-A):")
        if st.button("✅ CHECK MY ANSWERS", type="primary"):
            if my_answers.strip() == "":
                st.warning("Please type your answers first.")
            else:
                check_prompt = "Here is a quiz:\n" + st.session_state["quiz"] + "\n\nThe student's answers:\n" + my_answers + "\n\nMark each answer as correct or incorrect, give the correct answer with a one-line explanation, and finish with a score out of 5. Reply in " + Lang + "."
                with st.spinner("Checking your answers..."):
                    result = ask_gemini(check_prompt)
                if result is None:
                    st.error("Gemini is busy right now. Please try again in a moment.")
                else:
                    with st.container(border=True):
                        st.write(result)

st.caption("Built for HackVerse 2026 · Learning Buddy · Powered by Google Gemini")