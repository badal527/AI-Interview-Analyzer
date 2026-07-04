import os
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(score, level, feedback, questions):

    # Create reports folder if it doesn't exist
    os.makedirs("reports", exist_ok=True)

    pdf_path = os.path.join("reports", "AI_Report.pdf")

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Interview Analyzer Report</b>", styles["Heading1"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {score}%", styles["BodyText"]))

    story.append(Paragraph(f"<b>Result:</b> {level}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>AI Feedback</b>", styles["Heading2"]))

    story.append(Paragraph(feedback.replace("\n", "<br/>"), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Interview Questions</b>", styles["Heading2"]))

    for i, q in enumerate(questions, start=1):
        story.append(Paragraph(f"{i}. {q}", styles["BodyText"]))

    doc.build(story)