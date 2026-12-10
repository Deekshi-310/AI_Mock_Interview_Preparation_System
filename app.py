
import streamlit as st
import sqlite3
import random
from datetime import datetime

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Mock Interview",
    page_icon="🎯",
    layout="wide"
)

# =====================================
# DATABASE
# =====================================

def create_database():
    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            subject TEXT,
            difficulty TEXT,
            question TEXT,
            answer TEXT,
            score INTEGER,
            feedback TEXT,
            date TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_result(name, subject, difficulty,
                question, answer, score, feedback):

    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO interview_results
        (name, subject, difficulty, question,
         answer, score, feedback, date)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name, subject, difficulty,
        question, answer, score, feedback,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect("interview.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, subject, difficulty,
               question, score, feedback, date
        FROM interview_results
        ORDER BY id DESC
    """)

    data = cursor.fetchall()
    conn.close()

    return data


create_database()

# =====================================
# QUESTION BANK
# =====================================

questions = {
    "Python": {
        "Beginner": [
            "What is Python?",
            "What are variables in Python?",
            "What is a list in Python?",
            "What is a tuple?",
            "What is a function in Python?",
            "What is a dictionary in Python?"
        ],
        "Intermediate": [
            "Explain object-oriented programming in Python.",
            "What is the difference between == and is?",
            "Explain exception handling in Python.",
            "What is list comprehension?",
            "What is inheritance in Python?",
            "What is the difference between a list and a tuple?"
        ],
        "Advanced": [
            "Explain decorators in Python.",
            "What are generators in Python?",
            "Explain multithreading in Python.",
            "What is a lambda function?",
            "Explain Python memory management.",
            "What are Python iterators?"
        ]
    },

    "SQL": {
        "Beginner": [
            "What is SQL?",
            "What is a primary key?",
            "What is a foreign key?",
            "What is the SELECT statement?",
            "What is the WHERE clause?",
            "What is the difference between DELETE and DROP?"
        ],
        "Intermediate": [
            "What is a JOIN?",
            "Explain GROUP BY and HAVING.",
            "What is a subquery?",
            "What is the difference between INNER JOIN and LEFT JOIN?",
            "What is aggregate function?",
            "What is the ORDER BY clause?"
        ],
        "Advanced": [
            "What are window functions?",
            "Explain database indexing.",
            "What is query optimization?",
            "What is a stored procedure?",
            "What is a database trigger?",
            "Explain Common Table Expressions."
        ]
    },

    "DBMS": {
        "Beginner": [
            "What is DBMS?",
            "What is a database?",
            "What is a foreign key?",
            "What is a primary key?",
            "What is a table?",
            "What is a record in DBMS?"
        ],
        "Intermediate": [
            "Explain normalization.",
            "What are ACID properties?",
            "What is the difference between primary key and candidate key?",
            "What is a JOIN?",
            "What is a functional dependency?",
            "What is the difference between DBMS and RDBMS?"
        ],
        "Advanced": [
            "Explain database transactions.",
            "What is deadlock in DBMS?",
            "Explain concurrency control.",
            "What is serializability?",
            "Explain database recovery.",
            "What is indexing in DBMS?"
        ]
    },

    "Java": {
        "Beginner": [
            "What is Java?",
            "What is a class?",
            "What is an object?",
            "What is a variable in Java?",
            "What is a constructor?",
            "What is a method in Java?"
        ],
        "Intermediate": [
            "Explain inheritance in Java.",
            "What is method overloading?",
            "Explain exception handling.",
            "What is polymorphism?",
            "What is encapsulation?",
            "What is an interface in Java?"
        ],
        "Advanced": [
            "What is multithreading in Java?",
            "Explain the Java Collections Framework.",
            "What is synchronization in Java?",
            "What is abstraction?",
            "What is garbage collection?",
            "Explain the JVM architecture."
        ]
    }
}

# =====================================
# EXPECTED KEYWORDS
# =====================================

keywords = {
    "What is Python?":
        ["programming", "language", "interpreted"],

    "What are variables in Python?":
        ["variable", "value", "store"],

    "What is a list in Python?":
        ["ordered", "mutable", "elements"],

    "What is a tuple?":
        ["ordered", "immutable", "elements"],

    "What is a function in Python?":
        ["function", "reusable", "code"],

    "What is a dictionary in Python?":
        ["key", "value", "pairs"],

    "What is SQL?":
        ["structured", "query", "database"],

    "What is a primary key?":
        ["unique", "identify", "record"],

    "What is a foreign key?":
        ["table", "reference", "primary key"],

    "What is the SELECT statement?":
        ["retrieve", "data", "table"],

    "What is the WHERE clause?":
        ["condition", "filter", "records"],

    "What is DBMS?":
        ["database", "management", "system"],

    "What is a database?":
        ["organized", "data", "collection"],

    "What is a table?":
        ["rows", "columns", "data"],

    "What is a record in DBMS?":
        ["row", "fields", "data"],

    "Explain normalization.":
        ["redundancy", "anomalies", "tables"],

    "What are ACID properties?":
        ["atomicity", "consistency", "isolation", "durability"],

    "What is a class?":
        ["blueprint", "object", "properties"],

    "What is an object?":
        ["instance", "class", "attributes"],

    "What is Java?":
        ["programming", "object-oriented", "platform"],

    "What is a variable in Java?":
        ["value", "data", "type"],

    "What is a constructor?":
        ["class", "initialize", "object"],

    "What is a JOIN?":
        ["tables", "combine", "related"],

    "Explain GROUP BY and HAVING.":
        ["group", "aggregate", "filter"],

    "What is a subquery?":
        ["query", "inside", "query"],

    "Explain inheritance in Java.":
        ["class", "parent", "child"],

    "What is method overloading?":
        ["same", "method", "parameters"],

    "Explain exception handling.":
        ["try", "catch", "exception"],

    "What is polymorphism?":
        ["many", "forms", "method"],

    "What is encapsulation?":
        ["data", "hiding", "class"],

    "What is an interface in Java?":
        ["methods", "implementation", "class"],

    "Explain object-oriented programming in Python.":
        ["class", "object", "inheritance", "polymorphism"],

    "What is the difference between == and is?":
        ["value", "identity", "objects"],

    "What is list comprehension?":
        ["list", "expression", "iteration"],

    "What are generators in Python?":
        ["yield", "iterator", "memory"],

    "What is a lambda function?":
        ["anonymous", "function", "expression"],

    "What are window functions?":
        ["rows", "partition", "over"],

    "Explain database indexing.":
        ["index", "search", "retrieval"],

    "What is query optimization?":
        ["query", "performance", "execution"],

    "Explain database transactions.":
        ["transaction", "commit", "rollback"],

    "What is deadlock in DBMS?":
        ["resources", "waiting", "processes"],

    "Explain concurrency control.":
        ["transactions", "simultaneous", "consistency"],

    "What is multithreading in Java?":
        ["threads", "concurrent", "execution"],

    "Explain the Java Collections Framework.":
        ["collection", "list", "set", "map"]
}

# =====================================
# ANSWER EVALUATION
# =====================================

def evaluate_answer(question, answer):

    expected = keywords.get(question, [])

    answer_words = answer.lower()

    if expected:

        matched = [
            word for word in expected
            if word.lower() in answer_words
        ]

        missing = [
            word for word in expected
            if word.lower() not in answer_words
        ]

        score = round(
            len(matched) / len(expected) * 10
        )

    else:

        word_count = len(answer.split())
        score = min(10, word_count // 5)
        missing = []

    if score >= 8:
        feedback = "Excellent! Strong answer."

    elif score >= 5:
        feedback = "Good attempt. Improve technical details."

    else:
        feedback = "Needs improvement. Revise the topic."

    return score, feedback, missing


# =====================================
# SESSION STATE
# =====================================

if "started" not in st.session_state:
    st.session_state.started = False

if "finished" not in st.session_state:
    st.session_state.finished = False

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose Page",
    ["Home", "Interview History", "About Project"]
)

# =====================================
# HOME PAGE
# =====================================

st.title("AI Mock Interview Preparation System")

st.write(
    "Practice technical interviews and improve "
    "your placement preparation."
)

st.divider()

if page == "Home":

    if not st.session_state.started and not st.session_state.finished:

        st.header("Start Your Interview")

        name = st.text_input("Enter your name")

        subject = st.selectbox(
            "Select Subject",
            ["Python", "SQL", "DBMS", "Java"]
        )

        difficulty = st.selectbox(
            "Select Difficulty",
            ["Beginner", "Intermediate", "Advanced"]
        )

        if st.button("Start Interview"):

            if name.strip():

                st.session_state.name = name
                st.session_state.subject = subject
                st.session_state.difficulty = difficulty

                selected_questions = random.sample(
                    questions[subject][difficulty], 5
                )

                st.session_state.interview_questions = selected_questions
                st.session_state.current = 0
                st.session_state.scores = []
                st.session_state.answers = []
                st.session_state.feedbacks = []

                st.session_state.started = True

                st.rerun()

            else:
                st.warning("Please enter your name.")

    # ---------------------------------
    # INTERVIEW QUESTIONS
    # ---------------------------------

    if st.session_state.started:

        current = st.session_state.current

        total = len(st.session_state.interview_questions)

        st.header("Technical Interview")

        st.write(
            f"Candidate: {st.session_state.name}"
        )

        st.write(
            f"Subject: {st.session_state.subject}"
        )

        st.progress((current + 1) / total)

        st.caption(f"Question {current + 1} of {total}")

        question = st.session_state.interview_questions[current]

        st.subheader(question)

        answer = st.text_area(
            "Type your answer",
            key=f"answer_{current}"
        )

        if st.button("Submit Answer", key=f"submit_{current}"):

            if answer.strip():

                score, feedback, missing = evaluate_answer(
                    question, answer
                )

                st.session_state.scores.append(score)
                st.session_state.answers.append(answer)
                st.session_state.feedbacks.append(
                    (feedback, missing)
                )

                save_result(
                    st.session_state.name,
                    st.session_state.subject,
                    st.session_state.difficulty,
                    question,
                    answer,
                    score,
                    feedback
                )

                if current + 1 < total:

                    st.session_state.current += 1

                    st.rerun()

                else:

                    st.session_state.started = False
                    st.session_state.finished = True

                    st.rerun()

            else:
                st.warning("Please enter your answer.")

# =====================================
# FINAL REPORT
# =====================================

    if st.session_state.finished:

        st.header("Interview Completed!")

        total_score = sum(st.session_state.scores)

        maximum_score = 50

        percentage = (total_score / maximum_score) * 100

        st.metric(
            "Final Score",
            f"{total_score}/{maximum_score}"
        )

        st.metric(
            "Performance Percentage",
            f"{percentage:.1f}%"
        )

        st.subheader("Performance Feedback")

        if percentage >= 80:
            st.success("Excellent performance!")

        elif percentage >= 60:
            st.info("Good performance. Keep practising.")

        elif percentage >= 40:
            st.warning("Average performance. More practice needed.")

        else:
            st.error("Needs improvement. Revise the fundamentals.")

        st.subheader("Question-wise Results")

        for i, question in enumerate(
            st.session_state.interview_questions
        ):

            st.write(f"Question {i + 1}: {question}")

            st.write(
                f"Score: {st.session_state.scores[i]}/10"
            )

            st.write(
                f"Your answer: {st.session_state.answers[i]}"
            )

            feedback, missing = st.session_state.feedbacks[i]

            st.write(f"Feedback: {feedback}")

            if missing:
                st.write("Missing concepts:", ", ".join(missing))

            st.divider()

        if st.button("Start New Interview"):

            st.session_state.finished = False

            st.rerun()

# =====================================
# INTERVIEW HISTORY
# =====================================

elif page == "Interview History":

    st.header("Interview History")

    history = get_history()

    if history:

        for item in history:

            name, subject, difficulty, question, score, feedback, date = item

            with st.expander(
                f"{name} | {subject} | Score: {score}/10"
            ):

                st.write("Difficulty:", difficulty)
                st.write("Question:", question)
                st.write("Score:", score, "/10")
                st.write("Feedback:", feedback)
                st.write("Date:", date)

    else:

        st.info("No interview history available.")

# =====================================
# ABOUT PROJECT
# =====================================

elif page == "About Project":

    st.header("About the Project")

    st.write("""
    AI Mock Interview Preparation System helps
    students practise technical interview questions.

    Features:

    1. Subject-based interview preparation.
    2. Three difficulty levels.
    3. Random question selection.
    4. Automated answer evaluation.
    5. Five-question interview sessions.
    6. Final performance report.
    7. SQLite interview history.

    Technologies:

    Python, Streamlit and SQLite.
    """)

    st.info(
        "The current evaluation engine uses "
        "rule-based keyword matching."
    )

st.divider()

st.caption("AI Mock Interview Preparation System")
