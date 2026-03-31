import streamlit as st
import random

st.set_page_config(page_title="Logic Puzzles", page_icon="🧠", layout="centered")

for key in ["total_stars","activity_log","logic_solved"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

ALL_PUZZLES = [
    {
        "category": "Maths Logic / गणित तर्क",
        "q": "राम के पास 5 आम हैं। वह 2 दे देता है। अब कितने बचे?\nRam has 5 mangoes. He gives away 2. How many are left?",
        "opts": ["2", "3", "5", "7"], "ans": 1, "emoji": "🥭",
        "explanation": "5 - 2 = 3 ✅"
    },
    {
        "category": "Maths Logic / गणित तर्क",
        "q": "अगर 🍎🍎🍎 = 9, तो एक 🍎 = ?\nIf 🍎🍎🍎 = 9, then one 🍎 = ?",
        "opts": ["2", "3", "4", "9"], "ans": 1, "emoji": "🍎",
        "explanation": "9 ÷ 3 = 3 ✅"
    },
    {
        "category": "Real World / असली दुनिया",
        "q": "कौन सा सबसे भारी है? / Which is the heaviest?",
        "opts": ["🪶 Feather पंख", "🍃 Leaf पत्ता", "🪨 Rock पत्थर", "🧸 Teddy टेडी"],
        "ans": 2, "emoji": "⚖️",
        "explanation": "पत्थर / Rock is the heaviest ✅"
    },
    {
        "category": "Days & Time / दिन और समय",
        "q": "सोमवार के बाद कौन सा दिन आता है?\nWhich day comes after Monday?",
        "opts": ["Sunday रविवार", "Tuesday मंगलवार", "Friday शुक्रवार", "Saturday शनिवार"],
        "ans": 1, "emoji": "📅",
        "explanation": "Mon → Tuesday मंगलवार ✅"
    },
    {
        "category": "Multiplication Logic",
        "q": "एक गाय के 4 टाँगें हैं। 3 गायों की कुल टाँगें?\nOne cow has 4 legs. How many legs do 3 cows have?",
        "opts": ["8", "10", "12", "14"], "ans": 2, "emoji": "🐄",
        "explanation": "4 × 3 = 12 ✅"
    },
    {
        "category": "Nature / प्रकृति",
        "q": "कौन सा जानवर उड़ सकता है? / Which animal can fly?",
        "opts": ["🐟 Fish मछली", "🦅 Eagle बाज", "🐢 Tortoise कछुआ", "🐘 Elephant हाथी"],
        "ans": 1, "emoji": "🌤️",
        "explanation": "Eagle/बाज उड़ता है ✅"
    },
    {
        "category": "Sequence / क्रम",
        "q": "अगला नंबर क्या है? / What comes next?\n2, 4, 6, 8, ___",
        "opts": ["9", "10", "11", "12"], "ans": 1, "emoji": "🔢",
        "explanation": "+2 pattern → 10 ✅"
    },
    {
        "category": "Comparison / तुलना",
        "q": "सबसे बड़ा कौन? / Who is the biggest?",
        "opts": ["🐭 Mouse चूहा", "🐱 Cat बिल्ली", "🐘 Elephant हाथी", "🐇 Rabbit खरगोश"],
        "ans": 2, "emoji": "📏",
        "explanation": "हाथी / Elephant is the biggest ✅"
    },
    {
        "category": "Maths Logic / गणित तर्क",
        "q": "एक दर्जन = 12. आधा दर्जन = ?\nOne dozen = 12. Half dozen = ?",
        "opts": ["4", "5", "6", "8"], "ans": 2, "emoji": "🥚",
        "explanation": "12 ÷ 2 = 6 ✅"
    },
    {
        "category": "Real World",
        "q": "बारिश में हम क्या लेकर चलते हैं?\nWhat do we carry in rain?",
        "opts": ["🕶️ Sunglasses", "☂️ Umbrella छाता", "🎩 Hat", "🧢 Cap"],
        "ans": 1, "emoji": "🌧️",
        "explanation": "Umbrella / छाता ✅"
    },
]

st.title("🧠 Logic Puzzles — तर्क पहेलियाँ")
st.caption("Think carefully! / ध्यान से सोचो!")

difficulty = st.radio("Level / स्तर:", ["Easy (5 puzzles)", "Medium (8 puzzles)", "Hard (All 10)"], horizontal=True)
num = {"Easy (5 puzzles)": 5, "Medium (8 puzzles)": 8, "Hard (All 10)": 10}[difficulty]

if "logic_set" not in st.session_state or st.button("🔄 New Set / नए सवाल"):
    st.session_state.logic_set = random.sample(ALL_PUZZLES, num)
    st.session_state.logic_answers = {}
    st.rerun()

puzzles = st.session_state.logic_set
score = 0

for i, p in enumerate(puzzles):
    st.markdown(f"---\n**Puzzle {i+1} — {p['category']}** {p['emoji']}")
    st.markdown(f"**{p['q'].replace(chr(10),'  ')}**")
    ans = st.radio("", p["opts"], key=f"logic_{i}", index=None, label_visibility="collapsed")
    if ans is not None:
        sel = p["opts"].index(ans)
        if sel == p["ans"]:
            st.success(f"🎉 Correct! {p['explanation']}")
            score += 1
        else:
            st.error(f"❌ Wrong! {p['explanation']}")

st.markdown("---")
if st.button("✅ Submit All / सब जमा करो"):
    earned = score * 2
    st.session_state.total_stars += earned
    st.session_state.logic_solved += score
    st.session_state.activity_log.append(f"🧠 Logic: {score}/{num} correct")
    if score == num:
        st.balloons()
        st.success(f"🏆 PERFECT! {score}/{num} — +{earned} Stars! शाबाश!")
    else:
        st.success(f"✅ Score: {score}/{num} — +{earned} Stars!")
