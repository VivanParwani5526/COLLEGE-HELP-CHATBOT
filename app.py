from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Training questions
questions = [
    "What is today's timetable",
    "Show my class schedule",
    "When is the DBMS exam",
    "Tell me the exam date",
    "When is assignment submission",
    "Who teaches DBMS",
    "Who is the faculty for computer networks",
    "What college events are coming"
]

# Bot answers
answers = [
    "Today's timetable: DBMS at 9 AM, Operating Systems at 11 AM, Networks at 2 PM.",
    "Today's timetable: DBMS at 9 AM, Operating Systems at 11 AM, Networks at 2 PM.",
    "The DBMS exam is scheduled for 25 March.",
    "The next exam is DBMS on 25 March.",
    "The DBMS assignment deadline is 20 March.",
    "DBMS is taught by Prof. Sharma.",
    "Computer Networks is taught by Prof. Mehta.",
    "The next college event is the Tech Fest on 5 April."
]

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(questions)

def get_response(user_input):
    user_vec = vectorizer.transform([user_input])
    similarity = cosine_similarity(user_vec, X)
    index = similarity.argmax()
    score = similarity[0][index]

    if score < 0.3:
        return "Sorry, I couldn't understand that. Please ask about exams, timetable, assignments, or faculty."

    return answers[index]

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_message = request.form["msg"]
    response = get_response(user_message)
    return response

if __name__ == "__main__":
    app.run(debug=True)