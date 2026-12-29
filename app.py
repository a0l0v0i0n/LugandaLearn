import streamlit as st
from utils import quiz_engine as qe
from utils.data_loader import load_vocabulary
import random


app_name = "LearnLuganda"
language = "Luganda"


# Reset functions
def reset_quiz():
    for key in [
        "questions",
        "current_index",
        "score",
        "answered",
        "current_mcq",
        "current_method",
        "revealed"
    ]:
        st.session_state.pop(key, None)
def return_home():
    reset_quiz()
    st.session_state.pop("lesson_config", None)
    st.session_state["navbar"] = "Home"

def reset():
    st.session_state["name_input"] = ""
    st.session_state["username"] = ""
    st.session_state["lesson_started"] = False
    st.session_state.pop("lesson_config", None)
    reset_quiz()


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
            "This application aims to provide grammar lessons, practice "
            "exercises, and adaptive feedback to help learners review "
            "their mistakes and develop crucial language skills."
        )

    st.markdown("**Start learning today!**")

    # User information
    with st.container(border=True):
        name = st.text_input(
            "Enter your name.",
            key="name_input"
        ).strip()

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
            st.session_state["username"] = name
            st.session_state["lesson_started"] = True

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
                        [
                            "Flashcards",
                            "MCQ",
                            "Written Translation"
                        ],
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
                            key="question_count_slider"
                        )

                        # Lesson summary
                        with st.container(border=True):
                            st.subheader("Your Lesson Summary")

                            left, right = st.columns([1, 1])

                            with left:
                                st.write("**Learner**")
                                st.write("**Difficulty**")
                                st.write("**Topic**")
                                st.write("**Learning Methods**")
                                st.write("**Questions**")
                                st.write("**Translations**")

                            with right:
                                st.write(st.session_state["username"])
                                st.write(diff)
                                st.write(topic)
                                st.write(", ".join(methods))
                                st.write(question_count)
                                st.write(
                                    "Enabled" if show_translation
                                    else "Disabled"
                                )

                        # Save lesson configuration
                        practice_button = st.button("Start Practice!")

                        if practice_button:
                            reset_quiz()

                            st.session_state["lesson_config"] = {
                                "username": st.session_state["username"],
                                "difficulty": diff,
                                "topic": topic,
                                "methods": methods,
                                "question_count": question_count,
                                "translations": show_translation
                            }

                            st.success(
                                "Your lesson is ready! "
                                "Head over to the Practice tab."
                            )

    st.caption("--- UNDER DEVELOPMENT ---")


# Lessons page
elif nav == "Lessons":
    st.header("Lessons")


