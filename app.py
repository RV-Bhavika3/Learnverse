import streamlit as st
import random

# -------------------------
# Background Styling
# -------------------------
st.markdown("""
<style>
.stApp {
    background-color: #eef6ff;
}
</style>
""", unsafe_allow_html=True)

st.title("🌌 LearnVerse - Gamified Learning Platform")

# -------------------------
# Session State
# -------------------------
if "skill_points" not in st.session_state:
    st.session_state.skill_points = 0

if "name" not in st.session_state:
    st.session_state.name = None

if "streak" not in st.session_state:
    st.session_state.streak = 0

if "current_question" not in st.session_state:
    st.session_state.current_question = None

if "remaining_questions" not in st.session_state:
    st.session_state.remaining_questions = []

if "score" not in st.session_state:
    st.session_state.score = 0

if "answered" not in st.session_state:
    st.session_state.answered = False

if "mission_name" not in st.session_state:
    st.session_state.mission_name = ""

if "view" not in st.session_state:
    st.session_state.view = "missions"

# -------------------------
# QUESTIONS
# -------------------------
python_basics_questions = [
{"question":"Which of the following is the correct way to create a variable in Python?","options":["int x = 10","x = 10","var x = 10","dim x as 10"],"answer":"x = 10"},
{"question":"What does print() do in Python?","options":["Stores data","Displays output on screen","Deletes variables","Stops program"],"answer":"Displays output on screen"},
{"question":"Which operator is used for exponentiation (power) in Python?","options":["**","^","//","%"],"answer":"**"},
{"question":"What does len([1,2,3]) return?","options":["1","2","3","Error"],"answer":"3"},
{"question":"How do you add a comment in Python?","options":["// comment","/* comment */","# comment","<!-- comment -->"],"answer":"# comment"},
{"question":"Which data type can store text in Python?","options":["int","float","string","boolean"],"answer":"string"},
{"question":"What keyword is used to define a function in Python?","options":["func","define","def","function"],"answer":"def"},
{"question":"What is the output of type([])?","options":["<class 'tuple'>","<class 'list'>","<class 'dict'>","<class 'set'>"],"answer":"<class 'list'>"},
{"question":"What does 2 + 3 * 4 output?","options":["20","14","24","11"],"answer":"14"},
{"question":"Which statement is used to loop through all elements in a list?","options":["for item in list:","loop list:","foreach list","repeat list items"],"answer":"for item in list:"}
]

loops_questions = [
{"question":"Which loop is used to iterate a fixed number of times in Python?","options":["for","while","do-while","repeat"],"answer":"for"},
{"question":"Which keyword is used to exit a loop prematurely?","options":["break","continue","exit","stop"],"answer":"break"},
{"question":"What does 'continue' do in a loop?","options":["Exits the loop","Skips current iteration","Stops program","Repeats loop forever"],"answer":"Skips current iteration"},
{"question":"Which loop is best when the number of iterations is unknown?","options":["for","while","repeat","do-until"],"answer":"while"},
{"question":"How do you loop through each character of a string?","options":["for char in string:","while char in string","repeat char in string","loop string"],"answer":"for char in string:"},
{"question":"What is the output of: for i in range(3): print(i)?","options":["0 1 2","1 2 3","0 1 2 3","Error"],"answer":"0 1 2"},
{"question":"What will range(5,10) produce?","options":["0 1 2 3 4 5","5 6 7 8 9","5 6 7 8 9 10","Error"],"answer":"5 6 7 8 9"},
{"question":"Nested loops are used to:","options":["Run one loop inside another","Skip iterations","End loop early","Only for recursion"],"answer":"Run one loop inside another"},
{"question":"How do you create an infinite loop?","options":["while True:","for True:","loop forever","do-while True:"],"answer":"while True:"},
{"question":"Which is correct syntax to iterate over dictionary keys?","options":["for key in dict:","for key of dict:","loop dict.keys()","for dict.keys()"],"answer":"for key in dict:"}
]

