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