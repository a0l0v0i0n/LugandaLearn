import streamlit as st

app_name = "LearnLuganda"
language = "Luganda"

st.title(f"{app_name} Language Application")
st.subheader("Learning one word at a time.")

st.divider()

st.subheader("About")
st.text(f"{app_name} is a language learning application. "
        f"{language} is the language of the Buganda tribe of Uganda "
        "that over 10 million individuals speak. With this application,"
        " there exists practice, grammar lessons, and adaptive feedback "
        "which allows one to review their mistakes and build on crucial "
        "skills. ")
st.markdown("**Start learning today!**")

username = ""
lesson_started = False 

if "username" not in st.session_state:
    st.session_state[username] = ""
if "lesson_started" not in st.session_state:
    st.session_state[lesson_started] = False

name = st.text_input("Enter your name.").strip()
learn_button = st.button(f"Learn {language}")
if learn_button:
    if name:
        st.session_state[lesson_started] = True
        st.session_state["username"] = name
    else:
        st.error("Please type in your name.")
        
reset_button = st.button("Reset")
if reset_button:
    st.session_state["username"] = ""
    st.session_state["lesson_started"] = False

if st.session_state["lesson_started"]:
    st.success(f"Let's start diving into {language}, {st.session_state['username']}!")


st.caption("--- UNDER DEVELOPMENT ---")