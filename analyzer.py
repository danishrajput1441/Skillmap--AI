"""
analyzer.py — AI-Based Skill Gap Analyzer for Students
Developed by: Danish Rajput
B.Tech — 3rd Year Project
Powered by Real AI (OpenRouter API) with Intelligent Local Fallback
"""

import os
import re
import json
import random
import urllib.request
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY", "").strip()

# ── Domain skill maps (benchmarks & fallback data) ───────────────────────────
DOMAIN_DATA = {
    "Data Science / ML": {
        "core_skills": ["Python", "Machine Learning", "Deep Learning", "Pandas", "NumPy",
                        "Scikit-learn", "TensorFlow", "PyTorch", "Statistics", "SQL", "Data Visualization"],
        "recommended_certs": [
            {"name": "Google Data Analytics Certificate", "meta": "Coursera · Beginner · Free audit", "status": "recommended"},
            {"name": "IBM Machine Learning Professional", "meta": "Coursera · Intermediate · Free audit", "status": "priority"},
            {"name": "TensorFlow Developer Certificate", "meta": "Google · Advanced · $100", "status": "recommended"},
            {"name": "AWS Certified ML Specialty", "meta": "Amazon · Expert · $300", "status": "recommended"},
            {"name": "Kaggle ML Competitions Certificate", "meta": "Kaggle · All levels · Free", "status": "priority"},
        ],
        "roles": ["Data Scientist", "ML Engineer", "Data Analyst", "AI Researcher", "MLOps Engineer"],
        "domains": ["Python & Programming", "Statistics & Math", "ML Frameworks", "Data Engineering", "Model Deployment"],
        "roadmap": [
            {"title": "Master Python & NumPy/Pandas", "detail": "Build strong data manipulation and EDA skills"},
            {"title": "Learn ML Algorithms & Statistics", "detail": "Linear regression, SVM, trees, clustering, probability"},
            {"title": "Deep Learning with TensorFlow/PyTorch", "detail": "CNNs, RNNs, Transformers, NLP basics"},
            {"title": "Build 3 end-to-end ML Projects", "detail": "Kaggle competitions, Hugging Face models"},
            {"title": "Cloud Deployment (AWS/GCP)", "detail": "Deploy models as REST APIs, MLflow, Docker"},
            {"title": "Placement Preparation", "detail": "LeetCode ML interview questions, system design"},
        ],
        "recs": [
            {"title": "Andrew Ng's Machine Learning Specialization", "meta": "Coursera · 3 months · Free audit"},
            {"title": "fast.ai Practical Deep Learning", "meta": "fast.ai · 2 months · Free"},
            {"title": "Kaggle ML Courses", "meta": "Kaggle.com · 4 weeks · Free"},
            {"title": "StatQuest with Josh Starmer (YouTube)", "meta": "YouTube · Self-paced · Free"},
            {"title": "Build a Capstone: Predictive Analytics Project", "meta": "GitHub · 3 weeks · Free"},
        ],
    },
    "Full Stack Web Dev": {
        "core_skills": ["HTML", "CSS", "JavaScript", "React", "Node.js", "Express", "MongoDB",
                        "REST APIs", "Git", "Tailwind CSS", "TypeScript", "Docker"],
        "recommended_certs": [
            {"name": "Meta Front-End Developer Certificate", "meta": "Coursera · Beginner · Free audit", "status": "recommended"},
            {"name": "Full Stack Open 2024", "meta": "University of Helsinki · All levels · Free", "status": "priority"},
            {"name": "AWS Cloud Practitioner", "meta": "Amazon · Beginner · $100", "status": "recommended"},
            {"name": "MongoDB Developer Certification", "meta": "MongoDB University · Intermediate · Free", "status": "priority"},
            {"name": "freeCodeCamp Full Stack", "meta": "freeCodeCamp · Beginner · Free", "status": "recommended"},
        ],
        "roles": ["Full Stack Developer", "Frontend Developer", "Backend Developer", "React Developer", "MERN Stack Developer"],
        "domains": ["HTML/CSS/JS", "React & Frontend", "Node.js & Backend", "Database & APIs", "DevOps & Deployment"],
        "roadmap": [
            {"title": "Master HTML, CSS & JavaScript", "detail": "Semantic HTML, Flexbox/Grid, ES6+, DOM manipulation"},
            {"title": "Learn React.js & State Management", "detail": "Hooks, Redux/Zustand, React Router, component design"},
            {"title": "Backend with Node.js & Express", "detail": "REST APIs, authentication (JWT), middleware"},
            {"title": "Databases: MongoDB & SQL", "detail": "CRUD operations, schema design, indexing, ORM/ODM"},
            {"title": "Build 2 Full Stack Projects", "detail": "MERN stack app deployed on Vercel/Render"},
            {"title": "DevOps Basics & Deployment", "detail": "Git/GitHub, CI/CD, Docker basics, Linux commands"},
        ],
        "recs": [
            {"title": "The Odin Project (Full Stack)", "meta": "theodinproject.com · 6 months · Free"},
            {"title": "React Complete Guide by Maximilian", "meta": "Udemy · 2 months · ₹499"},
            {"title": "Full Stack Open (University of Helsinki)", "meta": "fullstackopen.com · 4 months · Free"},
            {"title": "JavaScript: The Hard Parts (Frontend Masters)", "meta": "Frontend Masters · 1 month · Free trial"},
            {"title": "Build & Deploy a Full Stack MERN App", "meta": "YouTube/JS Mastery · 3 weeks · Free"},
        ],
    },
    "Backend / DevOps": {
        "core_skills": ["Python", "Java", "Go", "Docker", "Kubernetes", "Linux", "AWS", "CI/CD",
                        "REST APIs", "Microservices", "SQL", "Redis", "Terraform"],
        "recommended_certs": [
            {"name": "AWS Certified Developer Associate", "meta": "Amazon · Intermediate · $150", "status": "priority"},
            {"name": "Docker Certified Associate", "meta": "Docker · Intermediate · $195", "status": "recommended"},
            {"name": "Certified Kubernetes Administrator", "meta": "CNCF · Advanced · $395", "status": "recommended"},
            {"name": "HashiCorp Terraform Associate", "meta": "HashiCorp · Intermediate · $70", "status": "priority"},
            {"name": "Linux Foundation LFCS", "meta": "Linux Foundation · Intermediate · $395", "status": "recommended"},
        ],
        "roles": ["Backend Developer", "DevOps Engineer", "Cloud Engineer", "Site Reliability Engineer", "Platform Engineer"],
        "domains": ["Backend Languages", "Linux & Networking", "Containers & K8s", "Cloud Platforms", "CI/CD & IaC"],
        "roadmap": [
            {"title": "Learn Python/Go for Backend", "detail": "Async programming, design patterns, clean code"},
            {"title": "Linux, Networking & Shell Scripting", "detail": "Bash, cron, networking basics, SSH, permissions"},
            {"title": "Databases: SQL & NoSQL + Caching", "detail": "PostgreSQL, Redis, indexing, transactions"},
            {"title": "Docker & Kubernetes", "detail": "Containerize apps, K8s pods, services, Helm charts"},
            {"title": "Cloud (AWS/GCP) & Infrastructure as Code", "detail": "Terraform, Ansible, CloudFormation"},
            {"title": "CI/CD Pipelines & Monitoring", "detail": "GitHub Actions, Jenkins, Prometheus, Grafana"},
        ],
        "recs": [
            {"title": "TechWorld with Nana (Docker/K8s)", "meta": "YouTube · 2 months · Free"},
            {"title": "AWS Solutions Architect Bootcamp", "meta": "Udemy · 3 months · ₹499"},
            {"title": "Linux Command Line Bootcamp", "meta": "Udemy · 1 month · ₹399"},
            {"title": "Roadmap.sh Backend Roadmap", "meta": "roadmap.sh · Self-paced · Free"},
            {"title": "Build a Microservices Architecture", "meta": "GitHub Project · 4 weeks · Free"},
        ],
    },
    "Android / Mobile Dev": {
        "core_skills": ["Java", "Kotlin", "Android SDK", "Jetpack Compose", "Flutter", "Dart",
                        "Firebase", "REST APIs", "XML", "Material Design", "SQLite"],
        "recommended_certs": [
            {"name": "Google Associate Android Developer", "meta": "Google · Intermediate · $149", "status": "priority"},
            {"name": "Meta Android Developer Certificate", "meta": "Coursera · Beginner · Free audit", "status": "recommended"},
            {"name": "Flutter & Dart Complete Guide", "meta": "Udemy · All levels · ₹499", "status": "recommended"},
            {"name": "Firebase in a Weekend", "meta": "Google Codelabs · Beginner · Free", "status": "priority"},
            {"name": "Android Jetpack Compose Camp", "meta": "Google · Intermediate · Free", "status": "recommended"},
        ],
        "roles": ["Android Developer", "Flutter Developer", "Mobile App Developer", "React Native Developer", "Kotlin Developer"],
        "domains": ["Kotlin/Java", "Android SDK & UI", "State Management", "Firebase & Backend", "App Publishing"],
        "roadmap": [
            {"title": "Learn Kotlin Fundamentals", "detail": "OOP, coroutines, data classes, extension functions"},
            {"title": "Android UI with XML & Jetpack Compose", "detail": "Layouts, RecyclerView, Navigation Component"},
            {"title": "Architecture Patterns (MVVM/MVI)", "detail": "ViewModel, LiveData, Room, Hilt DI"},
            {"title": "Firebase & REST APIs", "detail": "Auth, Firestore, Cloud Functions, Retrofit"},
            {"title": "Build & Publish 2 Android Apps", "detail": "Publish on Play Store, implement analytics"},
            {"title": "Performance & Testing", "detail": "Unit testing, UI testing, memory profiling"},
        ],
        "recs": [
            {"title": "Android Basics in Kotlin (Google)", "meta": "developer.android.com · 2 months · Free"},
            {"title": "Jetpack Compose Camp", "meta": "Google · 1 month · Free"},
            {"title": "Philipp Lackner YouTube Channel", "meta": "YouTube · Self-paced · Free"},
            {"title": "Flutter Complete 2024 Bootcamp", "meta": "Udemy · 3 months · ₹499"},
            {"title": "Build a Real-World Android App", "meta": "GitHub Project · 4 weeks · Free"},
        ],
    },
    "Cybersecurity": {
        "core_skills": ["Networking", "Linux", "Python", "Ethical Hacking", "Penetration Testing",
                        "Cryptography", "SIEM", "Vulnerability Assessment", "Wireshark", "Metasploit", "OSINT"],
        "recommended_certs": [
            {"name": "CompTIA Security+", "meta": "CompTIA · Beginner · $392", "status": "priority"},
            {"name": "Certified Ethical Hacker (CEH)", "meta": "EC-Council · Intermediate · $500", "status": "priority"},
            {"name": "Google Cybersecurity Certificate", "meta": "Coursera · Beginner · Free audit", "status": "recommended"},
            {"name": "eJPT by eLearnSecurity", "meta": "INE · Beginner · $200", "status": "recommended"},
            {"name": "TryHackMe SOC Level 1", "meta": "TryHackMe · Beginner · Free", "status": "priority"},
        ],
        "roles": ["Security Analyst", "Penetration Tester", "Ethical Hacker", "SOC Analyst", "Security Engineer"],
        "domains": ["Networking & Protocols", "Linux & Shell", "Ethical Hacking", "Cryptography", "Incident Response"],
        "roadmap": [
            {"title": "Networking Fundamentals (TCP/IP, OSI)", "detail": "Subnetting, protocols, DNS, firewalls"},
            {"title": "Linux & Command Line Mastery", "detail": "File permissions, processes, log analysis, bash scripting"},
            {"title": "TryHackMe & HackTheBox", "detail": "Hands-on CTF challenges, web hacking, privilege escalation"},
            {"title": "Ethical Hacking & Penetration Testing", "detail": "Reconnaissance, exploitation, post-exploitation, reporting"},
            {"title": "Get CompTIA Security+ Certified", "detail": "Industry-standard entry-level security certification"},
            {"title": "Specialize: SOC / Pen Testing", "detail": "SIEM tools (Splunk), threat hunting, incident response"},
        ],
        "recs": [
            {"title": "Google Cybersecurity Certificate", "meta": "Coursera · 6 months · Free audit"},
            {"title": "TryHackMe Learning Paths", "meta": "tryhackme.com · Self-paced · Free/Pro"},
            {"title": "CompTIA Security+ Study Guide", "meta": "Professor Messer · 2 months · Free"},
            {"title": "The Cyber Mentor (TCM Security)", "meta": "YouTube/TCM · 3 months · Free/Paid"},
            {"title": "Build a Home Lab for Practice", "meta": "Self-hosted · 2 weeks · Free"},
        ],
    },
    "Cloud Computing": {
        "core_skills": ["AWS", "Azure", "GCP", "Docker", "Kubernetes", "Terraform", "Linux",
                        "Networking", "Python", "CI/CD", "Serverless", "IAM & Security"],
        "recommended_certs": [
            {"name": "AWS Cloud Practitioner", "meta": "Amazon · Beginner · $100", "status": "priority"},
            {"name": "AWS Solutions Architect Associate", "meta": "Amazon · Intermediate · $150", "status": "priority"},
            {"name": "Google Cloud Associate Engineer", "meta": "Google · Intermediate · $200", "status": "recommended"},
            {"name": "Azure AZ-900 Fundamentals", "meta": "Microsoft · Beginner · $165", "status": "recommended"},
            {"name": "HashiCorp Terraform Associate", "meta": "HashiCorp · Intermediate · $70", "status": "recommended"},
        ],
        "roles": ["Cloud Engineer", "Cloud Architect", "DevOps Engineer", "Solutions Architect", "Cloud Security Engineer"],
        "domains": ["AWS/Azure/GCP", "Networking & VPC", "Containers & K8s", "IAM & Security", "Cost Optimization"],
        "roadmap": [
            {"title": "Cloud Fundamentals (AWS/GCP/Azure)", "detail": "Core services: compute, storage, networking, IAM"},
            {"title": "Networking & Security in Cloud", "detail": "VPCs, subnets, security groups, load balancers"},
            {"title": "Infrastructure as Code (Terraform)", "detail": "Provision cloud resources declaratively"},
            {"title": "Containers & Kubernetes on Cloud", "detail": "EKS/GKE/AKS, Helm, Ingress controllers"},
            {"title": "Get AWS Solutions Architect Certified", "detail": "Most valuable cloud certification for placement"},
            {"title": "Build Cloud-Native Applications", "detail": "Microservices, serverless, CI/CD pipelines on cloud"},
        ],
        "recs": [
            {"title": "AWS Cloud Practitioner Essentials", "meta": "AWS Skill Builder · 6 hours · Free"},
            {"title": "Stephane Maarek AWS Courses", "meta": "Udemy · 3 months · ₹499"},
            {"title": "A Cloud Guru (ACG)", "meta": "acloudguru.com · 3 months · Paid"},
            {"title": "TechWorld with Nana (DevOps/Cloud)", "meta": "YouTube · 2 months · Free"},
            {"title": "Deploy a 3-Tier App on AWS", "meta": "AWS Project · 3 weeks · Free"},
        ],
    },
}

