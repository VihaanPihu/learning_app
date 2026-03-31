import streamlit as st

st.set_page_config(page_title="Panchatantra", page_icon="🦁", layout="centered")

for key in ["total_stars","stories_read","activity_log","quizzes_passed"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

PANCHA = {
    "🐒 बंदर और मगरमच्छ — Monkey and Crocodile": {
        "lines": [
            ("एक नदी के किनारे एक बंदर रहता था।", "A monkey lived near a river."),
            ("नदी में एक मगरमच्छ रहता था और वे दोस्त बन गए।", "A crocodile lived in the river and they became friends."),
            ("बंदर रोज़ मगरमच्छ को मीठे फल देता था।", "The monkey used to give sweet fruits to the crocodile daily."),
            ("मगरमच्छ की पत्नी को बंदर का दिल खाना था।", "The crocodile's wife wanted to eat the monkey's heart."),
            ("मगरमच्छ ने बंदर को अपनी पीठ पर बैठाकर नदी में ले गया।", "The crocodile took the monkey on his back into the river."),
            ("बीच नदी में मगरमच्छ ने सच बता दिया।", "In the middle of the river, the crocodile told the truth."),
            ("बंदर ने कहा, 'मेरा दिल तो पेड़ पर छोड़ आया हूँ!'", "The monkey said, 'I left my heart on the tree!'"),
            ("मगरमच्छ उसे वापस ले गया और बंदर कूदकर बच गया।", "The crocodile took him back and the monkey jumped to safety."),
        ],
        "moral": "बुद्धि से मुसीबत से बाहर निकला जा सकता है। / Presence of mind saves you.",
        "quiz": [
            ("मगरमच्छ की पत्नी क्या चाहती थी? / What did the wife want?", ["फल/Fruits","बंदर का दिल/Monkey's heart","मछली/Fish","पानी/Water"], 1),
            ("बंदर ने क्या चाल चली? / What trick did monkey play?", ["भाग गया/Ran away","दिल पेड़ पर कहा/Said heart is on tree","लड़ा/Fought","रोया/Cried"], 1),
        ]
    },
    "🦅 कौआ और लोमड़ी — Crow and Fox": {
        "lines": [
            ("एक कौए को रोटी का टुकड़ा मिला।", "A crow found a piece of bread."),
            ("वह उसे लेकर पेड़ की डाल पर बैठ गया।", "He took it and sat on a tree branch."),
            ("एक चालाक लोमड़ी ने रोटी देखी।", "A clever fox saw the bread."),
            ("लोमड़ी ने कहा, 'वाह! कौए भाई, तुम कितने सुंदर हो!'", "The fox said, 'Wow! Mr. Crow, how beautiful you are!'"),
            ("लोमड़ी बोली, 'ज़रूर तुम्हारी आवाज़ भी बहुत मीठी होगी!'", "The fox said, 'Your voice must also be very sweet!'"),
            ("कौए को झूठी प्रशंसा अच्छी लगी और उसने गाना शुरू किया।", "The crow liked the false praise and started singing."),
            ("मुँह खुलते ही रोटी नीचे गिर गई।", "As soon as his mouth opened, the bread fell."),
            ("लोमड़ी रोटी उठाकर भाग गई।", "The fox picked up the bread and ran away."),
        ],
        "moral": "झूठी तारीफ से सावधान रहो — चापलूसी से मत भूलो। / Beware of flattery.",
        "quiz": [
            ("लोमड़ी ने कौए की क्या तारीफ की? / What did fox praise?", ["आँखें/Eyes","आवाज़/Voice","पंख/Wings","चोंच/Beak"], 1),
            ("कौए ने क्या खोया? / What did crow lose?", ["घोंसला/Nest","रोटी/Bread","पंख/Feather","दोस्त/Friend"], 1),
        ]
    },
    "🐘 हाथी और चींटी — Elephant and Ant": {
        "lines": [
            ("एक बड़ा हाथी था जो बहुत घमंडी था।", "There was a big elephant who was very arrogant."),
            ("वह हर छोटे जानवर को परेशान करता था।", "He used to trouble every small animal."),
            ("एक दिन उसने एक चींटी की बाँबी तोड़ दी।", "One day he destroyed an ant's anthill."),
            ("चींटी ने चेतावनी दी — 'घमंड मत करो।'", "The ant warned him — 'Don't be arrogant.'"),
            ("हाथी हँसा और आगे चला गया।", "The elephant laughed and walked away."),
            ("रात को सैकड़ों चींटियाँ हाथी की सूंड में घुस गईं।", "At night hundreds of ants entered the elephant's trunk."),
            ("हाथी को बहुत तकलीफ हुई और वह रोने लगा।", "The elephant suffered greatly and started crying."),
            ("उसने माफी माँगी और घमंड करना छोड़ दिया।", "He apologized and stopped being arrogant."),
        ],
        "moral": "घमंड का सिर हमेशा नीचा होता है। / Pride comes before a fall.",
        "quiz": [
            ("हाथी किस स्वभाव का था? / What was the elephant's nature?", ["दयालु/Kind","घमंडी/Arrogant","डरपोक/Coward","चालाक/Clever"], 1),
            ("चींटियों ने हाथी को कैसे सबक सिखाया? / How did ants teach lesson?", ["काटा/Bit","सूंड में घुसीं/Entered trunk","भगाया/Chased","रोया/Cried"], 1),
        ]
    },
}

st.title("🦁 Panchatantra — पंचतंत्र कथाएं")
st.caption("Ancient Indian wisdom stories / प्राचीन भारतीय कहानियाँ")

story_name = st.selectbox("📚 कहानी चुनो:", list(PANCHA.keys()))
story = PANCHA[story_name]

if st.button("📖 Read & Earn ⭐ (+5 Stars)"):
    st.session_state.total_stars += 5
    st.session_state.stories_read += 1
    st.session_state.activity_log.append(f"🦁 Panchatantra: {story_name}")
    st.success("🎉 +5 Stars!")

st.markdown("---")
for i, (hindi, english) in enumerate(story["lines"]):
    with st.expander(f"**Line {i+1}:** {hindi}", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"🇮🇳 **हिंदी:** {hindi}")
        with col2:
            st.markdown(f"🇬🇧 **English:** *{english}*")

st.markdown(f"\n### 💡 Moral / सीख\n> **{story['moral']}**")
st.markdown("---")
st.markdown("### 📝 Quiz!")

score = 0
for qi, (question, options, correct) in enumerate(story["quiz"]):
    st.markdown(f"**Q{qi+1}: {question}**")
    ans = st.radio("", options, key=f"pancha_q_{story_name}_{qi}", index=None, label_visibility="collapsed")
    if ans is not None:
        if options.index(ans) == correct:
            st.success("🎉 Correct! +3 Stars")
            score += 1
        else:
            st.error(f"❌ Correct: {options[correct]}")

if st.button("✅ Submit Quiz"):
    earned = score * 3
    st.session_state.total_stars += earned
    st.session_state.quizzes_passed += 1
    st.session_state.activity_log.append(f"✅ Panchatantra Quiz: {score}/{len(story['quiz'])}")
    st.balloons()
    st.success(f"🏆 {score}/{len(story['quiz'])} — +{earned} Stars!")
