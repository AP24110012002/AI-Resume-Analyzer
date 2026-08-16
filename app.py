import streamlit as st

from resume_parser import extract_text
from skill_extractor import extract_skills
from job_matcher import get_job_recommendations


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# -----------------------------
# CUSTOM CSS
# -----------------------------

st.markdown(
    """
    <style>
    .main-title {
        font-size: 42px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 18px;
        margin-bottom: 30px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# PAGE HEADER
# -----------------------------

st.markdown(
    '<div class="main-title">📄 AI Resume Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Job Recommendation and Skill Gap Analysis'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    "Upload your resume to analyze your skills, "
    "compare them with suitable job roles, "
    "identify missing skills, and get a learning roadmap."
)

st.divider()


# -----------------------------
# RESUME UPLOAD
# -----------------------------

st.header("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume",
    type=["pdf", "docx"],
    help="Upload a PDF or DOCX resume."
)


if uploaded_file is not None:

    st.success(
        f"Uploaded successfully: {uploaded_file.name}"
    )

    st.write(
        f"**File type:** {uploaded_file.type}"
    )

    st.write(
        f"**File size:** {uploaded_file.size / 1024:.2f} KB"
    )

    try:

        # -----------------------------
        # TEXT EXTRACTION
        # -----------------------------

        resume_text = extract_text(uploaded_file)

        if resume_text:

            st.success(
                "Resume text extracted successfully!"
            )

            # -----------------------------
            # SKILL DETECTION
            # -----------------------------

            skills = extract_skills(resume_text)

            st.header("🛠️ Skills Detected")

            if skills:

                skill_columns = st.columns(4)

                for index, skill in enumerate(skills):

                    with skill_columns[index % 4]:
                        st.success(skill)

            else:

                st.warning(
                    "No matching technical skills were detected."
                )


            st.divider()


            # -----------------------------
            # ANALYSIS SUMMARY
            # -----------------------------

            st.header("📋 Resume Analysis Summary")

            recommendations = get_job_recommendations(
                skills
            )

            if recommendations:

                best_role = recommendations[0]

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Skills Detected",
                        len(skills)
                    )

                with col2:
                    st.metric(
                        "Roles Analyzed",
                        len(recommendations)
                    )

                with col3:
                    st.metric(
                        "Best Match",
                        f"{best_role['match']:.2f}%"
                    )

                st.info(
                    f"🏆 Best Recommended Role: "
                    f"**{best_role['role']}**"
                )


                # -----------------------------
                # RESUME STRENGTH ANALYSIS
                # -----------------------------

                st.header("📈 Resume Strength Analysis")

                skill_count = len(skills)

                best_match = best_role["match"]


                if skill_count >= 10:

                    technical_strength = "Strong"

                elif skill_count >= 6:

                    technical_strength = "Good"

                else:

                    technical_strength = "Needs Improvement"


                if best_match >= 80:

                    job_strength = "Excellent"

                elif best_match >= 60:

                    job_strength = "Good"

                elif best_match >= 40:

                    job_strength = "Moderate"

                else:

                    job_strength = "Needs Improvement"


                if best_match >= 80 and skill_count >= 10:

                    overall_strength = "Strong Profile"

                elif best_match >= 60:

                    overall_strength = "Good Profile"

                else:

                    overall_strength = "Profile Can Be Improved"


                col1, col2, col3 = st.columns(3)


                with col1:

                    st.metric(
                        "Technical Skills",
                        technical_strength
                    )


                with col2:

                    st.metric(
                        "Job Compatibility",
                        job_strength
                    )


                with col3:

                    st.metric(
                        "Overall Profile",
                        overall_strength
                    )


            st.divider()


            # -----------------------------
            # JOB RECOMMENDATIONS
            # -----------------------------

            st.header("🎯 Job Role Recommendations")


            for index, recommendation in enumerate(
                recommendations[:5],
                start=1
            ):

                role = recommendation["role"]

                match = recommendation["match"]

                missing_skills = (
                    recommendation["missing_skills"]
                )


                st.subheader(
                    f"{index}. {role}"
                )


                st.progress(
                    min(match / 100, 1.0)
                )


                st.write(
                    f"**Match Score: {match:.2f}%**"
                )


                if missing_skills:

                    st.write(
                        "**Missing Skills:** "
                        + ", ".join(
                            missing_skills
                        )
                    )

                else:

                    st.success(
                        "You have all the listed skills "
                        "for this role!"
                    )


                st.divider()


            # -----------------------------
            # BEST ROLE
            # -----------------------------

            if recommendations:

                best_role = recommendations[0]

                st.header("🏆 Best Recommended Role")

                st.success(
                    f"{best_role['role']} "
                    f"with a {best_role['match']:.2f}% match"
                )


            # -----------------------------
            # SKILL GAP ANALYSIS
            # -----------------------------

            st.header("📊 Skill Gap Analysis")

            if recommendations:

                best_missing = (
                    recommendations[0]["missing_skills"]
                )

                if best_missing:

                    st.write(
                        "Based on your highest-matching role, "
                        "these skills can improve your profile:"
                    )

                    for skill in best_missing:

                        st.warning(
                            f"📌 {skill}"
                        )

                else:

                    st.success(
                        "No major skill gaps were found "
                        "for the recommended role."
                    )


            # -----------------------------
            # LEARNING ROADMAP
            # -----------------------------

            st.header("🗺️ Personalized Learning Roadmap")

            roadmap = {

                "Python": (
                    "Practice Python fundamentals, "
                    "functions, modules, file handling "
                    "and object-oriented programming."
                ),

                "SQL": (
                    "Practice SELECT queries, joins, "
                    "grouping, subqueries and database design."
                ),

                "JavaScript": (
                    "Learn variables, functions, DOM, "
                    "events and asynchronous JavaScript."
                ),

                "HTML": (
                    "Practice semantic HTML, forms, "
                    "tables and accessible page structure."
                ),

                "CSS": (
                    "Learn Flexbox, Grid, responsive design "
                    "and modern layouts."
                ),

                "Git": (
                    "Practice repositories, commits, branches, "
                    "merging and pull requests."
                ),

                "GitHub": (
                    "Create repositories, write README files "
                    "and maintain projects professionally."
                ),

                "Data Structures": (
                    "Practice arrays, linked lists, stacks, "
                    "queues, trees, graphs and searching."
                ),

                "OOP": (
                    "Learn classes, objects, inheritance, "
                    "polymorphism and encapsulation."
                ),

                "DBMS": (
                    "Study normalization, keys, transactions, "
                    "indexes and relational database concepts."
                ),

                "Machine Learning": (
                    "Learn supervised and unsupervised learning, "
                    "model evaluation and basic algorithms."
                ),

                "Pandas": (
                    "Practice loading, cleaning, filtering "
                    "and analyzing datasets."
                ),

                "NumPy": (
                    "Practice arrays, vectorized operations "
                    "and numerical computations."
                ),

                "scikit-learn": (
                    "Practice preprocessing, model training, "
                    "evaluation and machine learning pipelines."
                ),

                "Power BI": (
                    "Learn data import, transformations, "
                    "visualizations and dashboards."
                ),

                "Excel": (
                    "Practice formulas, sorting, filtering, "
                    "pivot tables and charts."
                ),

                "C++": (
                    "Practice OOP, STL, algorithms and "
                    "competitive programming problems."
                ),

                "Java": (
                    "Practice Java syntax, OOP, collections "
                    "and exception handling."
                ),

                "Deep Learning": (
                    "Study neural networks, CNNs, training "
                    "and model evaluation."
                ),

                "NLP": (
                    "Learn text preprocessing, embeddings, "
                    "classification and language models."
                )

            }


            if recommendations:

                best_missing = (
                    recommendations[0]["missing_skills"]
                )

                if best_missing:

                    for number, skill in enumerate(
                        best_missing,
                        start=1
                    ):

                        st.markdown(
                            f"### {number}. {skill}"
                        )

                        if skill in roadmap:

                            st.write(
                                roadmap[skill]
                            )

                        else:

                            st.write(
                                f"Build practical knowledge "
                                f"in {skill} through tutorials, "
                                f"small projects and hands-on practice."
                            )

                else:

                    st.write(
                        "Your current skills cover the "
                        "requirements of the recommended role."
                    )


            # -----------------------------
            # RESUME TEXT
            # -----------------------------

            st.divider()

            st.header("📄 Extracted Resume Text")

            with st.expander(
                "Click to view extracted text"
            ):

                st.write(resume_text)


            # -----------------------------
            # DOWNLOAD REPORT
            # -----------------------------

            st.divider()

            st.header("📥 Download Analysis")

            report = "AI RESUME ANALYZER REPORT\n"
            report += "=" * 40 + "\n\n"

            report += (
                f"Resume: {uploaded_file.name}\n\n"
            )

            report += "DETECTED SKILLS\n"
            report += "-" * 20 + "\n"

            report += (
                ", ".join(skills)
                + "\n\n"
            )

            report += "JOB RECOMMENDATIONS\n"
            report += "-" * 20 + "\n"

            for recommendation in recommendations[:5]:

                report += (
                    f"\nRole: "
                    f"{recommendation['role']}\n"
                )

                report += (
                    f"Match Score: "
                    f"{recommendation['match']:.2f}%\n"
                )

                if recommendation["missing_skills"]:

                    report += (
                        "Missing Skills: "
                        + ", ".join(
                            recommendation["missing_skills"]
                        )
                        + "\n"
                    )

            report += "\n\nLEARNING ROADMAP\n"
            report += "-" * 20 + "\n"

            if recommendations:

                for skill in recommendations[
                    0
                ]["missing_skills"]:

                    report += (
                        f"- {skill}\n"
                    )


            st.download_button(
                label="📥 Download Analysis Report",
                data=report,
                file_name="resume_analysis_report.txt",
                mime="text/plain"
            )


        else:

            st.warning(
                "No readable text was found "
                "in this resume."
            )


    except Exception as e:

        st.error(
            f"Could not process the resume: {e}"
        )


else:

    st.info(
        "Please upload a PDF or DOCX resume to begin."
    )