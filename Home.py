import streamlit as st

st.set_page_config(
    page_title="🌟 Bal Gyan Mandir",
    page_icon="🌟",
    layout="centered"
)

st.markdown("""
<style>
.main-title {
    font-size: 2.4rem;
    text-align: center;
    background: linear-gradient(90deg, #FF7043, #FFD600, #66BB6A, #4FC3F7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 900;
    margin-bottom: 0.2rem;
}
.sub-title { text-align: center; color: #666; font-size: 1.1rem; margin-bottom: 1.5rem; }
.tip-box {
    background: linear-gradient(135deg, #FFF9C4, #FFE082);
    border-radius: 14px; padding: 14px 18px; margin-top: 20px;
    border-left: 5px solid #FFD600; color: #5C3D11; font-size: 0.95rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🌟 बाल ज्ञान मंदिर</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Bal Gyan Mandir — Learning is Fun! पढ़ना मज़ेदार है!</div>', unsafe_allow_html=True)

# --- Session state init ---
if "total_stars" not in st.session_state:
    st.session_state.total_stars = 0
if "activity_log" not in st.session_state:
    st.session_state.activity_log = []
if "stories_read" not in st.session_state:
    st.session_state.stories_read = 0
if "math_correct" not in st.session_state:
    st.session_state.math_correct = 0
if "quizzes_passed" not in st.session_state:
    st.session_state.quizzes_passed = 0

col1, col2, col3, col4 = st.columns(4)
col1.metric("⭐ Stars", st.session_state.total_stars)
col2.metric("📖 Stories", st.session_state.stories_read)
col3.metric("🔢 Math", st.session_state.math_correct)
col4.metric("✅ Quizzes", st.session_state.quizzes_passed)

st.markdown("---")
st.markdown("### 📌 Use the **Sidebar ←** to navigate / साइडबार से section चुनो")

sections = [
    ("📖", "Hindi_Stories", "Hindi Stories", "हिंदी कहानियाँ"),
    ("💡", "Moral_Stories", "Moral Stories", "नैतिक कहानियाँ"),
    ("🦁", "Panchatantra", "Panchatantra", "पंचतंत्र कथाएं"),
    ("🌙", "Bedtime_Stories", "Bedtime Stories", "रात की कहानियाँ"),
    ("🧠", "Logic_Puzzles", "Logic Puzzles", "तर्क पहेलियाँ"),
    ("🎨", "Patterns", "Pattern Recognition", "पैटर्न पहचानो"),
    ("🖼️", "Picture_Quiz", "Picture Quiz", "चित्र प्रश्नोत्तरी"),
    ("🏆", "Progress", "My Progress", "मेरी प्रगति"),
    ("➕", "Addition", "Addition", "जोड़"),
    ("➖", "Subtraction", "Subtraction", "घटाव"),
    ("✖️", "multiplication", "Multiplication", "गुणा"),
    ("🧮", "Table", "Tables", "पहाड़े"),
    ("📚", "word_meaning", "Word Game", "शब्द खेल"),
]

for i in range(0, len(sections), 2):
    c1, c2 = st.columns(2)
    with c1:
        e, pg, name, hindi = sections[i]
        st.markdown(f"**{e} {name}** — {hindi}")
    with c2:
        if i+1 < len(sections):
            e, pg, name, hindi = sections[i+1]
            st.markdown(f"**{e} {name}** — {hindi}")

st.markdown("""
<div class="tip-box">
💡 <b>Tip for Nitya:</b> Har section mein questions solve karo aur ⭐ stars kamao!<br>
Stars page par apni progress dekho! 🏆
</div>
""", unsafe_allow_html=True)
