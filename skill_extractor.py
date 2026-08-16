import re
import pandas as pd


# Load skill dictionary
skills_df = pd.read_csv("data/skill_dictionary.csv")

SKILLS = skills_df["skill"].dropna().tolist()


# Related skill mappings
# These help the system understand equivalent or closely related skills.
SKILL_ALIASES = {
    "mysql": "SQL",
    "postgresql": "SQL",
    "postgres": "SQL",
    "mssql": "SQL",
    "sql server": "SQL",
    "scikit-learn": "scikit-learn",
    "sklearn": "scikit-learn",
    "js": "JavaScript",
    "javascript": "JavaScript",
    "github": "GitHub",
}


def extract_skills(text):

    text = text.lower()

    found_skills = []

    for skill in SKILLS:

        skill_lower = skill.lower()

        pattern = (
            r"(?<![a-z0-9+#.])"
            + re.escape(skill_lower)
            + r"(?![a-z0-9+#.])"
        )

        if re.search(pattern, text):

            # Convert related skills to standard names
            normalized_skill = SKILL_ALIASES.get(
                skill_lower,
                skill
            )

            found_skills.append(
                normalized_skill
            )


    # Remove duplicates
    found_skills = list(
        set(found_skills)
    )


    return sorted(
        found_skills,
        key=str.lower
    )