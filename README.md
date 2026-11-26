# SkillMap AI — AI-Based Skill Gap Analyzer for Students

---

## About This Project

**SkillMap AI** is a web application developed by **Danish Rajput** as a 3rd Year Minor Degree Project for the **MDC (Minor Degree Course)** program.

This project helps students identify the gap between their current skills and the skills required for their desired career paths. The system analyzes a student's profile, computes a placement readiness score, and delivers a personalized learning roadmap — all powered by a Real AI analysis engine (OpenRouter API) with an intelligent fail-safe fallback.

Additionally, students can evaluate their profile against specific hiring companies or paste any job description from **LinkedIn / careers pages** to analyze exact skill gaps, company interview expectations, and a targeted 30-day action plan.

---

## Developed By

| Field | Details |
|---|---|
| **Name** | Danish Rajput |
| **Course** | MDC Minor Degree — 3rd Year |
| **Project Type** | 3rd Year Academic Project |
| **Project Title** | AI-Based Skill Gap Analyzer for Students |
| **App Name** | SkillMap AI |

---

## Key Features

- **Live AI Analysis**: Real LLM-powered profile analysis via OpenRouter API with dynamic scoring and feedback.
- **Career Domain Skill Gap Analyzer**: Readiness scoring across 6 major tech domains (Data Science, Full Stack, DevOps, Mobile, Security, Cloud).
- **Target Company & LinkedIn Match Analyzer**: Compare profile directly against companies (Google, Amazon, TCS, etc.) or pasted LinkedIn job descriptions.
- **Identification of Gaps & Weak Areas**: Instant breakdown of matching skills, missing critical requirements, and weak foundations.
- **Company Interview Process Breakdown**: Stage-by-stage guide for company screening rounds (OA, Technical, System Design, HR).
- **30-Day Targeted Action Plan**: Phase-by-phase cracking roadmap tailored to the target role and company.
- **Curated Learning Plan & Certifications**: Top recommended courses and industry-recognized certifications.
- **Fail-Safe Offline Mode**: Intelligent local deterministic engine that runs 100% offline if internet connection drops.
- **Modern Glassmorphism UI**: Dark mode design system with animated score rings and multi-tab results dashboard.

---

## Career Domains Covered

1. Data Science / Machine Learning
2. Full Stack Web Development
3. Backend / DevOps
4. Android / Mobile Development
5. Cybersecurity
6. Cloud Computing

---

## Technologies Used

### Frontend
- HTML5, CSS3 (Dark Glassmorphism Design System)
- Vanilla JavaScript (ES6+)
- Google Fonts (Inter)

### Backend
- Python 3
- Flask (REST API Framework)
- Flask-CORS
- python-dotenv

### AI / Intelligence Layer
- OpenRouter API (Real LLM inference)
- Custom Domain Benchmark Mappings
- Multi-factor Placement Readiness Scoring Algorithm
- Deterministic Offline Fallback Engine

---

## Project Structure

```
SkillMap-AI/
│
├── app.py                             → Flask backend server & REST API
├── analyzer.py                        → AI skill gap & company match engine
├── index.html                         → Main UI (Domain & Company Match modes)
├── style.css                          → Premium dark glassmorphism design
├── app.js                             → Frontend logic & dynamic rendering
├── .env                               → API Key configuration
├── requirements.txt                   → Python dependencies
├── Student_Skill_Gap_Analyzer_Danish_Rajput.pptx → 10-slide Presentation PPT
└── LAUNCH/
    ├── START - Double Click Me.bat    → 1-Click launcher
    └── Open SkillMap AI.html          → Web launcher page
```

---

## How to Run

### Step 1 — Start the Server & App (1-Click)
Open the `LAUNCH` folder and double-click:
```
START - Double Click Me.bat
```
This automatically starts the Python Flask server and opens the app in your browser at `http://127.0.0.1:5000`.

### Manual Startup (Optional)
```bash
python app.py
```
Then open `http://127.0.0.1:5000` in any browser.

---

## License

This project is developed for academic and educational purposes as part of the MDC Minor Degree curriculum.

&copy; 2026 Danish Rajput. All rights reserved.
