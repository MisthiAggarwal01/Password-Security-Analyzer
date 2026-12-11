# 🔐 Password Security Analyzer

A Python-based web application that analyzes password strength and helps users create stronger, more secure passwords.

## 📌 About the Project

Password Security Analyzer is a cybersecurity project developed using Python and Streamlit. It evaluates password strength based on different security parameters and provides useful information to help users improve their password security.

The application also checks whether a password has appeared in known data breaches using the Have I Been Pwned API.

## ✨ Features

- **Password Strength Analysis:** Evaluates passwords based on length, uppercase letters, lowercase letters, numbers, and special characters.
- **Password Generator:** Generates random and secure passwords.
- **Password Hashing:** Uses SHA-256 hashing to demonstrate secure password representation.
- **Data Breach Checker:** Checks whether a password has appeared in known data breaches using the Have I Been Pwned API.
- **PDF Report Generation:** Generates downloadable PDF reports containing password analysis results.

## 🛠️ Technologies Used

- Python
- Streamlit
- SHA-256 and SHA-1 Hashing
- Have I Been Pwned API
- ReportLab
- Git and GitHub

## 📂 Project Structure

```text
Password-Security-Analyzer/
│
├── assets/
├── analyzer.py
├── app.py
├── breach_checker.py
├── generator.py
├── hash_utils.py
├── pdf_report.py
├── score.py
├── streamlit_app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/MisthiAggarwal01/Password-Security-Analyzer.git
```

2. Open the project folder:

```bash
cd Password-Security-Analyzer
```

3. Install the required libraries:

```bash
pip install streamlit requests reportlab
```

4. Run the application:

```bash
streamlit run streamlit_app.py
```

## 🎯 Project Objective

The main objective of this project is to understand password security concepts, password strength evaluation, hashing techniques, and data breach awareness through practical implementation.

## 🚀 Future Improvements

- Add more advanced password security checks.
- Improve the user interface.
- Add additional security recommendations.

## 👩‍💻 Developer

Developed as a BSc Cyber Security academic project.

---

**Disclaimer:** This project is developed for educational purposes. Never enter your actual personal or sensitive passwords into an untrusted application.



## 📸 Project Screenshots

### 1. Home Page
![Home Page](assets/home.png)

### 2. Password Analysis
![Password Analysis](assets/analysis.png)

### 3. PDF Security Report
![PDF Report](assets/pdf_report.png)