# ── Helper functions ─────────────────────────────────────────────────────────

def _normalize_domain(raw: str) -> str:
    raw = (raw or "").strip().lower()
    mapping = {
        "data science": "Data Science / ML",
        "ml": "Data Science / ML",
        "machine learning": "Data Science / ML",
        "full stack": "Full Stack Web Dev",
        "web dev": "Full Stack Web Dev",
        "web": "Full Stack Web Dev",
        "backend": "Backend / DevOps",
        "devops": "Backend / DevOps",
        "android": "Android / Mobile Dev",
        "mobile": "Android / Mobile Dev",
        "cyber": "Cybersecurity",
        "security": "Cybersecurity",
        "cloud": "Cloud Computing",
    }
    for key, val in mapping.items():
        if key in raw:
            return val
    for k in DOMAIN_DATA:
        if k.lower() in raw:
            return k
    return "Data Science / ML"

def _parse_skills(skills_str: str) -> list[str]:
    if not skills_str:
        return []
    return [s.strip() for s in skills_str.replace('\n', ',').split(',') if s.strip()]

def _call_openrouter_ai(prompt: str, system_prompt: str = "You are an expert AI Career and Placement Advisor. Return clean, valid JSON only.") -> dict | None:
    """Make a live call to OpenRouter AI with fast fallback."""
    if not API_KEY:
        return None

    # Fast free model on OpenRouter with quick response
    models = [
        "openrouter/free"
    ]

    for model_name in models:
        try:
            req = urllib.request.Request(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {API_KEY}",
                    "Content-Type": "application/json",
                    "HTTP-Referer": "http://localhost:5000",
                    "X-Title": "SkillMap AI"
                },
                data=json.dumps({
                    "model": model_name,
                    "temperature": 0.2,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": prompt}
                    ]
                }).encode("utf-8")
            )
            with urllib.request.urlopen(req, timeout=4.5) as response:
                payload = json.loads(response.read().decode("utf-8"))
                content = payload["choices"][0]["message"]["content"].strip()
                if "```json" in content:
                    content = content.split("```json")[1].split("```")[0].strip()
                elif "```" in content:
                    content = content.split("```")[1].split("```")[0].strip()
                return json.loads(content)
        except Exception as e:
            # Silent fallback to next model or rule-engine
            continue

    return None

