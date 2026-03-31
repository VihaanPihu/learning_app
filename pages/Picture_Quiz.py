import streamlit as st
import random

st.set_page_config(page_title="Picture Quiz", page_icon="🖼️", layout="centered")

for key in ["total_stars","activity_log","quizzes_passed"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

ALL_MCQ = [
    {"emoji":"🦁","q":"यह कौन सा जानवर है? / What animal is this?",
     "opts":["🐯 Tiger बाघ","🦁 Lion शेर","🐻 Bear भालू","🐘 Elephant हाथी"],"ans":1,"category":"Animals"},
    {"emoji":"🍌","q":"यह क्या है? / What is this?",
     "opts":["🍎 Apple सेब","🥭 Mango आम","🍌 Banana केला","🍇 Grapes अंगूर"],"ans":2,"category":"Fruits"},
    {"emoji":"✏️","q":"यह किस काम आता है? / Used for?",
     "opts":["✂️ Cutting काटना","✏️ Writing लिखना","🪣 Cleaning सफाई","🔨 Hammering"],"ans":1,"category":"Objects"},
    {"emoji":"🌧️","q":"बारिश में हम क्या लेते हैं? / What in rain?",
     "opts":["🕶️ Sunglasses","☂️ Umbrella छाता","🎩 Hat टोपी","🧢 Cap"],"ans":1,"category":"Real World"},
    {"emoji":"🐟","q":"मछली कहाँ रहती है? / Where does fish live?",
     "opts":["🌲 Tree पेड़","🌊 Water पानी","🏔️ Mountain पहाड़","🏠 Home घर"],"ans":1,"category":"Animals"},
    {"emoji":"☀️","q":"यह क्या है? / What is this?",
     "opts":["🌙 Moon चाँद","⭐ Star तारा","☀️ Sun सूरज","🌈 Rainbow"],"ans":2,"category":"Nature"},
    {"emoji":"🚗","q":"यह किससे चलती है? / What makes it move?",
     "opts":["पानी/Water","पेट्रोल/Petrol","दूध/Milk","हवा/Air"],"ans":1,"category":"Vehicles"},
    {"emoji":"📚","q":"यह कहाँ मिलती है? / Where do you find these?",
     "opts":["रसोई/Kitchen","बाज़ार/Market","स्कूल/School","अस्पताल/Hospital"],"ans":2,"category":"School"},
    {"emoji":"🐄","q":"गाय हमें क्या देती है? / What does cow give us?",
     "opts":["अंडे/Eggs","दूध/Milk","ऊन/Wool","शहद/Honey"],"ans":1,"category":"Animals"},
    {"emoji":"🌱","q":"पौधे को क्या चाहिए? / What do plants need?",
     "opts":["पेट्रोल/Petrol","दूध/Milk","पानी+धूप/Water+Sun","दवाई/Medicine"],"ans":2,"category":"Nature"},
    {"emoji":"🏥","q":"डॉक्टर कहाँ मिलते हैं? / Where do you find doctors?",
     "opts":["स्कूल/School","मंदिर/Temple","अस्पताल/Hospital","बाज़ार/Market"],"ans":2,"category":"Community"},
    {"emoji":"🔥","q":"यह क्या है? / What is this?",
     "opts":["पानी/Water","आग/Fire","बर्फ/Ice","हवा/Wind"],"ans":1,"category":"Nature"},
]

st.title("🖼️ Picture Quiz — चित्र प्रश्नोत्तरी")
st.caption("Look at the picture and answer! / चित्र देखो और जवाब दो!")

if "mcq_set" not in st.session_state or st.button("🔄 New Quiz / नई प्रश्नोत्तरी"):
    st.session_state.mcq_set = random.sample(ALL_MCQ, 8)
    st.session_state.mcq_done = False
    st.rerun()

mcqs = st.session_state.mcq_set
score = 0

for i, q in enumerate(mcqs):
    st.markdown(f"---\n**Question {i+1} — {q['category']}**")
    st.markdown(f"<div style='font-size:4rem;text-align:center'>{q['emoji']}</div>", unsafe_allow_html=True)
    st.markdown(f"**{q['q']}**")
    col1, col2 = st.columns(2)
    ans = None
    with col1:
        if st.button(q["opts"][0], key=f"mcq_{i}_0", use_container_width=True):
            st.session_state[f"mcq_ans_{i}"] = 0
        if st.button(q["opts"][2], key=f"mcq_{i}_2", use_container_width=True):
            st.session_state[f"mcq_ans_{i}"] = 2
    with col2:
        if st.button(q["opts"][1], key=f"mcq_{i}_1", use_container_width=True):
            st.session_state[f"mcq_ans_{i}"] = 1
        if st.button(q["opts"][3], key=f"mcq_{i}_3", use_container_width=True):
            st.session_state[f"mcq_ans_{i}"] = 3

    if f"mcq_ans_{i}" in st.session_state:
        sel = st.session_state[f"mcq_ans_{i}"]
        if sel == q["ans"]:
            st.success(f"✅ Correct! {q['opts'][q['ans']]} 🎉")
            score += 1
        else:
            st.error(f"❌ Wrong! Correct: {q['opts'][q['ans']]}")

st.markdown("---")
if st.button("🏆 See My Score / मेरा स्कोर"):
    earned = score * 2
    st.session_state.total_stars += earned
    st.session_state.quizzes_passed += 1
    st.session_state.activity_log.append(f"🖼️ Picture Quiz: {score}/{len(mcqs)}")
    if score >= 7:
        st.balloons()
        st.success(f"🏆 Excellent! {score}/{len(mcqs)} — +{earned} Stars! शाबाश!")
    elif score >= 5:
        st.success(f"👍 Good! {score}/{len(mcqs)} — +{earned} Stars!")
    else:
        st.info(f"📚 Keep trying! {score}/{len(mcqs)} — +{earned} Stars!")