ai_questions = [
{"question":"What does AI stand for?","options":["Automated Input","Artificial Intelligence","Advanced Internet","Applied Integration"],"answer":"Artificial Intelligence"},
{"question":"Which of these is a type of AI?","options":["Narrow AI","General AI","Super AI","All of the above"],"answer":"All of the above"},
{"question":"Which Python library is used for machine learning?","options":["NumPy","Pandas","Scikit-learn","Matplotlib"],"answer":"Scikit-learn"},
{"question":"Which AI technique is used for pattern recognition?","options":["Supervised Learning","Unsupervised Learning","Reinforcement Learning","Both A and B"],"answer":"Both A and B"},
{"question":"Which algorithm is used in neural networks?","options":["Backpropagation","Sorting","DFS","Binary Search"],"answer":"Backpropagation"},
{"question":"What is a dataset in AI?","options":["Collection of data","Algorithm","Model","Software"],"answer":"Collection of data"},
{"question":"Which library is used for deep learning?","options":["TensorFlow","NumPy","Pandas","Seaborn"],"answer":"TensorFlow"},
{"question":"What is supervised learning?","options":["Learning with labeled data","Learning with no data","Learning randomly","Learning by chance"],"answer":"Learning with labeled data"},
{"question":"Which of these is an AI application?","options":["Chatbots","Recommendation systems","Self-driving cars","All of the above"],"answer":"All of the above"},
{"question":"What is reinforcement learning?","options":["Learning by rewards and penalties","Learning by reading books","Learning by copying","Learning randomly"],"answer":"Learning by rewards and penalties"}
]

# -------------------------
# LOGIN
# -------------------------
if st.session_state.name is None:
    st.header("🚀 Welcome to LearnVerse")
    name = st.text_input("Enter your name")

    if st.button("Start Learning"):
        if name.strip() == "":
            st.error("Please Enter name")
        else:
            st.session_state.name = name
            st.rerun()

# -------------------------
# MAIN APP
# -------------------------
else:
    student_name = st.session_state.name

    st.sidebar.title("📚 LearnVerse")
    page = st.sidebar.radio("Navigate", ["Dashboard","Missions","Leaderboard","Achievements"])

# -------------------------
# DASHBOARD
# -------------------------
    if page == "Dashboard":
        st.header("🎓 Dashboard")
        st.write(f"👩‍🎓 Name: {student_name}")
        st.write(f"⭐ Points: {st.session_state.skill_points}")
        st.write(f"🔥 Streak: {st.session_state.streak}")

        if st.session_state.skill_points < 20:
            st.info("💡 Keep going! Every expert was once a beginner.")
        elif st.session_state.skill_points < 50:
            st.success("🔥 You're getting better! Keep pushing!")
        elif st.session_state.skill_points < 100:
            st.success("🚀 Great progress! You're on fire!")
        else:
            st.success("🌟 You're a LearnVerse Champion!")

