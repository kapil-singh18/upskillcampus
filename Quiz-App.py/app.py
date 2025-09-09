from flask import Flask, render_template, request, redirect, url_for, session
import random
import os

import os
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "UpskillQuizApp123!@#")



# Full quiz questions (10 per level)
questions = {
    "basic": [
        {"question": "What is 2 + 2?", "options": ["2", "3", "4", "5"], "answer": "4"},
        {"question": "Python is a ___ language?", "options": ["Compiled", "Interpreted", "Assembly", "Machine"], "answer": "Interpreted"},
        {"question": "What is 5 - 3?", "options": ["2", "3", "1", "4"], "answer": "2"},
        {"question": "What is 10 / 2?", "options": ["2", "5", "8", "10"], "answer": "5"},
        {"question": "Which of these is a fruit?", "options": ["Apple", "Carrot", "Potato", "Tomato"], "answer": "Apple"},
        {"question": "Which symbol is used for comments in Python?", "options": ["//", "#", "/*", "--"], "answer": "#"},
        {"question": "What color is the sky on a clear day?", "options": ["Red", "Blue", "Green", "Yellow"], "answer": "Blue"},
        {"question": "What is 7 + 3?", "options": ["10", "9", "11", "12"], "answer": "10"},
        {"question": "Python was created by?", "options": ["Guido van Rossum", "Bjarne Stroustrup", "James Gosling", "Dennis Ritchie"], "answer": "Guido van Rossum"},
        {"question": "Which is a Python data type?", "options": ["List", "Tree", "Graph", "Node"], "answer": "List"}
    ],
    "normal": [
        {"question": "What is 5 * 6?", "options": ["30", "11", "20", "25"], "answer": "30"},
        {"question": "Which of these is a mutable data type?", "options": ["Tuple", "List", "String", "Int"], "answer": "List"},
        {"question": "What is 12 / 4?", "options": ["2", "3", "4", "5"], "answer": "3"},
        {"question": "Which keyword is used for functions in Python?", "options": ["fun", "def", "function", "lambda"], "answer": "def"},
        {"question": "Which operator is for exponentiation in Python?", "options": ["^", "**", "%", "//"], "answer": "**"},
        {"question": "What does HTML stand for?", "options": ["HyperText Markup Language", "HyperText Makeup Language", "HighText Markup Language", "Hyper Transfer Markup Language"], "answer": "HyperText Markup Language"},
        {"question": "Which tag is used for a paragraph in HTML?", "options": ["<p>", "<div>", "<h1>", "<span>"], "answer": "<p>"},
        {"question": "What is 15 % 4?", "options": ["3", "4", "2", "1"], "answer": "3"},
        {"question": "Which is correct syntax for a list?", "options": ["[1,2,3]", "(1,2,3)", "{1,2,3}", "<1,2,3>"], "answer": "[1,2,3]"},
        {"question": "Which of these is not a programming language?", "options": ["Python", "HTML", "Java", "C++"], "answer": "HTML"}
    ],
    "medium": [
        {"question": "What is 2 ** 3?", "options": ["6", "8", "9", "4"], "answer": "8"},
        {"question": "What does CSS stand for?", "options": ["Cascading Style Sheets", "Computer Style Sheets", "Colorful Style Sheets", "Creative Style Sheets"], "answer": "Cascading Style Sheets"},
        {"question": "Which of these is immutable in Python?", "options": ["List", "Tuple", "Set", "Dictionary"], "answer": "Tuple"},
        {"question": "Which HTML tag is used for a table row?", "options": ["<tr>", "<td>", "<th>", "<table>"], "answer": "<tr>"},
        {"question": "What does 'len()' function do in Python?", "options": ["Returns length", "Returns type", "Converts to int", "None of these"], "answer": "Returns length"},
        {"question": "Which symbol is used for floor division in Python?", "options": ["/", "//", "%", "**"], "answer": "//"},
        {"question": "What is the output of 'bool(0)'?", "options": ["True", "False", "0", "1"], "answer": "False"},
        {"question": "Which HTML tag is for the largest heading?", "options": ["<h6>", "<h3>", "<h1>", "<h5>"], "answer": "<h1>"},
        {"question": "Which is a Python keyword?", "options": ["switch", "for", "goto", "loop"], "answer": "for"},
        {"question": "What does 'CSS' control?", "options": ["Content", "Style/Layout", "Data", "Logic"], "answer": "Style/Layout"}
    ],
    "hard": [
        {"question": "What is the output of '3 * 1 ** 3'?", "options": ["3", "1", "0", "9"], "answer": "3"},
        {"question": "Which method adds an element at the end of a list?", "options": ["add()", "append()", "insert()", "extend()"], "answer": "append()"},
        {"question": "What does 'id()' function do in Python?", "options": ["Returns type", "Returns memory address", "Returns length", "Returns class"], "answer": "Returns memory address"},
        {"question": "Which HTML element is used to define a list item?", "options": ["<li>", "<ul>", "<ol>", "<list>"], "answer": "<li>"},
        {"question": "Which is correct syntax to create a set?", "options": ["{}", "[]", "()", "set()"], "answer": "set()"},
        {"question": "What is the output of '5 // 2'?", "options": ["2", "2.5", "3", "1"], "answer": "2"},
        {"question": "Which method removes an element from a list?", "options": ["pop()", "remove()", "delete()", "del()"], "answer": "remove()"},
        {"question": "What is the data type of 'None' in Python?", "options": ["NoneType", "Null", "Void", "Boolean"], "answer": "NoneType"},
        {"question": "Which operator is used to check identity?", "options": ["==", "!=", "is", "in"], "answer": "is"},
        {"question": "Which HTML tag is used to insert an image?", "options": ["<img>", "<image>", "<pic>", "<src>"], "answer": "<img>"}
    ],
    "hardest": [
        {"question": "What is the output of '[1,2]+[3,4]' in Python?", "options": ["[1,2,3,4]", "[4,5,6]", "[1,2][3,4]", "Error"], "answer": "[1,2,3,4]"},
        {"question": "Which method returns the index of an element in a list?", "options": ["index()", "find()", "locate()", "position()"], "answer": "index()"},
        {"question": "What does 'enumerate()' return?", "options": ["Index & Value", "Only index", "Only value", "Dictionary"], "answer": "Index & Value"},
        {"question": "Which Python data type allows key-value pairs?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Dictionary"},
        {"question": "What is the output of 'all([True, False, True])'?", "options": ["True", "False", "None", "Error"], "answer": "False"},
        {"question": "Which HTML attribute is used to set link URL?", "options": ["src", "href", "link", "url"], "answer": "href"},
        {"question": "Which Python statement is used for exception handling?", "options": ["try-except", "catch", "throw", "error"], "answer": "try-except"},
        {"question": "What is the output of 'bool([])'?", "options": ["True", "False", "Error", "None"], "answer": "False"},
        {"question": "Which method converts a string to lowercase?", "options": ["lower()", "tolower()", "downcase()", "lcase()"], "answer": "lower()"},
        {"question": "Which operator checks membership in Python?", "options": ["in", "is", "==", "has"], "answer": "in"}
    ]
}

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/quiz/<level>', methods=["GET", "POST"])
def quiz(level):
    if level not in questions:
        return redirect(url_for('index'))

    if 'score' not in session:
        session['score'] = 0
        session['q_index'] = 0
        session['level'] = level
        # Shuffle questions for each quiz attempt
        session['q_list'] = random.sample(questions[level], len(questions[level]))

    q_index = session['q_index']
    q_list = session['q_list']

    if request.method == "POST":
        selected = request.form.get("option")
        if selected == q_list[q_index]["answer"]:
            session['score'] += 1
        session['q_index'] += 1
        q_index = session['q_index']

    if q_index >= len(q_list):
        score = session['score']
        session.clear()  # reset session
        return render_template("result.html", score=score, total=len(q_list))

    question = q_list[q_index]
    # Shuffle options for each question
    options = random.sample(question['options'], len(question['options']))
    return render_template("quiz.html", question=question, options=options, q_number=q_index+1, total=len(q_list))

@app.route('/restart')
def restart():
    session.clear()
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
