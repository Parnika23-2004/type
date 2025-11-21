import streamlit as st
import random
import time

# ----------------------------- #
# UI CONFIG
# ----------------------------- #
st.set_page_config(
    page_title="TypeSpeed Pro",
    page_icon="⌨️",
    layout="centered",
)

st.markdown("""
<style>
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    .box {
        background: rgba(255,255,255,0.1);
        padding: 25px;
        border-radius: 15px;
        backdrop-filter: blur(10px);
    }
    .sentence {
        font-size: 20px;
        margin-bottom: 20px;
        line-height: 1.6;
    }
    textarea {
        border-radius: 10px !important;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------- #
# GAME SENTENCES
# ----------------------------- #
sentences = [
    "Coding is like poetry written in logic.",
    "Innovation distinguishes between a leader and a follower.",
    "Simplicity is the soul of efficiency.",
    "Great developers are lifelong learners with curiosity.",
    "Every line of code is a chance to improve a system."
]

# ----------------------------- #
# SESSION STATE
# ----------------------------- #
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "generated_sentence" not in st.session_state:
    st.session_state.generated_sentence = random.choice(sentences)
if "completed" not in st.session_state:
    st.session_state.completed = False


# ----------------------------- #
# TITLE
# ----------------------------- #
st.markdown("<div class='title'>⌨️ TypeSpeed Pro</div>", unsafe_allow_html=True)

st.markdown("<div class='box'>", unsafe_allow_html=True)
st.markdown(f"<div class='sentence'>{st.session_state.generated_sentence}</div>", unsafe_allow_html=True)

# ----------------------------- #
# TEXT INPUT
# ----------------------------- #
typed_text = st.text_area("Start typing here...", height=160)

# Start timer when typing starts
if typed_text and st.session_state.start_time is None:
    st.session_state.start_time = time.time()

# ----------------------------- #
# CALCULATE STATS
# ----------------------------- #
if st.button("Finish"):
    if typed_text.strip():
        st.session_state.completed = True
        end_time = time.time()
        total_time = max(end_time - st.session_state.start_time, 1)  # avoid division by zero

        # Words per minute
        words = len(typed_text.strip().split())
        wpm = (words / total_time) * 60

        # Accuracy calculation
        target = st.session_state.generated_sentence
        correct = 0
        for i in range(min(len(typed_text), len(target))):
            if typed_text[i] == target[i]:
                correct += 1
        
        accuracy = (correct / len(target)) * 100

        st.success("🏁 Test Completed!")

        st.metric("Words Per Minute (WPM)", f"{wpm:.1f}")
        st.metric("Accuracy", f"{accuracy:.1f}%")
        st.metric("Time Taken", f"{total_time:.1f} sec")
    else:
        st.warning("Type something before finishing!")

st.markdown("</div>", unsafe_allow_html=True)

# Restart game
if st.button("Restart"):
    st.session_state.start_time = None
    st.session_state.completed = False
    st.session_state.generated_sentence = random.choice(sentences)
    st.rerun()