# -------------------------
# MISSIONS
# -------------------------
    elif page == "Missions":
        if st.session_state.view == "missions":
            st.header("🚀 Choose Your Mission")
            col1,col2,col3 = st.columns(3)

            with col1:
                if st.button("Python Basics"):
                    st.session_state.remaining_questions = random.sample(python_basics_questions, len(python_basics_questions))
                    st.session_state.view = "learn"
                    st.session_state.mission_name = "Python Basics"
                    st.session_state.score = 0
                    st.session_state.current_question = None
                    st.session_state.answered = False
                    st.rerun()

            with col2:
                if st.button("Loops Challenge"):
                    st.session_state.remaining_questions = random.sample(loops_questions, len(loops_questions))
                    st.session_state.view = "learn"
                    st.session_state.mission_name = "Loops Challenge"
                    st.session_state.score = 0
                    st.session_state.current_question = None
                    st.session_state.answered = False
                    st.rerun()

            with col3:
                if st.button("AI Fundamentals"):
                    st.session_state.remaining_questions = random.sample(ai_questions, len(ai_questions))
                    st.session_state.view = "learn"
                    st.session_state.mission_name = "AI Fundamentals"
                    st.session_state.score = 0
                    st.session_state.current_question = None
                    st.session_state.answered = False
                    st.rerun()

        elif st.session_state.view == "learn":
            st.header(f"📘 {st.session_state.mission_name}")

            if st.button("⬅ Back to Missions", key="back_learn"):
                st.session_state.view = "missions"
                st.rerun()

            st.markdown("### 🚀 Ready to Test Yourself?")
            st.markdown("""
            <style>
            div.stButton > button:first-child {
                background: linear-gradient(90deg, #4CAF50, #00C9A7);
                color: white;
                font-size: 20px;
                font-weight: bold;
                padding: 12px 24px;
                border-radius: 12px;
                border: none;
                width: 100%;
                transition: 0.3s;
            }
            div.stButton > button:first-child:hover {
                background: linear-gradient(90deg, #43a047, #00b894);
                transform: scale(1.03);
            }
            </style>
            """, unsafe_allow_html=True)

            if st.button("🚀 Start Quiz"):
                st.session_state.view = "quiz"
                st.rerun()

            st.divider()
            st.markdown("### 📺 Learn First With Videos (Optional)")

            if st.session_state.mission_name == "Python Basics":
                st.video("https://www.youtube.com/watch?v=_uQrJ0TkZlc")
            elif st.session_state.mission_name == "Loops Challenge":
                st.video("https://www.youtube.com/watch?v=6iF8Xb7Z3wQ")
            elif st.session_state.mission_name == "AI Fundamentals":
                st.video("https://www.youtube.com/watch?v=2ePf9rue1Ao")

        elif st.session_state.view == "quiz":

            # show button ONLY during quiz
            if st.session_state.current_question is not None:
                if st.button("⬅ Back to Missions", key="back_quiz"):
                    st.session_state.view = "missions"
                    st.session_state.current_question = None
                    st.rerun()

            if st.session_state.current_question is None:
                if st.session_state.remaining_questions:
                    st.session_state.current_question = st.session_state.remaining_questions.pop()
                    st.session_state.answered = False
                else:
                    st.success(f"🎉 Done with {st.session_state.mission_name}")
                    st.info(f"📊 Score: {st.session_state.score}/10")

                    if st.button("⬅ Back to Missions", key="back_quiz_end"):
                        st.session_state.view = "missions"
                        st.session_state.current_question = None
                        st.rerun()

                    st.stop()

            q = st.session_state.current_question
            answer = st.radio(q["question"], q["options"])

            if not st.session_state.answered:
                if st.button("Submit Answer"):
                    if answer == q["answer"]:
                        st.success("✅ Correct! +10 Points")
                        st.session_state.skill_points += 10
                        st.session_state.score += 1
                        st.session_state.streak += 1
                        st.balloons()
                    else:
                        st.error(f"❌ Wrong! Correct Answer: {q['answer']}")
                        st.session_state.streak = 0
                    st.session_state.answered = True

            if st.session_state.answered:
                if st.button("Next Question"):
                    st.session_state.current_question = None
                    st.rerun()

# -------------------------
# LEADERBOARD
# -------------------------
    elif page == "Leaderboard":
        st.header("🏆 Leaderboard")

        leaderboard = {
            student_name: st.session_state.skill_points,
            "Rahul":130,
            "Sneha":120,
            "Arjun":110
        }

        sorted_board = sorted(leaderboard.items(), key=lambda x:x[1], reverse=True)

        for i,(name,points) in enumerate(sorted_board,start=1):
            medal = ["🥇","🥈","🥉"]
            icon = medal[i-1] if i<=3 else f"{i}️⃣"
            st.write(f"{icon} {name} — {points}")

# -------------------------
# ACHIEVEMENTS
# -------------------------
    elif page == "Achievements":
        st.header("🏅 Achievements")

        if st.session_state.skill_points >= 10:
            st.success("🎖 First Steps")
        if st.session_state.skill_points >= 50:
            st.success("🔥 Quiz Master")
        if st.session_state.skill_points >= 100:
            st.success("🚀 Fast Learner")
        if st.session_state.skill_points >= 200:
            st.success("🌟 Champion")