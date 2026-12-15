# 🤖 AI Career Copilot – AI Resume Analyzer

AI Career Copilot is an AI-powered web application that analyzes resumes based on a user's career goal. It identifies relevant skills, detects missing skills, generates a personalized learning roadmap, and provides interview questions to help users prepare for their desired job role.

## 🚀 Features

- **User Authentication:** Secure signup and login functionality.
- **Resume Upload:** Upload resumes in PDF and DOCX formats.
- **Career Goal Selection:** Enter your desired career role, such as Backend Developer, Data Analyst, or Python Developer.
- **AI Resume Analysis:** Analyze resumes using OpenAI API.
- **Skill Extraction:** Identify skills relevant to the selected career goal.
- **Missing Skills Detection:** Find skills that users need to improve.
- **Personalized Roadmap:** Generate a learning roadmap based on missing skills.
- **Interview Questions:** Generate role-specific interview questions.
- **Analysis History:** Save and view previous resume analysis reports.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web framework |
| HTML | Web page structure |
| CSS | Website styling |
| SQLAlchemy | Database ORM |
| SQLite / Configured Database | Data storage |
| OpenAI API | AI-powered resume analysis |
| PyPDF2 | Extract text from PDF files |
| python-docx | Extract text from DOCX files |

## 📂 Project Structure

```text
ai_resume_analyzer/
│
├── templates/
│   ├── base.html
│   ├── signup.html
│   ├── login.html
│   ├── dashboard.html
│   └── history.html
│
├── static/
│   └── style.css
│
├── app.py
├── ai.py
├── db.py
├── models.py
├── create_tables.py
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open Project Folder

```bash
cd ai_resume_analyzer
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate
```

### 5. Install Required Dependencies

```bash
pip install flask sqlalchemy openai PyPDF2 python-docx python-dotenv
```

### 6. Configure OpenAI API Key

Create a `.env` file in the project root directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Make sure your `ai.py` loads the environment variable using `python-dotenv`.

### 7. Run the Application

```bash
python app.py
```

### 8. Open in Browser

```text
http://127.0.0.1:5000/
```

## 🔄 How It Works

1. User creates an account or logs in.
2. User uploads their resume in PDF or DOCX format.
3. User enters their desired career goal.
4. The application extracts text from the uploaded resume.
5. Resume data and career goals are sent to the OpenAI API.
6. AI analyzes relevant skills and identifies missing skills.
7. AI generates a personalized learning roadmap and interview questions.
8. Analysis results are stored in the database.
9. Users can view their previous analysis reports in the History section.

## 📊 AI Analysis Output

The application generates the following information:

- **Skills:** Relevant skills already present in the resume.
- **Missing Skills:** Skills required for the selected career goal.
- **Roadmap:** Learning steps to improve missing skills.
- **Interview Questions:** Questions related to the selected career role.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` files should not be uploaded to GitHub.
- User sessions are managed using Flask sessions.

## 🔮 Future Enhancements

- Resume ATS score calculation.
- Resume improvement suggestions.
- Job description matching.
- AI-powered resume recommendations.
- Downloadable resume analysis reports.
- LinkedIn profile analysis.
- Advanced dashboard with skill visualization.

## 👨‍💻 Author

**Your Name**

AI Career Copilot – AI Resume Analyzer

## 📄 License

This project is developed for educational and learning purposes.