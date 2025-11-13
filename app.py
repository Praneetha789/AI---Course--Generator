from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret")  # temporary secret

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        topic = request.form.get("topic", "").strip()
        if not topic:
            flash("Please enter a topic", "error")
            return redirect(url_for("index"))

        # Temporary response (AI part will be added later)
        generated = {
            "topic": topic,
            "message": f"Demo: would generate course outline for '{topic}' here."
        }
        return render_template("index.html", generated=generated)

    return render_template("index.html", generated=None)

if __name__ == "__main__":
    app.run(debug=True)
