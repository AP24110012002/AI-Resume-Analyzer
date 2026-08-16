# 📄 AI Resume Analyzer

An AI-based Resume Analyzer built using Python and Streamlit.

The system analyzes an uploaded resume, extracts technical skills, recommends suitable job roles, calculates job match percentages, identifies missing skills, and provides a personalized learning roadmap.

---

## 🎯 Problem Statement

Students and job seekers may find it difficult to understand:

- Which technical skills are present in their resume
- Which job roles are suitable for their current skills
- What skills are missing for a particular role
- What they should learn to improve their profile

The AI Resume Analyzer provides an automated solution to analyze a resume and give useful career-related insights.

---

## 🎯 Objectives

- Extract text from PDF and DOCX resumes.
- Detect technical skills from the extracted resume text.
- Compare resume skills with predefined job-role requirements.
- Calculate the percentage match for each job role.
- Recommend suitable job roles.
- Identify missing skills.
- Provide a personalized learning roadmap.
- Generate a downloadable analysis report.

---

## 🚀 Features

### 📤 Resume Upload

The application supports:

- PDF resumes
- DOCX resumes

### 📝 Resume Text Extraction

The uploaded resume is processed and its readable text is extracted for further analysis.

### 🛠️ Skill Extraction

The system identifies technical skills by comparing resume text with a predefined skill dictionary.

The skill dictionary contains more than 40 technical skills covering programming, web development, databases, AI/ML, cloud and other technologies.

### 🎯 Job Role Recommendation

The detected skills are compared with the required skills for different job roles.

### 📊 Match Score

A percentage match is calculated based on the number of required skills found in the resume.

### 🔍 Skill Gap Analysis

The system identifies skills that are required for a job role but are not present in the uploaded resume.

### 🗺️ Personalized Learning Roadmap

For missing skills, the application provides basic learning guidance.

### 📈 Resume Strength Analysis

The application evaluates:

- Technical skill strength
- Job compatibility
- Overall profile strength

### 📥 Downloadable Report

The user can download the analysis results as a text report.

---

## 💼 Supported Job Roles

The current system analyzes five job roles:

1. Software Developer
2. Web Developer
3. Machine Learning Engineer
4. Data Analyst
5. AI/ML Engineer

---

## 🧠 How the System Works

The application follows these steps:

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
Skill Detection
      ↓
Job Role Matching
      ↓
Match Percentage Calculation
      ↓
Missing Skill Identification
      ↓
Skill Gap Analysis
      ↓
Personalized Learning Roadmap
      ↓
Downloadable Analysis Report
```

---

## 🔧 Project Modules

### 1. app.py

This is the main Streamlit application.

It:

- Creates the web interface
- Accepts resume uploads
- Displays detected skills
- Shows job recommendations
- Displays skill gaps
- Generates the learning roadmap
- Provides the downloadable report

### 2. resume_parser.py

This module extracts readable text from uploaded PDF and DOCX resumes.

### 3. skill_extractor.py

This module detects technical skills from extracted resume text using the skill dictionary and regular-expression-based matching.

### 4. job_matcher.py

This module:

- Loads job-role data
- Compares resume skills with required skills
- Calculates match percentages
- Identifies missing skills
- Sorts job roles based on match score

### 5. data/skill_dictionary.csv

Contains the technical skills used by the skill extraction system.

### 6. data/job_roles.csv

Contains job roles and their required skills.

---

## 🧰 Technologies Used

- Python
- Streamlit
- Pandas
- Regular Expressions
- PDF/DOCX Text Extraction
- CSV-based datasets
- Git
- GitHub

---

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
```

---

## ⚙️ Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/AP24110012002/AI-Resume-Analyzer.git
```

### Step 2: Open the project folder

```bash
cd AI-Resume-Analyzer
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

Run the following command:

```bash
streamlit run app.py
```

The Streamlit application will open in the browser.

---

## 📊 Example Analysis

For the tested resume, the system detected the following technical skills:

- C
- C++
- CSS
- Data Structures
- DBMS
- Git
- GitHub
- HTML
- Java
- JavaScript
- OOP
- Python
- SQL

### Best Recommended Role

**Software Developer**

### Best Match

**100%**

---

## 🎯 Job Recommendation Results

| Job Role | Match Score |
|---|---:|
| Software Developer | 100% |
| Web Developer | 83.33% |
| Machine Learning Engineer | 37.50% |
| Data Analyst | 25% |
| AI/ML Engineer | 25% |

---

## 🔍 Example Skill Gaps

For the Web Developer role, the system identified:

- REST API

For the Machine Learning Engineer role, the system identified:

- Machine Learning
- NumPy
- Pandas
- scikit-learn
- TensorFlow

---

## 🗺️ Learning Roadmap

The system provides learning guidance for missing skills.

For example:

- **Machine Learning:** Learn supervised and unsupervised learning, model evaluation and basic algorithms.
- **Pandas:** Practice loading, cleaning, filtering and analyzing datasets.
- **NumPy:** Practice arrays, vectorized operations and numerical computations.
- **scikit-learn:** Practice preprocessing, model training, evaluation and machine learning pipelines.

---

## 🧪 Testing

The application was tested using PDF and DOCX resumes.

| Test Case | Expected Result | Status |
|---|---|---|
| Open application | Application opens successfully | Pass |
| Upload PDF | PDF is accepted | Pass |
| Upload DOCX | DOCX is accepted | Pass |
| Extract resume text | Text is extracted | Pass |
| Detect skills | Skills are displayed | Pass |
| Recommend job roles | Job roles and scores are displayed | Pass |
| Identify skill gaps | Missing skills are displayed | Pass |
| Generate roadmap | Learning guidance is displayed | Pass |
| Download report | Analysis report is downloaded | Pass |

---

## 🔐 Limitations

- Skill detection depends on the predefined skill dictionary.
- Job recommendations are based on the predefined job-role dataset.
- The current system uses keyword-based skill matching.
- The job-role dataset can be expanded in future versions.

---

## 🔮 Future Scope

The project can be improved by:

- Adding more job roles and skills.
- Improving semantic skill matching.
- Integrating online job portals.
- Recommending relevant learning courses.
- Adding more detailed resume scoring.
- Deploying the application online.
- Expanding the job-role dataset.

---

## 👩‍💻 Author

**Nazma Shaik**

B.Tech – Computer Science Engineering (AIML)

SRM University-AP

---

## 📌 Project Repository

https://github.com/AP24110012002/AI-Resume-Analyzer