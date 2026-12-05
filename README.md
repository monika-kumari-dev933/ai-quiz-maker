# 🧠 AI Quiz Maker

Type any topic, get a quiz made by AI, and find out exactly which subtopics you need to revise.

**Live demo:** [https://monika-kumari-dev933-ai-quiz-maker-app-w1lrr2.streamlit.app/]

**UnoRouter username:** [monika-kumari-dev933]

## The problem
Students often don't know *what* to study next. Most quiz tools give a score but not a plan.

## What it does
- Makes a beginner-friendly multiple choice quiz on any topic you type
- Shows an instant explanation after each answer
- Gives your final score
- Lists your **weak subtopics** at the end, so you know what to revise

## How it uses UnoRouter
- All quiz questions are made through the UnoRouter API (one request per quiz, so it stays fast).
- It uses several models (`deepseek-v4-flash:free` and `glm-5.2:free`) and automatically switches to the next one if a model is busy or down, so the quiz keeps working.

## How to use it
1. Open the live demo.
2. Type a topic, for example "Python loops".
3. Choose how many questions you want and click **Start quiz**.
4. Answer the questions, then check "Topics to revise" at the end.

## Run it yourself
1. Install the tools: `pip install -r requirements.txt`
2. Set your key: `UNOROUTER_API_KEY` (as an environment variable or in `.streamlit/secrets.toml`)
3. Start it: `python -m streamlit run app.py`

## Built with
Python, Streamlit, UnoRouter API

Made by Monika Kumari for the Build Anything Hackathon.
