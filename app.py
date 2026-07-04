from utils.report import generate_report
from flask import send_from_directory
from flask import Flask, render_template, request
import os

from config import UPLOAD_FOLDER
from utils.parser import extract_text
from utils.interview import analyze_and_generate_questions

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("dashboard.html")


# ---------------- DASHBOARD ----------------

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# ---------------- UPLOAD ----------------
@app.route("/download")
def download():

    return send_from_directory(
        "reports",
        "AI_Report.pdf",
        as_attachment=True
    )
@app.route("/upload", methods=["POST"])
def upload():

    if "resume" not in request.files:
        return "No Resume Uploaded", 400

    file = request.files["resume"]
    job_desc = request.form.get("job_description", "")

    if file.filename == "":
        return "Please Select Resume", 400

    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)

    # Extract Resume Text
    resume_text = extract_text(path)

    # AI Analysis
    ai_result = analyze_and_generate_questions(
        resume_text,
        job_desc
    )

    score = ai_result.get("match_score", 0)

    if score >= 80:
        level = "🟢 Strong Match"
    elif score >= 50:
        level = "🟡 Moderate Match"
    else:
        level = "🔴 Low Match"
    print("Calling generate_report()")
    generate_report(
        score,
        level,
        ai_result.get("feedback", ""),
        ai_result.get("questions", [])

    )

    print("PDF Generated")


    return render_template(
        "result.html",
        filename=file.filename,
        score=score,
        level=level,
        feedback=ai_result.get("feedback", ""),
        questions=ai_result.get("questions", [])
    )


if __name__ == "__main__":
    app.run(debug=True)