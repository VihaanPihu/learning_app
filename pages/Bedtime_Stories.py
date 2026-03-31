import streamlit as st

st.set_page_config(page_title="Bedtime Stories", page_icon="🌙", layout="centered")

for key in ["total_stars","stories_read","activity_log"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

BEDTIME = {
    "⭐ नन्हा तारा — The Little Star": {
        "lines": [
            ("रात के आसमान में बहुत सारे तारे चमकते थे।", "Many stars shone in the night sky."),
            ("एक नन्हा तारा बाकी तारों से छोटा था।", "One little star was smaller than the rest."),
            ("वह सोचता था — 'मैं इतना छोटा हूँ, कोई नहीं देखेगा।'", "He thought — 'I am so small, no one will notice me.'"),
            ("एक रात एक बच्ची ने खिड़की से बाहर देखा।", "One night a little girl looked out of the window."),
            ("उसने कहा, 'वो छोटा तारा कितना प्यारा है!'", "She said, 'How lovely that little star is!'"),
            ("नन्हे तारे ने खुशी से और ज़ोर से चमकना शुरू किया।", "The little star started shining even brighter with joy."),
            ("उस रात सारे बच्चे उसी नन्हे तारे को देखते रहे।", "That night all the children kept looking at the little star."),
        ],
        "moral": "हर कोई खास होता है — छोटे हो या बड़े। / Everyone is special.",
    },
    "🌙 चंदा मामा — Uncle Moon": {
        "lines": [
            ("आसमान में चंदा मामा रोज़ रात आते थे।", "Uncle Moon came every night in the sky."),
            ("बच्चे उन्हें देखकर बहुत खुश होते थे।", "Children used to be very happy seeing them."),
            ("एक रात बादल आ गए और चंदा मामा छुप गए।", "One night clouds came and Uncle Moon hid."),
            ("बच्चे उदास हो गए।", "The children became sad."),
            ("चंदा मामा ने बादलों से कहा, 'हटो, मुझे जाना है।'", "Uncle Moon told the clouds, 'Move, I need to go.'"),
            ("बादल हट गए और चंदा मामा फिर चमकने लगे।", "The clouds moved and Uncle Moon shone again."),
            ("सारे बच्चे खुशी से सो गए।", "All the children happily went to sleep."),
        ],
        "moral": "प्यार हमेशा रास्ता निकाल लेता है। / Love always finds a way.",
    },
    "🌸 जादुई बगीचा — The Magic Garden": {
        "lines": [
            ("एक छोटी बच्ची थी जिसका नाम मीना था।", "There was a little girl named Meena."),
            ("उसे फूल बहुत पसंद थे।", "She loved flowers very much."),
            ("एक दिन उसे एक जादुई बीज मिला।", "One day she found a magical seed."),
            ("उसने उसे प्यार से ज़मीन में बोया।", "She planted it in the ground with love."),
            ("रोज़ पानी दिया और देखभाल की।", "She watered it and took care of it daily."),
            ("कुछ दिनों में एक सुंदर फूल खिला।", "After a few days a beautiful flower bloomed."),
            ("फूल में एक परी थी जो मुस्कुरा रही थी।", "In the flower was a fairy who was smiling."),
            ("परी ने कहा, 'मेहनत और प्यार से सब कुछ मिलता है।'", "The fairy said, 'Hard work and love gets you everything.'"),
        ],
        "moral": "मेहनत और प्यार से सब कुछ संभव है। / With love and effort everything is possible.",
    },
}

st.title("🌙 Bedtime Stories — रात की कहानियाँ")
st.caption("Soft, soothing stories for bedtime / सोने से पहले की कहानियाँ 🌟")

st.markdown("""
<style>
.stApp { background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%); }
</style>
""", unsafe_allow_html=True)

story_name = st.selectbox("🌙 कहानी चुनो:", list(BEDTIME.keys()))
story = BEDTIME[story_name]

if st.button("🌙 Read & Earn ⭐ (+5 Stars)"):
    st.session_state.total_stars += 5
    st.session_state.stories_read += 1
    st.session_state.activity_log.append(f"🌙 Bedtime: {story_name}")
    st.success("🎉 +5 Stars! Sweet dreams! 🌙")

st.markdown("---")
for i, (hindi, english) in enumerate(story["lines"]):
    with st.expander(f"🌟 Line {i+1}: {hindi}", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"🇮🇳 **हिंदी:** {hindi}")
        with col2:
            st.markdown(f"🇬🇧 **English:** *{english}*")

st.markdown(f"\n### 💡 Moral / सीख\n> ✨ **{story['moral']}**")
st.markdown("\n---\n*🌙 Good Night! शुभ रात्रि! Sweet Dreams! 💤*")
