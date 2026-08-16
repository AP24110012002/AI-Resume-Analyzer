# 📄 AI Resume Analyzer

An AI-based Resume Analyzer that extracts skills from resumes, recommends suitable job roles, identifies skill gaps, and provides a personalized learning roadmap.

## 🎯 Problem Statement

Students and job seekers often find it difficult to understand which job roles are suitable for their current skills and what additional skills they need to learn.

The AI Resume Analyzer solves this problem by automatically analyzing a resume and providing:

- Detected technical skills
- Suitable job role recommendations
- Job match percentage
- Missing skills
- Skill gap analysis
- Personalized learning roadmap
- Resume strength analysis
- Downloadable analysis report

## 🚀 Features

### 📤 Resume Upload
Supports:
- PDF resumes
- DOCX resumes

### 🛠️ Skill Extraction
Automatically detects technical skills from the uploaded resume.

### 🎯 Job Recommendations
Compares detected skills with predefined job-role requirements.

### 📊 Match Score
Calculates the percentage match between the resume and each job role.

### 🔍 Skill Gap Analysis
Identifies skills that are missing for recommended roles.

### 🗺️ Learning Roadmap
Provides learning guidance for missing skills.

### 📈 Resume Strength Analysis
Evaluates:
- Technical skills
- Job compatibility
- Overall profile strength

### 📥 Downloadable Report
Users can download their resume analysis as a text report.

## 💼 Supported Job Roles

The current system analyzes these roles:

1. Software Developer
2. Web Developer
3. Machine Learning Engineer
4. Data Analyst
5. AI/ML Engineer

## 🧰 Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions
- PDF/DOCX Text Extraction
- CSV-based Skill Dictionary
- Git
- GitHub

## 📁 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── job_matcher.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── data/
    ├── skill_dictionary.csv
    └── job_roles.csv
    
