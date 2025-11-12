'''
Author

Selim Ben Haj Braiek
🎓 Master’s student in Data Science and Artificial Intelligence
📍 Budapest University of Technology and Economics (BME)

Description: This Streamlit app serves as a Language Tutor Bot that helps users practice a target language 
through interactive chat sessions. The bot adapts to the user's proficiency level and learning goals, providing 
feedback after a series of interactions.
'''



import streamlit as st
from openai import OpenAI
from streamlit_js_eval import streamlit_js_eval

# Page configuration
st.set_page_config(page_title="Language Tutor Chat", page_icon="🌍")
st.title("Language Tutor Bot")

# Session state initialization
if "setup_complete" not in st.session_state:
    st.session_state.setup_complete = False
if "user_message_count" not in st.session_state:
    st.session_state.user_message_count = 0
if "feedback_shown" not in st.session_state:
    st.session_state.feedback_shown = False
if "chat_complete" not in st.session_state:
    st.session_state.chat_complete = False
if "messages" not in st.session_state:
    st.session_state.messages = []

def complete_setup():
    st.session_state.setup_complete = True

def show_feedback():
    st.session_state.feedback_shown = True

# Setup phase
if not st.session_state.setup_complete:
    st.subheader("Learner Information")

    if "name" not in st.session_state:
        st.session_state["name"] = ""
    if "language" not in st.session_state:
        st.session_state["language"] = "English"
    if "level" not in st.session_state:
        st.session_state["level"] = "Beginner"
    if "goal" not in st.session_state:
        st.session_state["goal"] = ""

    st.session_state["name"] = st.text_input("Name", value=st.session_state["name"], placeholder="Enter your name")
    st.session_state["language"] = st.selectbox("Choose target language", ["English", "French", "Spanish", "German", "Italian"])
    st.session_state["level"] = st.radio("Your level", ["Beginner", "Intermediate", "Advanced"], index=["Beginner", "Intermediate", "Advanced"].index(st.session_state["level"]))
    st.session_state["goal"] = st.text_area("Learning goal", value=st.session_state["goal"], placeholder="e.g. improve conversation skills, grammar, or vocabulary")

    if st.button("Start Lesson", on_click=complete_setup):
        st.success("Setup complete! Let's begin your language session 🌟")

# Chat phase
if st.session_state.setup_complete and not st.session_state.feedback_shown and not st.session_state.chat_complete:
    st.info("Let's start! Speak naturally in your target language.", icon="💬")

    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

    if "openai_model" not in st.session_state:
        st.session_state["openai_model"] = "gpt-4o"

    if not st.session_state.messages:
        st.session_state.messages = [{
            "role": "system",
            "content": (f"You are a friendly language tutor helping {st.session_state['name']} "
                        f"practice {st.session_state['language']} at a {st.session_state['level']} level. "
                        f"Their goal is: {st.session_state['goal']}. Start with a greeting and ask a simple question "
                        f"in {st.session_state['language']} to start the conversation.")
        }]

    # Display chat history
    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

    if st.session_state.user_message_count < 5:
        if prompt := st.chat_input("Your reply", max_chars=800):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            if st.session_state.user_message_count < 4:
                with st.chat_message("assistant"):
                    stream = client.chat.completions.create(
                        model=st.session_state["openai_model"],
                        messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                        stream=True,
                    )
                    response = st.write_stream(stream)
                st.session_state.messages.append({"role": "assistant", "content": response})

            st.session_state.user_message_count += 1

    if st.session_state.user_message_count >= 5:
        st.session_state.chat_complete = True

# Feedback phase
if st.session_state.chat_complete and not st.session_state.feedback_shown:
    if st.button("Get Feedback", on_click=show_feedback):
        st.write("Analyzing your conversation...")

if st.session_state.feedback_shown:
    st.subheader("Lesson Feedback")

    conversation_history = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages])

    feedback_client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    feedback_completion = feedback_client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": """You are a language tutor giving feedback.
            Give a score from 1 to 10 for fluency and accuracy.
            Follow this format:
            Overall Score: //
            Feedback: // constructive suggestions in a few sentences. Do not continue the conversation."""},
            {"role": "user", "content": f"Here is the learner's session: {conversation_history}"}
        ]
    )

    st.write(feedback_completion.choices[0].message.content)

    if st.button("Restart Session", type="primary"):
        streamlit_js_eval(js_expressions="parent.window.location.reload()")
