import streamlit as st
import random

st.set_page_config(page_title="KBC MCQ Exam", page_icon="🏆", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #0e1117; color: white; }
    .prize-box { background-color: #f1c40f; color: black; padding: 10px; border-radius: 10px; text-align: center; font-weight: bold; font-size: 20px; }
    </style>
""", unsafe_allow_html=True)

questions = [
    {"q": "বাংলাদেশের জাতীয় কবির নাম কী?", "options": ["রবীন্দ্রনাথ ঠাকুর", "কাজী নজরুল ইসলাম", "জসীমউদ্দীন", "জীবনানন্দ দাশ"], "ans": "কাজী নজরুল ইসলাম", "prize": "১,০০০ টাকা"},
    {"q": "পাইথন (Python) কী ধরনের প্রোগ্রামিং ল্যাঙ্গুয়েজ?", "options": ["Low-level", "High-level", "Machine", "Assembly"], "ans": "High-level", "prize": "৫,০০০ টাকা"},
    {"q": "সৌরজগতের সবচেয়ে বড় গ্রহ কোনটি?", "options": ["পৃথিবী", "মঙ্গল", "বৃহস্পতি", "শনি"], "ans": "বৃহস্পতি", "prize": "১০,০০০ টাকা"},
    {"q": "কম্পিউটারের অস্থায়ী মেমোরি কোনটি?", "options": ["ROM", "Hard Disk", "SSD", "RAM"], "ans": "RAM", "prize": "৫০,০০০ টাকা"},
    {"q": "পৃথিবীর দীর্ঘতম নদীর নাম কী?", "options": ["পদ্মা", "নীল নদ", "আমাজন", "মিসিসিপি"], "ans": "নীল নদ", "prize": "১,০০,০০০ টাকা"}
]

if 'q_index' not in st.session_state:
    st.session_state.q_index = 0
if 'score' not in st.session_state:
    st.session_state.score = "০ টাকা"
if 'game_over' not in st.session_state:
    st.session_state.game_over = False
if 'fifty_used' not in st.session_state:
    st.session_state.fifty_used = False
if 'hidden_options' not in st.session_state:
    st.session_state.hidden_options = []

st.title("🏆 KBC স্টাইল MCQ এক্সাম")

if st.session_state.game_over:
    st.subheader("খেলা সমাপ্ত!")
    st.success(f"আপনার অর্জিত পুরস্কার: {st.session_state.score}")
    if st.button("আবার খেলুন"):
        st.session_state.q_index = 0
        st.session_state.score = "০ টাকা"
        st.session_state.game_over = False
        st.session_state.fifty_used = False
        st.session_state.hidden_options = []
        st.rerun()
else:
    if st.session_state.q_index >= len(questions):
        st.balloons()
        st.success(f"অভিনন্দন! আপনি সব প্রশ্নের সঠিক উত্তর দিয়ে জিতেছেন {st.session_state.score}!")
        if st.button("নতুন করে শুরু করুন"):
            st.session_state.q_index = 0
            st.session_state.score = "০ টাকা"
            st.session_state.fifty_used = False
            st.session_state.hidden_options = []
            st.rerun()
    else:
        current_q = questions[st.session_state.q_index]
        
        st.markdown(f"<div class='prize-box'>এই প্রশ্নের মান: {current_q['prize']} | বর্তমান অর্জন: {st.session_state.score}</div>", unsafe_allow_html=True)
        st.write("")

        col1, col2 = st.columns([3, 1])
        with col2:
            if not st.session_state.fifty_used:
                if st.button("💡 50:50 লাইফলাইন"):
                    st.session_state.fifty_used = True
                    wrong_opts = [opt for opt in current_q['options'] if opt != current_q['ans']]
                    st.session_state.hidden_options = random.sample(wrong_opts, 2)
                    st.rerun()
            else:
                st.button("💡 50:50 (ব্যবহৃত)", disabled=True)

        st.subheader(f"প্রশ্ন {st.session_state.q_index + 1}: {current_q['q']}")

        for opt in current_q['options']:
            if opt in st.session_state.hidden_options:
                st.button("❌ ---", key=opt, disabled=True, use_container_width=True)
            else:
                if st.button(opt, key=opt, use_container_width=True):
                    if opt == current_q['ans']:
                        st.session_state.score = current_q['prize']
                        st.session_state.q_index += 1
                        st.session_state.hidden_options = []
                        st.rerun()
                    else:
                        st.error(f"ভুল উত্তর! সঠিক উত্তর ছিল: {current_q['ans']}")
                        st.session_state.game_over = True
                        st.rerun()