# Practice page
elif nav == "Practice":
    st.header("Practice")

    if "lesson_config" in st.session_state:
        config = st.session_state["lesson_config"]

        # Initialize quiz
        if "questions" not in st.session_state:
            words = load_vocabulary()

            filtered_words = qe.filter_vocabulary(
                words,
                config["difficulty"]
            )

            st.session_state["questions"] = qe.generate_questions(
                filtered_words,
                config["question_count"]
            )
            st.write("Selected difficulty:", config["difficulty"])
            st.write("Total vocabulary:", len(words))
            st.write("Filtered vocabulary:", len(filtered_words))

            st.session_state["current_index"] = 0
            st.session_state["score"] = 0
            st.session_state["answered"] = False

        # Retrieve quiz state
        questions = st.session_state["questions"]
        index = st.session_state["current_index"]

        # Check available questions
        if not questions:
            st.warning("No vocabulary available for this difficulty.")

        elif index < len(questions):
            current_entry = questions[index]

            st.subheader(f"Question {index + 1} of {len(questions)}")

            # Select learning method
            if "current_method" not in st.session_state:
                st.session_state["current_method"] = random.choice(
                    config["methods"]
                )

            method = st.session_state["current_method"]

            # Multiple-choice questions
            if method == "MCQ":

                if "current_mcq" not in st.session_state:
                    st.session_state["current_mcq"] = qe.generate_mcq(
                        current_entry,
                        questions
                    )

                mcq = st.session_state["current_mcq"]

                st.write(mcq["question"])

                user_answer = st.radio(
                    "Select your answer",
                    mcq["choices"],
                    index=None,
                    key=f"mcq_{index}"
                )

                if st.button("Submit"):

                    if st.session_state["answered"]:
                        st.warning(
                            "You have already answered this question."
                        )

                    elif not user_answer:
                        st.warning("Select an answer before continuing.")

                    else:
                        is_correct = qe.check_mcq_answer(
                            user_answer,
                            mcq["correct_answer"]
                        )

                        if is_correct:
                            st.session_state["score"] += 1
                            st.success("Correct!")

                        else:
                            st.error(
                                f"Incorrect! The answer is "
                                f"{mcq['correct_answer']}."
                            )

                        st.session_state["answered"] = True

            # Written translation questions
            elif method == "Written Translation":

                written = qe.generate_written(current_entry)

                st.write(written["question"])

                user_answer = st.text_input(
                    "Input your answer",
                    key=f"written_{index}"
                ).strip()

                if st.button("Submit"):

                    if st.session_state["answered"]:
                        st.warning(
                            "You have already answered this question."
                        )

                    elif not user_answer:
                        st.warning("Provide an answer.")

                    else:
                        is_correct = qe.check_written_answer(
                            user_answer,
                            written["accepted_answers"]
                        )

                        if is_correct:
                            st.session_state["score"] += 1
                            st.success("Correct!")

                        else:
                            st.error(
                                "Incorrect! Accepted answers: "
                                f"{', '.join(written['accepted_answers'])}"
                            )

                        st.session_state["answered"] = True

            # Flashcards
            elif method == "Flashcards":

                flashcard = qe.generate_flashcard(current_entry)

                if "revealed" not in st.session_state:
                    st.session_state["revealed"] = False

                with st.container(border=True):
                    st.subheader(flashcard["front"])

                    if not st.session_state["revealed"]:

                        if st.button("Reveal Answer"):
                            st.session_state["revealed"] = True
                            st.rerun()

                    if st.session_state["revealed"]:
                        st.divider()

                        st.write(
                            f"**Translation:** {', '.join(flashcard['back'])}"
                        )

                        st.write(
                            f"**Example:** {flashcard['example']}"
                        )

                        if config["translations"]:
                            st.write(
                                f"**English:** "
                                f"{flashcard['example_translation']}"
                            )

                        st.divider()

                        if not st.session_state["answered"]:
                            st.write("Did you know this word?")

                            left, right = st.columns(2)

                            with left:
                                knew_it = st.button(
                                    "I knew it!",
                                    width="stretch"
                                )

                            with right:
                                didnt_know = st.button(
                                    "I didn't know it",
                                    width="stretch"
                                )

                            if knew_it:
                                st.session_state["score"] += 1
                                st.session_state["answered"] = True
                                st.success("Great job!")

                            elif didnt_know:
                                st.session_state["answered"] = True
                                st.info("Keep practicing!")

            # Question progression
            if st.session_state["answered"]:

                if st.button("Next Question"):
                    st.session_state["current_index"] += 1
                    st.session_state["answered"] = False

                    st.session_state.pop("current_mcq", None)
                    st.session_state.pop("current_method", None)
                    st.session_state.pop("revealed", None)

                    st.rerun()

        # Quiz completion
        else:
            st.success("Quiz completed!")

            correct = st.session_state["score"]
            total = len(questions)
            incorrect = total - correct

            percentage = qe.calculate_score(correct, total)

            st.header("Your Results")

            with st.container(border=True):
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("Accuracy", f"{percentage:.2f}%")

                with col2:
                    st.metric("Correct", correct)

                with col3:
                    st.metric("Incorrect", incorrect)

                st.divider()

                st.progress(percentage / 100)

                st.write(
                    f"You answered **{correct} out of {total}** "
                    "questions correctly."
                )

            # Performance feedback
            if percentage == 100:
                st.success("Perfect score! Excellent work!")
                st.balloons()

            elif percentage >= 80:
                st.success("Great job! You're making excellent progress.")

            elif percentage >= 60:
                st.info("Good effort! A little more practice will help.")

            else:
                st.warning("Keep practicing! Review these words and try again.")

            # Lesson summary
            with st.expander("View Lesson Details"):
                st.write(f"**Learner:** {config['username']}")
                st.write(f"**Difficulty:** {config['difficulty']}")
                st.write(f"**Topic:** {config['topic']}")
                st.write(f"**Learning Methods:** {', '.join(config['methods'])}")
                st.write(f"**Questions Completed:** {total}")

            st.divider()

            # Restart and navigation
            left, right = st.columns(2)

            with left:
                st.button(
                    "Practice Again",
                    on_click=reset_quiz,
                    width="stretch"
                )

            with right:
                st.button(
                    "Return Home",
                    on_click=return_home,
                    width="stretch"
                )

    else:
        st.warning("Please create your lesson first.")


# Analytics page
elif nav == "Analytics":
    st.header("Analytics")


# AI Tutor page
elif nav == "AI Tutor":
    st.header("AI Tutor")