import streamlit as st
import google.generativeai as genai
import json
from gtts import gTTS
import os

st.set_page_config(page_title="Magic Stories", page_icon="✨", layout="centered")

# --- Initialize Gemini ---
# Ensure you have your API key in .streamlit/secrets.toml
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Use the Gemini 1.5 Flash model for fast, cheap, and structured JSON generation
# Updated line with the current model
model = genai.GenerativeModel('gemini-2.5-flash', generation_config={"response_mime_type": "application/json"})

# --- Session state init ---
for key in ["total_stars", "stories_read", "activity_log", "quizzes_passed"]:
    if key not in st.session_state:
        st.session_state[key] = 0 if key != "activity_log" else []

st.title("✨ Magic Story Generator — जादुई कहानियाँ")
st.caption("Create infinite, personalized stories powered by AI! 🤖")

# --- User Inputs ---
theme = st.selectbox("🎭 Choose a Theme / कहानी का विषय:", 
                     ["Space Adventure (अंतरिक्ष)", "Magical Forest (जादुई जंगल)", "Talking Animals (बोलने वाले जानवर)", "Superheroes (सुपरहीरो)", "Underwater World (पानी के नीचे की दुनिया)"])

character_name = st.text_input("👧 Main Character's Name:", value="Nitya")

# --- Helper Function to Clean JSON ---
def generate_story(theme, name):
    prompt = f"""
    Write a short bedtime story for a kid. The main character is named {name}. The theme is {theme}.
    The output MUST be a valid JSON object with the exact following structure:
    {{
        "title_hindi": "...",
        "title_english": "...",
        "lines": [
            {{"hindi": "Line 1 in Hindi", "english": "Line 1 in English"}},
            {{"hindi": "Line 2 in Hindi", "english": "Line 2 in English"}}
        ],
        "moral": "Moral of the story in Hindi / English",
        "quiz": [
            {{
                "question": "Question in Hindi / English",
                "options": ["Option 1", "Option 2", "Option 3", "Option 4"],
                "answer_index": 0
            }}
        ]
    }}
    Make the story 6-8 lines long. Ensure the Hindi is simple and natural. Make the quiz have 2 questions.
    """
    response = model.generate_content(prompt)
    return json.loads(response.text)

# --- Generate Button ---
if st.button("🪄 Generate Magic Story! / नई कहानी बनाओ"):
    with st.spinner("Weaving magic... जादू हो रहा है... ✨"):
        try:
            st.session_state.current_magic_story = generate_story(theme, character_name)
            
            # --- Generate Audio ---
            # Combine all Hindi lines for the audio track
            english_text = " ".join([line["english"] for line in st.session_state.current_magic_story["lines"]])
            tts = gTTS(text=english_text, lang='en')
            tts.save("story_audio.mp3")
            
        except Exception as e:
            st.error(f"Oops! Something went wrong: {e}")

st.markdown("---")

# --- Display Story ---
if "current_magic_story" in st.session_state:
    story = st.session_state.current_magic_story
    
    st.markdown(f"### {story['title_hindi']} — {story['title_english']}")
    
    # Play Audio
    if os.path.exists("story_audio.mp3"):
        st.audio("story_audio.mp3", format="audio/mp3")
        st.caption("🎧 Listen to the story in Hindi!")

    if st.button("📖 Mark as Read & Earn ⭐ (+5 Stars)", key="read_btn"):
        st.session_state.total_stars += 5
        st.session_state.stories_read += 1
        st.session_state.activity_log.append(f"✨ Magic Story: {story['title_english']}")
        st.success("🎉 +5 Stars earned! शाबाश!")

    # Display Lines
    for i, line in enumerate(story["lines"]):
        with st.expander(f"**Line {i+1}:** {line['hindi'][:30]}...", expanded=True):
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"🇮🇳 **हिंदी:** {line['hindi']}")
            with col2:
                st.markdown(f"🇬🇧 **English:** *{line['english']}*")

    st.markdown(f"\n### 💡 Moral / सीख\n> **{story['moral']}**")
    
    st.markdown("---")
    st.markdown("### 📝 Dynamic Quiz Time!")
    
    score = 0
    for qi, q_data in enumerate(story["quiz"]):
        st.markdown(f"**Q{qi+1}: {q_data['question']}**")
        ans = st.radio("", q_data["options"], key=f"magic_q_{qi}", index=None, label_visibility="collapsed")
        if ans is not None:
            if q_data["options"].index(ans) == q_data["answer_index"]:
                st.success("🎉 Correct! +3 Stars")
                score += 1
            else:
                st.error(f"❌ Correct: {q_data['options'][q_data['answer_index']]}")

    if st.button("✅ Submit Magic Quiz"):
        earned = score * 3
        st.session_state.total_stars += earned
        st.session_state.quizzes_passed += 1
        st.session_state.activity_log.append(f"✅ Magic Quiz: {score}/{len(story['quiz'])}")
        st.balloons()
        st.success(f"🏆 {score}/{len(story['quiz'])} — +{earned} Stars!")
