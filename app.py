import os
import time
import json
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="AI Quiz Maker", page_icon="🧠")

api_key = os.environ.get("UNOROUTER_API_KEY") or st.secrets["UNOROUTER_API_KEY"]
client = OpenAI(base_url="https://api.unorouter.com/v1", api_key=api_key)

models = [
    "gpt-5-mini:free"
    "llama-3.3-70b:free"
    "mistral-small-3.2:free"
    "gpt-oss-120b:free"
    "glm-4.7-flash:free"
    "deepseek-v4-flash:free",
    "glm-5.2:free",
]

def ask_ai(prompt):
    for attempt in range(2):
        for name in models:
            try:
                reply = client.chat.completions.create(
                    model=name,
                    messages=[{"role": "user", "content": prompt}],
                )
                return reply.choices[0].message.content
            except Exception as e:
                print(name, "failed:", str(e)[:50])
        time.sleep(3)
    return None


def make_quiz(topic, total):
    prompt = (
        "Create " + str(total) + " different multiple choice questions about " + topic
        + " for a beginner. Reply with ONLY a JSON list and nothing else. "
        + 'Each item must look like: {"question": "...", "options": ["...", "...", "...", "..."], '
        + '"answer": 0, "subtopic": "2 or 3 words", "explanation": "one short sentence"}. '
        + "answer is the number 0, 1, 2 or 3 of the correct option. "
        + "Do not put A, B, C, D inside the options."
    )
    for attempt in range(2):
        reply = ask_ai(prompt)
        if reply is None:
            continue
        try:
            start = reply.index("[")
            end = reply.rindex("]") + 1
            items = json.loads(reply[start:end])
            quiz = []
            for item in items:
                if len(item["options"]) == 4 and int(item["answer"]) in (0, 1, 2, 3):
                    item["answer"] = int(item["answer"])
                    quiz.append(item)
            if quiz:
                return quiz
        except Exception as e:
            print("Could not read quiz:", str(e)[:50])
    return None


letters = ["A", "B", "C", "D"]
s = st.session_state
if "stage" not in s:
    s.stage = "setup"

st.title("🧠 AI Quiz Maker")

if s.stage == "setup":
    topic = st.text_input("Which topic?", placeholder="e.g. Python loops")
    total = st.slider("How many questions?", 1, 10, 5)
    if st.button("Start quiz"):
        if topic.strip() == "":
            st.warning("Please type a topic first.")
        else:
            with st.spinner("Making your quiz... this takes a few seconds"):
                quiz = make_quiz(topic.strip(), total)
            if quiz is None:
                st.error("The AI models are busy right now. Please try again.")
            else:
                s.quiz = quiz
                s.total = len(quiz)
                s.index = 0
                s.score = 0
                s.wrong_topics = {}
                s.stage = "question"
                st.rerun()

elif s.stage == "question":
    q = s.quiz[s.index]
    st.subheader("Question " + str(s.index + 1) + " of " + str(s.total))
    st.markdown(q["question"])
    labels = [letters[i] + ") " + q["options"][i] for i in range(4)]
    choice = st.radio("Your answer", labels, index=None)
    if st.button("Submit answer"):
        if choice is None:
            st.warning("Pick an answer first.")
        else:
            picked = labels.index(choice)
            if picked == q["answer"]:
                s.score += 1
                s.message = ("ok", "Correct! 🎉")
            else:
                sub = q["subtopic"]
                s.wrong_topics[sub] = s.wrong_topics.get(sub, 0) + 1
                s.message = ("bad", "Wrong. The correct answer was " + labels[q["answer"]])
            s.stage = "feedback"
            st.rerun()

elif s.stage == "feedback":
    q = s.quiz[s.index]
    st.subheader("Question " + str(s.index + 1) + " of " + str(s.total))
    st.markdown(q["question"])
    kind, msg = s.message
    if kind == "ok":
        st.success(msg)
    else:
        st.error(msg)
    st.info("💡 " + str(q.get("explanation", "")))
    if s.index + 1 < s.total:
        label = "Next question"
    else:
        label = "See results"
    if st.button(label):
        s.index += 1
        if s.index >= s.total:
            s.stage = "done"
        else:
            s.stage = "question"
        st.rerun()

else:
    st.header("Quiz finished!")
    st.write("Your score: " + str(s.score) + " out of " + str(s.total))
    if s.wrong_topics:
        st.subheader("Topics to revise")
        for t, count in s.wrong_topics.items():
            st.write("- " + t + " (" + str(count) + " wrong)")
    else:
        st.success("Great job, no weak topics!")
    if st.button("Start a new quiz"):
        s.stage = "setup"
        st.rerun()