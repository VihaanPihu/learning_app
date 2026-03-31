import streamlit as st

st.set_page_config(page_title="Hindi Stories", page_icon="📖", layout="centered")

# --- Session state init ---
for key in ["total_stars","stories_read","activity_log"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

STORIES = {
    "🐦 प्यासा कौआ — The Thirsty Crow": {
        "lines": [
            ("एक बार एक कौआ था जो बहुत प्यासा था।", "Once there was a crow who was very thirsty."),
            ("वह पानी की तलाश में इधर-उधर उड़ने लगा।", "He started flying around in search of water."),
            ("उसे एक घड़ा मिला जिसमें थोड़ा पानी था।", "He found a pot with a little water in it."),
            ("लेकिन पानी इतना नीचे था कि उसकी चोंच नहीं पहुँच सकती थी।", "But the water was so low that his beak couldn't reach it."),
            ("कौए ने सोचा और एक उपाय निकाला।", "The crow thought and found a solution."),
            ("उसने एक-एक पत्थर उठाकर घड़े में डालना शुरू किया।", "He started dropping stones into the pot one by one."),
            ("धीरे-धीरे पानी ऊपर आ गया।", "Slowly, the water rose up."),
            ("कौए ने खूब पानी पिया और उड़ गया।", "The crow drank plenty of water and flew away."),
        ],
        "moral": "बुद्धि से हर मुश्किल सुलझाई जा सकती है। / Intelligence can solve every problem.",
        "quiz": [
            ("कौआ क्या ढूंढ रहा था? / What was the crow looking for?", ["खाना/Food","पानी/Water","घोंसला/Nest","दोस्त/Friend"], 1),
            ("कौए ने घड़े में क्या डाला? / What did the crow put in the pot?", ["रेत/Sand","पत्थर/Stones","पत्तियाँ/Leaves","लकड़ी/Wood"], 1),
            ("इस कहानी की सीख? / Moral of the story?", ["तेज़ उड़ो","बुद्धि से काम लो / Use brain","पानी मत पियो","सो जाओ"], 1),
        ]
    },
    "🐢 खरगोश और कछुआ — Hare and Tortoise": {
        "lines": [
            ("एक जंगल में एक खरगोश और कछुआ रहते थे।", "In a forest lived a hare and a tortoise."),
            ("खरगोश हमेशा अपनी तेज़ रफ़्तार पर घमंड करता था।", "The hare always boasted about his speed."),
            ("एक दिन कछुए ने खरगोश को दौड़ की चुनौती दी।", "One day the tortoise challenged the hare to a race."),
            ("दौड़ शुरू हुई — खरगोश तेज़ी से दौड़ा और आगे निकल गया।", "The race began — the hare ran fast and went ahead."),
            ("खरगोश ने सोचा — थोड़ा सो लेता हूँ।", "The hare thought — let me take a short nap."),
            ("कछुआ धीरे-धीरे, बिना रुके चलता रहा।", "The tortoise kept moving slowly, without stopping."),
            ("खरगोश की नींद नहीं टूटी और कछुआ आगे निकल गया।", "The hare didn't wake up and the tortoise moved ahead."),
            ("कछुआ दौड़ जीत गया और खरगोश का घमंड टूट गया।", "The tortoise won the race and the hare's pride was broken."),
        ],
        "moral": "धीरे-धीरे से भी जीत होती है — घमंड नहीं करना चाहिए। / Slow and steady wins the race.",
        "quiz": [
            ("दौड़ किसने जीती? / Who won the race?", ["खरगोश/Hare","कछुआ/Tortoise","शेर/Lion","भालू/Bear"], 1),
            ("खरगोश ने बीच में क्या किया? / What did the hare do?", ["खाया/Ate","नाचा/Danced","सो गया/Slept","रोया/Cried"], 2),
            ("इस कहानी की सीख? / Moral?", ["तेज़ दौड़ो","घमंड करो","धीरे-धीरे जीत / Slow steady wins","सो जाओ"], 2),
        ]
    },
    "🦁 शेर और चूहा — Lion and Mouse": {
        "lines": [
            ("एक दिन एक चूहा सोते हुए शेर के ऊपर चढ़ गया।", "One day a mouse ran over a sleeping lion."),
            ("शेर की नींद टूट गई और उसने चूहे को पकड़ लिया।", "The lion woke up and caught the mouse."),
            ("चूहे ने विनती की — 'मुझे छोड़ दो, एक दिन मैं काम आऊँगा।'", "The mouse begged — 'Let me go, one day I will help you.'"),
            ("शेर हँसा और उसने चूहे को छोड़ दिया।", "The lion laughed and released the mouse."),
            ("कुछ दिनों बाद शेर एक जाल में फँस गया।", "A few days later the lion got caught in a net."),
            ("शेर जोर से दहाड़ा।", "The lion roared loudly."),
            ("चूहे ने आवाज़ सुनी और दौड़कर आया।", "The mouse heard and came running."),
            ("चूहे ने अपने नुकीले दाँतों से जाल काट दिया और शेर आज़ाद हो गया।", "The mouse cut the net with sharp teeth and freed the lion."),
        ],
        "moral": "छोटों को कभी कमज़ोर मत समझो — हर किसी की मदद काम आती है। / Never underestimate the small.",
        "quiz": [
            ("चूहे ने क्या काटा? / What did the mouse cut?", ["रस्सी/Rope","जाल/Net","पेड़/Tree","घास/Grass"], 1),
            ("शेर ने पहले चूहे के साथ क्या किया? / What did the lion do first?", ["खा गया/Ate him","छोड़ दिया/Let him go","मारा/Hit","सुलाया/Put to sleep"], 1),
        ]
    },
}

st.title("📖 Hindi Stories — हिंदी कहानियाँ")
st.caption("Line-by-line Hindi + English • Click to read aloud!")

story_name = st.selectbox("📚 कहानी चुनो / Choose a Story:", list(STORIES.keys()))
story = STORIES[story_name]

if st.button("📖 Read / पढ़ो — Mark as Read & Earn ⭐"):
    st.session_state.total_stars += 5
    st.session_state.stories_read += 1
    st.session_state.activity_log.append(f"📖 Read: {story_name}")
    st.success("🎉 +5 Stars earned! शाबाश!")

st.markdown("---")
st.markdown("### 📝 Story Lines — कहानी की पंक्तियाँ")
st.info("💡 Click any line / किसी भी पंक्ति पर क्लिक करो to highlight it!")

for i, (hindi, english) in enumerate(story["lines"]):
    with st.expander(f"**Line {i+1}:** {hindi}", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"🇮🇳 **हिंदी:** {hindi}")
        with col2:
            st.markdown(f"🇬🇧 **English:** *{english}*")

st.markdown("---")
st.markdown(f"### 💡 Moral / सीख\n> **{story['moral']}**")

st.markdown("---")
st.markdown("### 📝 Quiz Time! — प्रश्नोत्तरी")

score = 0
for qi, (question, options, correct) in enumerate(story["quiz"]):
    st.markdown(f"**Q{qi+1}: {question}**")
    ans = st.radio("", options, key=f"story_q_{story_name}_{qi}", index=None, label_visibility="collapsed")
    if ans is not None:
        if options.index(ans) == correct:
            st.success("🎉 Correct! शाबाश! +3 Stars")
            score += 1
        else:
            st.error(f"❌ Correct: {options[correct]}")

if st.button("✅ Submit Quiz / जमा करो"):
    earned = score * 3
    st.session_state.total_stars += earned
    st.session_state.quizzes_passed = st.session_state.get("quizzes_passed", 0) + 1
    st.session_state.activity_log.append(f"✅ Quiz: {story_name} — {score}/{len(story['quiz'])}")
    st.balloons()
    st.success(f"🏆 Score: {score}/{len(story['quiz'])} — +{earned} Stars!")
