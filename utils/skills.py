skills_list = [
    "python",
    "sql",
    "machine learning",
    "power bi",
    "excel",
    "data analysis",
    "deep learning",
    "java",
    "tableau",
    "nlp"
]

def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return found_skills