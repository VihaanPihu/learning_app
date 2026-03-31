import streamlit as st

st.set_page_config(page_title="My Progress", page_icon="🏆", layout="centered")

for key in ["total_stars","stories_read","math_correct","quizzes_passed","logic_solved","pattern_solved","activity_log"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

st.title("🏆 My Progress — मेरी प्रगति")
st.caption("See how much you've learned! / देखो कितना सीखा!")

# --- Stars & Level ---
stars = st.session_state.total_stars
if stars < 10:
    level, level_emoji = "Beginner / शुरुआती", "🌱"
elif stars < 30:
    level, level_emoji = "Learner / सीखने वाला", "📚"
elif stars < 60:
    level, level_emoji = "Explorer / खोजी", "🔭"
elif stars < 100:
    level, level_emoji = "Champion / चैंपियन", "🏆"
else:
    level, level_emoji = "Master / महारथी", "👑"

st.markdown(f"## {level_emoji} Level: **{level}**")
st.progress(min(stars / 100, 1.0), text=f"⭐ {stars} / 100 Stars")

st.markdown("---")

# --- Stats Grid ---
col1, col2, col3 = st.columns(3)
col1.metric("⭐ Total Stars", stars)
col2.metric("📖 Stories Read", st.session_state.stories_read)
col3.metric("✅ Quizzes Passed", st.session_state.quizzes_passed)

col4, col5, col6 = st.columns(3)
col4.metric("🧠 Logic Solved", st.session_state.logic_solved)
col5.metric("🎨 Patterns Done", st.session_state.pattern_solved)
col6.metric("🔢 Math Correct", st.session_state.math_correct)

st.markdown("---")

# --- Badges ---
st.markdown("### 🎖️ Badges / बैज")

BADGES = [
    ("🌟", "First Star", stars >= 1, "Earn your first star"),
    ("📖", "Story Reader", st.session_state.stories_read >= 1, "Read your first story"),
    ("📚", "Book Worm", st.session_state.stories_read >= 5, "Read 5 stories"),
    ("🔢", "Math Starter", st.session_state.math_correct >= 3, "Solve 3 math problems"),
    ("🧮", "Math Wizard", st.session_state.math_correct >= 10, "Solve 10 math problems"),
    ("🧠", "Logic Thinker", st.session_state.logic_solved >= 3, "Solve 3 logic puzzles"),
    ("🎨", "Pattern Pro", st.session_state.pattern_solved >= 5, "Solve 5 patterns"),
    ("✅", "Quiz Master", st.session_state.quizzes_passed >= 3, "Pass 3 quizzes"),
    ("🏆", "Star Champion", stars >= 30, "Earn 30 stars"),
    ("👑", "Grand Master", stars >= 100, "Earn 100 stars"),
]

cols = st.columns(2)
for i, (emoji, name, unlocked, desc) in enumerate(BADGES):
    with cols[i % 2]:
        if unlocked:
            st.success(f"{emoji} **{name}** — {desc} ✅")
        else:
            st.info(f"🔒 *{name}* — {desc}")

st.markdown("---")

# --- Activity Log ---
st.markdown("### 📋 Recent Activity / हाल की गतिविधि")
if st.session_state.activity_log:
    for act in reversed(st.session_state.activity_log[-15:]):
        st.markdown(f"• {act}")
else:
    st.info("No activity yet! Start learning to see your progress here. 🚀")

if st.button("🔄 Reset Progress / प्रगति रीसेट करो"):
    for key in ["total_stars","stories_read","math_correct","quizzes_passed","logic_solved","pattern_solved","activity_log"]:
        st.session_state[key] = 0 if key != "activity_log" else []
    st.success("✅ Progress reset!")
    st.rerun()
