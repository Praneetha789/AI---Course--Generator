from flask import Flask, render_template, request, redirect, url_for
import random
import urllib.parse

app = Flask(__name__)

# Some sample subtopic suggestions (we'll fall back to simple generic if topic unknown)
subtopics_map = {
    "python": ["Variables", "Data Types", "Operators", "Control Flow", "Functions", "OOP", "Modules"],
    "web development": ["HTML & CSS", "JavaScript", "DOM", "Responsive Design", "Frontend Frameworks"],
    "ai": ["Intro to AI", "ML Basics", "Neural Networks", "NLP Basics", "Computer Vision"],
    "dsa": ["Arrays", "Linked Lists", "Stacks & Queues", "Trees", "Graphs", "Dynamic Programming"],
    "machine learning": ["Supervised Learning", "Unsupervised Learning", "Regression", "Classification"],
    "data science": ["Pandas Basics", "Data Cleaning", "Visualization", "Statistics"]
}

def generate_course(topic, difficulty):
    t = topic.strip()
    key = t.lower()

    # choose subtopics from map or generic set
    if key in subtopics_map:
        subs = subtopics_map[key]
    else:
        # a generic 6-subtopic template based on topic words
        words = t.split()
        base = words[0].title() if words else t.title()
        subs = [f"Introduction to {base}", f"{base} Basics", f"{base} Intermediate",
                f"{base} Advanced", f"{base} Projects", "Summary & Next Steps"]

    course = {}
    for sub in subs:
        module = f"{sub} - {t.title()}"
        # article text varies slightly with difficulty
        if difficulty == "Beginner":
            tone = f"Simple, clear explanations suitable for beginners learning {t}."
        elif difficulty == "Intermediate":
            tone = f"In-depth explanations with intermediate examples for {t}."
        else:
            tone = f"Advanced concepts and real-world case studies for {t}."
        article = f"""
        <h2>{module}</h2>
        <p>{tone}</p>
        <p><b>What you'll learn:</b></p>
        <ul>
            <li>Key idea of <b>{sub}</b></li>
            <li>Hands-on mini examples</li>
            <li>Mini exercise & challenge</li>
        </ul>
        """

        video_id = random.choice(["kqtD5dpn9C8", "rfscVS0vtbw", "HluANRwPyNo", "2VauFS071pg", "9T8A89jgeTI"])
        video = f"https://www.youtube.com/embed/{video_id}"

        # build a small list of quiz Q&A
        quiz = [
            {"q": f"What is {sub}?", "a": f"{sub} is a core part of {t}."},
            {"q": f"Why is {sub} important?", "a": "It helps you build strong foundations and solve problems."},
            {"q": f"A simple use-case of {sub}?", "a": "A mini example or problem statement."}
        ]

        # lesson breakdown (subtopics inside module)
        lessons = []
        if "Variables" in sub or "Basics" in sub or "Intro" in sub:
            lessons = ["Overview", "Definitions", "Examples", "Mini Exercises"]
        elif "Operators" in sub or "Control" in sub:
            lessons = ["Concepts", "Syntax", "Examples", "Common bugs"]
        elif "Functions" in sub or "Modules" in sub:
            lessons = ["Definition", "Parameters", "Return", "Examples", "Small Project"]
        else:
            # for generic
            lessons = ["Overview", "Examples", "Exercise", "Project"]

        course[module] = {
            "article": article,
            "video": video,
            "quiz": quiz,
            "lessons": lessons
        }

    return course

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    topic = request.form.get("topic", "").strip()
    difficulty = request.form.get("difficulty", "Beginner")
    if not topic:
        return render_template("index.html", error="Please enter a topic.")
    # encode topic for URL (so modules route works)
    return redirect(url_for('course', topic=urllib.parse.quote_plus(topic), difficulty=difficulty))

@app.route("/course/<topic>")
def course(topic):
    # topic may be URL encoded
    topic_decoded = urllib.parse.unquote_plus(topic)
    difficulty = request.args.get("difficulty", "Beginner")
    course = generate_course(topic_decoded, difficulty)
    return render_template("course.html", topic=topic_decoded, course=course, difficulty=difficulty)

@app.route("/details/<path:topic>/<module>")
def details(topic, module):
    topic_decoded = urllib.parse.unquote_plus(topic)
    course = generate_course(topic_decoded, request.args.get("difficulty", "Beginner"))
    # module in URL may have slashes replaced; ensure exact match by decoding
    module_decoded = module
    # module was passed raw from link; it should match key exactly if we constructed links properly
    content = course.get(module_decoded)
    if content is None:
        # try replacing common URL safe encodings
        module_decoded = module_decoded.replace("%2F", "/")
        content = course.get(module_decoded)
    return render_template("details.html", topic=topic_decoded, module=module_decoded, content=content)

if __name__ == "__main__":
    app.run(debug=True)