# ── Feature 1: Student Skill Gap Analysis ─────────────────────────────────────

def analyze_student(profile: dict) -> dict:
    """Analyze student profile using Real AI with smart deterministic fallback."""
    name = profile.get("name", "Student") or "Student"
    branch = profile.get("branch", "B.Tech CSE") or "B.Tech CSE"
    domain_raw = profile.get("domain", "Data Science / ML") or "Data Science / ML"
    cgpa_raw = profile.get("cgpa", "7.5") or "7.5"
    skills_raw = profile.get("skills", "") or ""
    projects_raw = profile.get("projects", "") or ""
    certs_raw = profile.get("certifications", "") or ""
    coding_raw = profile.get("coding_activity", "") or ""
    experience_raw = profile.get("experience", "") or ""

    domain_key = _normalize_domain(domain_raw)
    data = DOMAIN_DATA[domain_key]
    known_skills = _parse_skills(skills_raw)
    core_skills = data["core_skills"]

    # Try Live AI Generation first
    ai_prompt = f"""
Student Name: {name}
Branch & Year: {branch}
Target Domain: {domain_key}
CGPA: {cgpa_raw}
Current Skills: {skills_raw}
Projects: {projects_raw}
Certifications: {certs_raw}
Coding Practice: {coding_raw}
Experience: {experience_raw}
Domain Core Skills Benchmark: {', '.join(core_skills)}

Analyze this student for placement readiness in {domain_key}.
Return pure JSON with exact keys:
{{
  "readiness_score": <int between 35 and 95>,
  "readiness_label": "<Placement Ready / Moderately Ready / Needs Development>",
  "best_role": "<best job role matching>",
  "best_role_fit": <int between 50 and 98>,
  "weeks_to_ready": <int estimated weeks between 4 and 30>,
  "summary": "<2-3 detailed sentences giving personalized actionable feedback on readiness>",
  "critical_missing_skills": ["<skill1>", "<skill2>", "<skill3>"],
  "weak_skills": ["<skill1>", "<skill2>"]
}}
"""
    ai_result = _call_openrouter_ai(ai_prompt)

    # Calculate baseline tags and scores
    known_lower = [s.lower() for s in known_skills]
    gap_tags = []
    for skill in core_skills:
        skill_l = skill.lower()
        if any(skill_l in k or k in skill_l for k in known_lower):
            gap_tags.append({"skill": skill, "type": "strong"})
        elif ai_result and skill in ai_result.get("weak_skills", []):
            gap_tags.append({"skill": skill, "type": "weak"})
        else:
            partial = any(skill_l[:4] in k or k[:4] in skill_l for k in known_lower if len(k) >= 4)
            gap_tags.append({"skill": skill, "type": "weak" if partial else "missing"})

    missing_skills = [t["skill"] for t in gap_tags if t["type"] == "missing"]
    weak_skills = [t["skill"] for t in gap_tags if t["type"] == "weak"]

    # Use AI insights if available, else smart calculation
    if ai_result and "readiness_score" in ai_result:
        readiness_score = int(ai_result["readiness_score"])
        readiness_label = ai_result.get("readiness_label", "Moderately Ready")
        best_role = ai_result.get("best_role", data["roles"][0])
        best_role_fit = int(ai_result.get("best_role_fit", 80))
        weeks = int(ai_result.get("weeks_to_ready", 12))
        summary = ai_result.get("summary", "")
        is_ai_powered = True
    else:
        # Smart rule-based calculation fallback
        match_ratio = sum(1 for t in gap_tags if t["type"] == "strong") / max(len(core_skills), 1)
        try:
            cgpa_val = float(cgpa_raw)
            cgpa_f = (cgpa_val / 100) if cgpa_val > 10 else (cgpa_val / 10)
        except Exception:
            cgpa_f = 0.7
        base_calc = match_ratio * 55 + cgpa_f * 25 + (10 if len(projects_raw) > 15 else 0) + (5 if certs_raw else 0)
        readiness_score = min(max(round(base_calc), 35), 92)
        if readiness_score >= 75:
            readiness_label = "Placement Ready"
            weeks = 6
        elif readiness_score >= 55:
            readiness_label = "Moderately Ready"
            weeks = 14
        else:
            readiness_label = "Needs Development"
            weeks = 24
        best_role = data["roles"][0] if readiness_score >= 55 else data["roles"][-1]
        best_role_fit = min(readiness_score + 8, 96)
        summary = (
            f"{name} demonstrates {readiness_label.lower()} status for {domain_key}. "
            f"The profile shows solid foundational potential with {len(known_skills)} identified skills, "
            f"while requiring focused preparation across {len(missing_skills)} core domain areas over {weeks} weeks."
        )
        is_ai_powered = False

    critical_gaps = [
        {"skill": s, "reason": "High-frequency requirement in target domain technical interviews"}
        for s in missing_skills[:4]
    ]
    weak_gaps = [
        {"skill": s, "reason": "Foundational knowledge present; hands-on implementation needed"}
        for s in weak_skills[:3]
    ]

    domain_scores = []
    for d in data["domains"]:
        d_score = min(max(readiness_score + random.randint(-12, 12), 30), 96)
        domain_scores.append({"domain": d, "score": d_score})

    roadmap_raw = data["roadmap"]
    roadmap = []
    done_count = max(0, min(int(readiness_score / 100 * len(roadmap_raw)), len(roadmap_raw) - 1))
    for i, step in enumerate(roadmap_raw):
        status = "done" if i < done_count else ("current" if i == done_count else "todo")
        roadmap.append({"title": step["title"], "detail": step["detail"], "status": status})

    return {
        "name": name,
        "branch": branch,
        "domain": domain_key,
        "readiness_score": readiness_score,
        "readiness_label": readiness_label,
        "total_gaps": len(missing_skills) + len(weak_skills),
        "critical_gaps_count": len(critical_gaps),
        "best_role": best_role,
        "best_role_fit": best_role_fit,
        "weeks_to_ready": weeks,
        "summary": summary,
        "domain_scores": domain_scores,
        "gap_tags": gap_tags,
        "critical_gaps": critical_gaps,
        "weak_gaps": weak_gaps,
        "recommendations": data["recs"],
        "roadmap": roadmap,
        "certifications": data["recommended_certs"],
        "ai_powered": is_ai_powered
    }

