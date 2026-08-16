import pandas as pd


def load_job_roles():
    return pd.read_csv("data/job_roles.csv")


# -----------------------------
# SKILL NORMALIZATION
# -----------------------------

def normalize_skill(skill):

    skill = skill.strip().lower()

    aliases = {
        "mysql": "sql",
        "postgresql": "sql",
        "postgres": "sql",
        "mssql": "sql",
        "sql server": "sql",
        "js": "javascript",
        "sklearn": "scikit-learn"
    }

    return aliases.get(skill, skill)


# -----------------------------
# MATCH CALCULATION
# -----------------------------

def calculate_match(resume_skills, required_skills):

    # Normalize resume skills
    resume_set = set()

    for skill in resume_skills:

        normalized = normalize_skill(skill)

        resume_set.add(normalized)


    # Normalize required skills
    required_set = set()

    for skill in required_skills.split(","):

        normalized = normalize_skill(skill)

        required_set.add(normalized)


    if not required_set:
        return 0, []


    # Find matching skills
    matched_skills = (
        resume_set.intersection(required_set)
    )


    # Find missing skills
    missing_skills = (
        required_set - resume_set
    )


    # Calculate percentage
    match_percentage = (
        len(matched_skills)
        / len(required_set)
    ) * 100


    return (
        round(match_percentage, 2),
        sorted(missing_skills)
    )


# -----------------------------
# JOB RECOMMENDATIONS
# -----------------------------

def get_job_recommendations(resume_skills):

    jobs = load_job_roles()

    recommendations = []


    for _, job in jobs.iterrows():

        score, missing = calculate_match(
            resume_skills,
            job["skills"]
        )


        recommendations.append({

            "role": job["role"],

            "match": score,

            "missing_skills": missing

        })


    # Highest match first
    recommendations.sort(
        key=lambda x: x["match"],
        reverse=True
    )


    return recommendations