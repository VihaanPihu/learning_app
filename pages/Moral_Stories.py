import streamlit as st

st.set_page_config(page_title="Moral Stories", page_icon="💡", layout="centered")

for key in ["total_stars","stories_read","activity_log","quizzes_passed"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

MORAL_STORIES = {
    "🪓 ईमानदार लकड़हारा — Honest Woodcutter": {
        "lines": [
            ("एक गरीब लकड़हारा जंगल में लकड़ी काटता था।", "A poor woodcutter used to cut wood in the forest."),
            ("एक दिन उसकी कुल्हाड़ी नदी में गिर गई।", "One day his axe fell into the river."),
            ("वह बहुत दुखी हुआ और रोने लगा।", "He became very sad and started crying."),
            ("नदी की देवी प्रकट हुई और बोली, 'क्या हुआ?'", "The river goddess appeared and said, 'What happened?'"),
            ("देवी ने सोने की कुल्हाड़ी दिखाई — 'क्या यह तुम्हारी है?'", "The goddess showed a golden axe — 'Is this yours?'"),
            ("लकड़हारे ने कहा, 'नहीं, यह मेरी नहीं है।'", "The woodcutter said, 'No, this is not mine.'"),
            ("देवी ने चाँदी की कुल्हाड़ी दिखाई — फिर मना किया।", "The goddess showed silver axe — he refused again."),
            ("देवी ने असली कुल्हाड़ी दी और ईमानदारी की इनाम में सोने-चाँदी की भी दी।", "The goddess gave his real axe and rewarded his honesty with gold and silver ones too."),
        ],
        "moral": "ईमानदारी सबसे अच्छी नीति है। / Honesty is the best policy.",
        "quiz": [
            ("लकड़हारे की कुल्हाड़ी कहाँ गिरी? / Where did the axe fall?", ["पहाड़/Mountain","नदी/River","कुएँ/Well","घर/Home"], 1),
            ("देवी ने इनाम में क्या दिया? / What reward did the goddess give?", ["पैसे/Money","सोने-चाँदी की कुल्हाड़ी/Gold-Silver axe","घर/House","खाना/Food"], 1),
            ("कहानी की सीख? / Moral?", ["झूठ बोलो","ईमानदार रहो / Be honest","लालची बनो","रोओ"], 1),
        ]
    },
    "🐺 झूठा चरवाहा — Boy Who Cried Wolf": {
        "lines": [
            ("एक गाँव में एक चरवाहा लड़का था।", "In a village there was a shepherd boy."),
            ("वह पहाड़ पर भेड़ें चराता था।", "He used to graze sheep on the hill."),
            ("एक दिन उसने मज़े के लिए चिल्लाया, 'भेड़िया आया!'", "One day for fun he shouted, 'Wolf! Wolf!'"),
            ("गाँव वाले दौड़कर आए लेकिन कोई भेड़िया नहीं था।", "Villagers came running but there was no wolf."),
            ("लड़के ने यह मज़ाक कई बार दोहराया।", "The boy repeated this joke many times."),
            ("एक दिन सच में भेड़िया आ गया।", "One day a real wolf came."),
            ("लड़के ने चिल्लाया लेकिन किसी ने नहीं सुना।", "The boy shouted but no one listened."),
            ("भेड़िए ने सारी भेड़ें भगा दीं।", "The wolf drove away all the sheep."),
        ],
        "moral": "झूठ बोलने वाले पर कोई भरोसा नहीं करता। / No one trusts a liar.",
        "quiz": [
            ("लड़के ने झूठ क्यों बोला? / Why did the boy lie?", ["डर/Fear","मज़े के लिए/For fun","भूख/Hunger","नींद/Sleep"], 1),
            ("जब असली भेड़िया आया तो क्या हुआ? / What happened when real wolf came?", ["गाँव वाले आए","किसी ने नहीं सुना/Nobody listened","लड़का भाग गया","भेड़ें बच गईं"], 1),
        ]
    },
    "🐜 चींटी और टिड्डा — Ant and Grasshopper": {
        "lines": [
            ("गर्मियों में चींटी मेहनत से खाना इकट्ठा करती थी।", "In summer the ant worked hard collecting food."),
            ("टिड्डा गाता और नाचता रहता था।", "The grasshopper kept singing and dancing."),
            ("टिड्डे ने चींटी से कहा, 'आराम करो, मौज करो!'", "The grasshopper told the ant, 'Relax, have fun!'"),
            ("चींटी ने कहा, 'सर्दी के लिए खाना जमा कर रही हूँ।'", "The ant said, 'I am storing food for winter.'"),
            ("जब सर्दी आई, बर्फ पड़ने लगी।", "When winter came, it started snowing."),
            ("टिड्डे के पास खाने को कुछ नहीं था।", "The grasshopper had nothing to eat."),
            ("टिड्डा भूखा, ठिठुरता चींटी के पास गया।", "The hungry, shivering grasshopper went to the ant."),
            ("चींटी ने उसे खाना दिया और टिड्डे को गलती समझ आई।", "The ant gave food and the grasshopper realized his mistake."),
        ],
        "moral": "आज की मेहनत कल काम आती है। / Hard work today pays tomorrow.",
        "quiz": [
            ("गर्मियों में चींटी क्या करती थी? / What did the ant do in summer?", ["नाचती/Danced","खाना इकट्ठा करती/Collected food","सोती/Slept","गाती/Sang"], 1),
            ("सर्दी में टिड्डे के पास क्या नहीं था? / What did grasshopper lack?", ["घर/House","खाना/Food","दोस्त/Friend","कपड़े/Clothes"], 1),
        ]
    },
}

st.title("💡 Moral Stories — नैतिक कहानियाँ")
st.caption("Moral values through stories / कहानियों से मूल्य सीखो")

story_name = st.selectbox("📚 कहानी चुनो:", list(MORAL_STORIES.keys()))
story = MORAL_STORIES[story_name]

if st.button("📖 Read & Earn ⭐ (+5 Stars)"):
    st.session_state.total_stars += 5
    st.session_state.stories_read += 1
    st.session_state.activity_log.append(f"💡 Moral Story: {story_name}")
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
    ans = st.radio("", options, key=f"moral_q_{story_name}_{qi}", index=None, label_visibility="collapsed")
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
    st.session_state.activity_log.append(f"✅ Moral Quiz: {score}/{len(story['quiz'])}")
    st.balloons()
    st.success(f"🏆 {score}/{len(story['quiz'])} — +{earned} Stars!")