# ── Feature 2: Company & Job Description Analyzer ─────────────────────────────

def analyze_company_gap(data: dict) -> dict:
    """
    Analyzes student gap for a specific company or job posting from LinkedIn / careers.
    Evaluates requirements vs student skills and provides tailored interview guidance.
    """
    company = data.get("company", "").strip() or "Target Tech Company"
    role = data.get("role", "").strip() or "Software Engineer"
    job_url = data.get("job_url", "").strip()
    job_desc = data.get("job_desc", "").strip()
    student_skills = data.get("skills", "").strip()
    student_projects = data.get("projects", "").strip()
    cgpa = data.get("cgpa", "7.5")

    ai_prompt = f"""
Analyze how well a college student qualifies for this specific job at {company}.
Use simple, clear, student-friendly language. Avoid overly complex technical jargon.

Target Company: {company}
Target Role: {role}
LinkedIn / Job Link: {job_url}
Job Description & Requirements:
\"\"\"
{job_desc if job_desc else 'Standard industry requirements for ' + role + ' at ' + company}
\"\"\"

Student Profile:
- Skills: {student_skills}
- Projects: {student_projects}
- CGPA: {cgpa}

Return clean, simplified JSON with these exact keys:
{{
  "match_score": <int between 35 and 95 representing % fit for {company}>,
  "match_status": "<Ready to Apply / Competitive with Gaps / Needs 3-4 Weeks Prep>",
  "summary_simple": "<2 short sentences in plain English explaining student's current standing for {company}>",
  "company_focus": "<1 simple sentence on what {company} looks for most, e.g. problem solving and coding basics>",
  "matching_skills": ["<skill1>", "<skill2>", "<skill3>"],
  "missing_skills": [
    {{"skill": "<missing skill 1>", "importance": "High Priority", "why": "<1 short sentence why {company} asks for this in interviews>"}},
    {{"skill": "<missing skill 2>", "importance": "Recommended", "why": "<1 short sentence explanation>"}}
  ],
  "resume_tips": [
    "<Short actionable tip 1 on what project to add to resume>",
    "<Short actionable tip 2 on GitHub or practical proof>",
    "<Short actionable tip 3 on keywords to pass resume screening>"
  ],
  "interview_rounds": [
    {{"round": "Round 1: Online Coding Test", "focus": "Basic problem solving, coding speed & aptitude"}},
    {{"round": "Round 2: Technical Interview", "focus": "Questions on your projects, core skills & fundamentals"}},
    {{"round": "Round 3: HR & Managerial", "focus": "Teamwork, communication & why you want to join {company}"}}
  ],
  "action_plan_30_days": [
    {{"day_range": "Days 1 to 10", "phase": "Learn Missing Basics", "task": "<clear action step>"}},
    {{"day_range": "Days 11 to 20", "phase": "Solve Company Questions", "task": "<clear action step>"}},
    {{"day_range": "Days 21 to 30", "phase": "Mock Tests & Resume Polish", "task": "<clear action step>"}}
  ],
  "verdict": "<1 encouraging sentence giving honest advice on cracking {company}>"
}}
"""
    ai_result = _call_openrouter_ai(ai_prompt)

    if ai_result and "match_score" in ai_result:
        ai_result["ai_powered"] = True
        ai_result["company"] = company
        ai_result["role"] = role
        if "resume_tips" not in ai_result or not ai_result["resume_tips"]:
            ai_result["resume_tips"] = [
                f"Add at least one complete project relevant to {company}'s tech stack on your resume.",
                "Highlight measurable outcomes (e.g. 'improved speed by 20%', 'built for 100+ users').",
                f"Include keywords from {role} job description in your resume skills section."
            ]
        return ai_result

    # High quality fallback if offline
    parsed_skills = _parse_skills(student_skills)
    skill_lower = [s.lower() for s in parsed_skills]
    standard_reqs = ["Data Structures & Algorithms", "System Design", "SQL & Database Basics", "Git & GitHub", "Web Fundamentals"]
    matched = [s for s in parsed_skills if any(s.lower() in req.lower() or req.lower() in s.lower() for req in standard_reqs)] or parsed_skills[:3]
    missing = [req for req in standard_reqs if not any(req.lower() in s.lower() for s in skill_lower)]

    calc_score = min(max(48 + len(matched) * 10 + (8 if len(student_projects) > 10 else 0), 40), 88)
    status = "Ready to Apply" if calc_score >= 75 else ("Competitive with Gaps" if calc_score >= 58 else "Needs 3-4 Weeks Prep")

    return {
        "company": company,
        "role": role,
        "match_score": calc_score,
        "match_status": status,
        "summary_simple": f"You have {len(matched)} good foundational skills matching {company}. Working on the {len(missing)} missing skills will make you competitive for this role.",
        "company_focus": f"{company} mainly tests core programming basics, data structures, and how well you can build projects.",
        "matching_skills": matched if matched else ["Core Programming", "Basic Computer Science"],
        "missing_skills": [
            {"skill": m, "importance": "High Priority", "why": f"Frequently tested in {company}'s technical interview round"}
            for m in missing[:3]
        ],
        "resume_tips": [
            f"Add a live deployed project relevant to {role} on your resume with a working GitHub link.",
            "Write 3 clear bullet points for each project showing what tools you used and what you built.",
            f"Make sure {company}'s primary required skills are prominently listed at the top of your resume."
        ],
        "interview_rounds": [
            {"round": "Round 1: Online Coding Test", "focus": "Coding problems on arrays, strings, loops, and basic aptitude"},
            {"round": "Round 2: Technical Interview", "focus": f"Explaining your projects, coding live on screen, and CS fundamentals asked at {company}"},
            {"round": "Round 3: HR & Managerial", "focus": f"Questions on teamwork, communication, and why you want to work at {company}"}
        ],
        "action_plan_30_days": [
            {"day_range": "Days 1 to 10", "phase": "Learn Missing Basics", "task": f"Focus on mastering {missing[0] if missing else 'Data Structures'} through simple video tutorials and practice."},
            {"day_range": "Days 11 to 20", "phase": "Solve Company Questions", "task": f"Practice top 25 interview coding questions asked at {company} on LeetCode or HackerRank."},
            {"day_range": "Days 21 to 30", "phase": "Mock Tests & Resume Polish", "task": "Do 2 mock interviews with a friend, refine your resume bullet points, and apply directly."}
        ],
        "verdict": f"You have a solid start with a {calc_score}% match. Spend 3 to 4 weeks on the missing skills and you will stand a great chance at {company}.",
        "ai_powered": False
    }
