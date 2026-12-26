import streamlit as st

app_name = "LearnLuganda"
language = "Luganda"


# Reset function
def reset():
    st.session_state["name_input"] = ""
    st.session_state["username"] = ""
    st.session_state["lesson_started"] = False
    st.session_state.pop("lesson_config", None)


# Session state initialization
if "username" not in st.session_state:
    st.session_state["username"] = ""

if "lesson_started" not in st.session_state:
    st.session_state["lesson_started"] = False


# Sidebar navigation
with st.sidebar:
    st.title(app_name)

    nav = st.radio(
        "Navigation",
        ["Home", "Lessons", "Practice", "Analytics", "AI Tutor"],
        key="navbar"
    )

    st.divider()
    st.caption("Under Development pookies!")


# Homepage
if nav == "Home":
    st.title(f"{app_name} Language Application")
    st.subheader("Learning one word at a time.")

    st.divider()

    with st.expander(f"About {app_name}"):
        st.write(
            f"{app_name} is a language-learning application. "
            f"{language} is the language of the Baganda people of Uganda. "
            "This application provides grammar lessons, practice exercises, "
            "and adaptive feedback to help learners review their mistakes "
            "and develop crucial language skills."
        )

    st.markdown("**Start learning today!**")

    # User information
    with st.container(border=True):
        name = st.text_input("Enter your name.", key="name_input").strip()

        left, right = st.columns([3, 1])

        with left:
            learn_button = st.button(
                f"Learn {language}",
                width="stretch"
            )

        with right:
            st.button(
                "Reset",
                on_click=reset,
                width="stretch"
            )

    # Name validation
    if learn_button:
        if name:
            st.session_state["lesson_started"] = True
            st.session_state["username"] = name
        else:
            st.error("Please type in your name.")

    # Lesson preferences
    if st.session_state["lesson_started"]:
        st.success(
            f"Let's start diving into {language}, "
            f"{st.session_state['username']}!"
        )

        with st.container(border=True):
            st.subheader("Lesson Preferences")

            diff = st.radio(
                "Choose your difficulty:",
                ["Beginner", "Intermediate", "Advanced"],
                index=None,
                horizontal=True,
                key="difficulty"
            )

            if diff:
                st.write(f"You selected {diff} difficulty.")

                topic = st.selectbox(
                    "Select your topic",
                    [
                        "Greetings",
                        "Vocabulary",
                        "Noun Classes",
                        "Verb Conjugation",
                        "Possessives",
                        "Sentence Translation"
                    ],
                    index=None,
                    placeholder="Choose a topic",
                    key="selected_topic"
                )

                if topic:
                    st.write(f"Your {diff} lesson will cover {topic}.")

                    methods = st.multiselect(
                        "Choose your preferred learning methods",
                        ["Flashcards", "MCQ", "Written Translation", "Fill In"],
                        key="methods"
                    )
                    show_translation = st.checkbox(
                        "Show translations",
                        key="trans"
                    )

                    if show_translation:
                        st.write("Translations enabled.")                    

                    if methods:
                        st.write(f"Selected methods: {', '.join(methods)}")
                        question_count = st.slider(
                        "Question Specifications",
                        min_value=5,
                        max_value=30,
                        value=10,
                        step=5,
                        key="questions"
                        )
                        
                        with st.container(border=True):
                            st.subheader("Your Lesson Summary")
                            left, right = st.columns([1,1])
                            with left:
                                st.write("**Learner**")
                                st.write("Difficulty")
                                st.write("Topic")
                                st.write("Learning Methods")
                                st.write("Questions")
                                st.write("Translations")                                                                
                            with right:
                                st.write(st.session_state["username"])
                                st.write(diff)
                                st.write(topic)
                                st.write(" ,".join(methods))
                                st.write(question_count)
                                st.write("Enabled" if show_translation else "Disabled")
                        pratice_button = st.button("Start Practice!")
                        if pratice_button:
                            st.session_state["lesson_config"] = {
                                "username": st.session_state["username"],
                                "difficulty": diff,
                                "topic": topic,
                                "methods": methods,
                                "question_count": question_count,
                                "translations": show_translation
                            }

    st.success("Your lesson is ready! Head over to the Practice tab.")





    st.caption("--- UNDER DEVELOPMENT ---")


# Lessons page
elif nav == "Lessons":
    st.header("Lessons")


# Practice page
elif nav == "Practice":
    st.header("Practice")
    if "lesson_config" in st.session_state:
        st.write(st.session_state["lesson_config"])
    else:
        st.warning("Please create your lesson first.")


# Analytics page
elif nav == "Analytics":
    st.header("Analytics")


# AI Tutor page
elif nav == "AI Tutor":
    st.header("AI Tutor")