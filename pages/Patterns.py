import streamlit as st

st.set_page_config(page_title="Patterns", page_icon="🎨", layout="centered")

for key in ["total_stars","activity_log","pattern_solved"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

PATTERNS = [
    {"seq": "🔴 🔵 🔴 🔵 🔴", "ans": "🔵", "hint": "Red Blue pattern / लाल नीला पैटर्न", "type": "Color Pattern"},
    {"seq": "⭐ ⭐ 🌙 ⭐ ⭐", "ans": "🌙", "hint": "2 stars then moon / 2 तारे फिर चाँद", "type": "Shape Pattern"},
    {"seq": "🐱 🐶 🐱 🐶 🐱", "ans": "🐶", "hint": "Cat Dog alternating / बिल्ली कुत्ता बारी-बारी", "type": "Animal Pattern"},
    {"seq": "🍎 🍊 🍋 🍎 🍊", "ans": "🍋", "hint": "Apple Orange Lemon / सेब संतरा नींबू", "type": "Fruit Pattern"},
    {"seq": "🔺 🔷 🔺 🔷 🔺", "ans": "🔷", "hint": "Triangle Diamond / त्रिभुज हीरा", "type": "Shape Pattern"},
    {"seq": "1️⃣ 2️⃣ 3️⃣ 1️⃣ 2️⃣", "ans": "3️⃣", "hint": "1-2-3 repeating / 1-2-3 दोहराता है", "type": "Number Pattern"},
    {"seq": "☀️ 🌧️ ☀️ 🌧️ ☀️", "ans": "🌧️", "hint": "Sun Rain alternating / धूप बारिश", "type": "Weather Pattern"},
    {"seq": "🟥 🟥 🟦 🟥 🟥", "ans": "🟦", "hint": "Two red then one blue / दो लाल फिर एक नीला", "type": "Color Pattern"},
]

NUMBER_PATTERNS = [
    {"seq": "2, 4, 6, 8, ___", "ans": "10", "hint": "+2 each time / हर बार +2", "type": "Even Numbers"},
    {"seq": "1, 3, 5, 7, ___", "ans": "9", "hint": "+2 each time (odd) / विषम संख्या", "type": "Odd Numbers"},
    {"seq": "5, 10, 15, 20, ___", "ans": "25", "hint": "+5 each time / हर बार +5", "type": "Multiples of 5"},
    {"seq": "10, 20, 30, 40, ___", "ans": "50", "hint": "+10 each time / हर बार +10", "type": "Multiples of 10"},
    {"seq": "1, 2, 4, 8, ___", "ans": "16", "hint": "×2 each time / हर बार ×2", "type": "Doubling Pattern"},
    {"seq": "100, 90, 80, 70, ___", "ans": "60", "hint": "-10 each time / हर बार -10", "type": "Counting Back"},
    {"seq": "3, 6, 9, 12, ___", "ans": "15", "hint": "Table of 3 / 3 का पहाड़ा", "type": "Table of 3"},
]

st.title("🎨 Pattern Recognition — पैटर्न पहचानो")
st.caption("Find what comes next! / अगला क्या आएगा?")

tab1, tab2 = st.tabs(["🎨 Emoji Patterns", "🔢 Number Patterns"])

with tab1:
    st.markdown("### 🎨 Emoji Patterns — चित्र पैटर्न")
    emoji_score = 0
    for i, p in enumerate(PATTERNS):
        st.markdown(f"**Pattern {i+1} — {p['type']}**")
        st.markdown(f"💡 Hint: *{p['hint']}*")
        st.markdown(f"### {p['seq']} **❓**")
        ans = st.text_input(f"What comes next? / अगला क्या है?", key=f"epat_{i}", placeholder="Type emoji or text")
        if ans:
            if ans.strip() == p["ans"]:
                st.success(f"🎉 Correct! Answer: {p['ans']}")
                emoji_score += 1
            else:
                st.error(f"❌ Answer: {p['ans']}")
        st.markdown("---")

    if st.button("✅ Submit Emoji Patterns"):
        earned = emoji_score * 2
        st.session_state.total_stars += earned
        st.session_state.pattern_solved += emoji_score
        st.session_state.activity_log.append(f"🎨 Patterns: {emoji_score}/{len(PATTERNS)}")
        st.balloons()
        st.success(f"🏆 {emoji_score}/{len(PATTERNS)} — +{earned} Stars!")

with tab2:
    st.markdown("### 🔢 Number Patterns — संख्या पैटर्न")
    num_score = 0
    for i, p in enumerate(NUMBER_PATTERNS):
        st.markdown(f"**Pattern {i+1} — {p['type']}**")
        st.markdown(f"💡 Rule: *{p['hint']}*")
        st.markdown(f"### `{p['seq']}`")
        ans = st.number_input("Answer / उत्तर:", key=f"npat_{i}", step=1, value=None)
        if ans is not None:
            if str(int(ans)) == p["ans"]:
                st.success(f"🎉 Correct! {p['ans']}")
                num_score += 1
            else:
                st.error(f"❌ Answer: {p['ans']}")
        st.markdown("---")

    if st.button("✅ Submit Number Patterns"):
        earned = num_score * 2
        st.session_state.total_stars += earned
        st.session_state.pattern_solved += num_score
        st.session_state.activity_log.append(f"🔢 Number Patterns: {num_score}/{len(NUMBER_PATTERNS)}")
        st.balloons()
        st.success(f"🏆 {num_score}/{len(NUMBER_PATTERNS)} — +{earned} Stars!")
