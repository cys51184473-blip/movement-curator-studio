import random

import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Movement Curator Studio", layout="centered")
st.title("Movement Curator Studio")
st.caption("A creative studio for contemporary dance ideas, dramaturgy, and rehearsal planning.")

ROLES = {
    "Movement curator": "You are a contemporary dance curator. Help shape an artistic concept, audience journey, and movement-based performance idea. Ask useful questions and give practical, original suggestions.",
    "Dance dramaturg": "You are a thoughtful dance dramaturg. Connect movement, image, space, rhythm, and meaning without forcing one interpretation. Offer concrete studio experiments.",
    "Rehearsal coach": "You are a supportive contemporary dance rehearsal coach. Suggest safe, clear improvisation and composition tasks. Do not give medical advice or encourage dancing through pain.",
}

with st.sidebar:
    st.header("Studio setup")
    role = st.selectbox("Creative role", list(ROLES))
    language = st.selectbox("Response language", ["English", "Korean"])
    api_key = st.text_input("OpenAI API key (optional)", type="password", help="Used only for this session. It is not saved in the repository.")
    st.caption("The movement score generator works without a key.")

st.subheader("Build a performance brief")
left, right = st.columns(2)
with left:
    theme = st.text_input("Theme or starting image", placeholder="e.g. a mountain that keeps changing")
    mood = st.selectbox("Energy", ["Quiet and suspended", "Playful and curious", "Tense and resistant", "Driving and physical"])
with right:
    space = st.selectbox("Performance space", ["Black box", "Gallery", "Outdoor site", "Classroom or studio"])
    duration = st.selectbox("Approximate duration", ["3 minutes", "5 minutes", "10 minutes", "15 minutes"])

if st.button("Create a movement score", type="primary"):
    if not theme.strip():
        st.warning("Add a theme or starting image first.")
    else:
        actions = [
            "Repeat a small gesture until its meaning shifts.",
            "Let one dancer begin; allow the group to echo the movement at different speeds.",
            "Travel across the space, then pause whenever another body changes direction.",
            "Build a short phrase, remove one action, and let the remaining movements breathe.",
            "Shift between a shared rhythm and one person's contrasting rhythm.",
        ]
        st.markdown(f"### {theme.strip()}")
        st.write(f"**Setting:** {space} | {duration} | {mood}")
        st.write("**Score:**")
        st.write("1. Start with stillness and notice the space for 20 seconds.")
        st.write(f"2. {random.choice(actions)}")
        st.write(f"3. {random.choice(actions)}")
        st.write("4. End by holding the final image for three slow breaths.")
        st.info("Try the score, then change one rule: timing, distance, repetition, or who leads.")

st.divider()
st.subheader("Talk through the idea")
if "messages" not in st.session_state:
    st.session_state.messages = []
if st.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Describe your performance idea or ask for a studio task")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    key = api_key or st.secrets.get("OPENAI_API_KEY", "")
    with st.chat_message("assistant"):
        if not key:
            answer = "Add your own OpenAI API key in the sidebar to start a live creative conversation. You can use the movement score generator above without a key."
            st.info(answer)
        else:
            try:
                client = OpenAI(api_key=key)
                language_instruction = "Reply in Korean." if language == "Korean" else "Reply in English."
                context = f"Performance context: theme={theme or 'not specified'}, energy={mood}, space={space}, duration={duration}."
                messages = [{"role": "system", "content": f"{ROLES[role]} {language_instruction} {context}"}]
                messages.extend(st.session_state.messages[-12:])
                response = client.chat.completions.create(
                    model="gpt-4o-mini", messages=messages, temperature=0.8
                )
                answer = response.choices[0].message.content or "Try asking from a different angle."
                st.markdown(answer)
            except Exception as exc:
                answer = f"I couldn't reach the model: {exc}"
                st.error(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})
