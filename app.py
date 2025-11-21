import streamlit as st
import time, random

# Load local CSS
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Page config
st.set_page_config(page_title="Typing Speed Test", page_icon="⌨️", layout="centered")

st.markdown('<p class="title">⌨️ Midnight Typing Challenge</p>', unsafe_allow_html=True)

# Sentences for test
sentences = [
    "Simplicity is the ultimate sophistication.",
    "Clean code always looks like it was written by someone who cares.",
    "Programming is the closest thing we have to magic.",
    "Midnight coding brings out the creativity in programmers."
]

# Initialize session state
if "start" not in st.session_state:
    st.session_state.start = None
if "sentence" not in st.session_state:
    st.session_state.sentence = random.choice(sentences)

st.subheader("Type this sentence:")
st.markdown(f'<div class="sentence-box">{st.session_state.sentence}</div>', unsafe_allow_html=True)

typed = st.text_input("Start typing here...", "")

# Timer starts automatically
if typed and st.session_state.start is None:
    st.session_state.start = time.time()

# Buttons in columns
col1, col2 = st.columns(2)

with col1:
    if st.button("Finish", key="finish"):
        if typed.strip():
            end = time.time()
            time_taken = end - st.session_state.start

            # Calculate WPM
            words = len(typed.split())
            wpm = (words / time_taken) * 60

            # Accuracy
            correct = sum(1 for a, b in zip(typed, st.session_state.sentence) if a == b)
            accuracy = (correct / len(st.session_state.sentence)) * 100

            st.success("🎉 Test Completed!")
            st.markdown(f'<div class="result"><b>Speed (WPM):</b> {wpm:.1f}<br>'
                        f'<b>Accuracy:</b> {accuracy:.1f}%<br>'
                        f'<b>Time Taken:</b> {time_taken:.1f} sec</div>', unsafe_allow_html=True)
        else:
            st.warning("Please type something!")

with col2:
    if st.button("Restart", key="restart"):
        st.session_state.start = None
        st.session_state.sentence = random.choice(sentences)
        st.experimental_rerun()
