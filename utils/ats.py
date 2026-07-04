from config import JOB_KEYWORDS

def calculate_score(resume_text):
    if not resume_text:
        return {"score": 0, "missing": JOB_KEYWORDS}
        
    resume_text_lower = resume_text.lower()
    matched_keywords = []
    missing_keywords = []

    # Keywords match karna
    for keyword in JOB_KEYWORDS:
        if keyword in resume_text_lower:
            matched_keywords.append(keyword)
        else:
            missing_keywords.append(keyword)

    # Score percentage nikalna
    total_keywords = len(JOB_KEYWORDS)
    score_percentage = round((len(matched_keywords) / total_keywords) * 100) if total_keywords > 0 else 0

    return {
        "score": score_percentage,
        "missing": missing_keywords
    }

def resume_level(score):
    if score >= 80:
        return "Excellent (Strong Match)"
    elif score >= 50:
        return "Good (Moderate Match)"
    else:
        return "Needs Improvement (Low Match)"