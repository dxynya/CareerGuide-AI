import streamlit as st
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CareerGuide AI",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top left, #1e1b4b, #0f172a 45%, #020617);
        color: white;
    }

    .main-title {
        font-size: 58px;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #38bdf8, #a78bfa, #f472b6);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        font-size: 20px;
        color: #cbd5e1;
        margin-bottom: 30px;
    }

    .glass-card {
        background: rgba(255, 255, 255, 0.08);
        border-radius: 24px;
        padding: 28px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        box-shadow: 0 8px 32px rgba(0,0,0,0.35);
        backdrop-filter: blur(10px);
        margin-bottom: 22px;
    }

    .mini-card {
        background: rgba(15, 23, 42, 0.72);
        border-radius: 18px;
        padding: 20px;
        border: 1px solid rgba(148, 163, 184, 0.3);
        margin-bottom: 15px;
    }

    .career-card {
        background: linear-gradient(135deg, rgba(14,165,233,0.20), rgba(168,85,247,0.22));
        border-radius: 20px;
        padding: 22px;
        margin-bottom: 18px;
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 4px 20px rgba(0,0,0,0.28);
    }

    .career-title {
        font-size: 25px;
        font-weight: 900;
        color: #ffffff;
        margin-bottom: 8px;
    }

    .match-score {
        font-size: 35px;
        font-weight: 900;
        color: #67e8f9;
    }

    .section-title {
        font-size: 30px;
        font-weight: 900;
        color: #e0f2fe;
        margin-top: 20px;
        margin-bottom: 15px;
    }

    .badge {
        display: inline-block;
        background: rgba(56,189,248,0.18);
        color: #e0f2fe;
        border: 1px solid rgba(125,211,252,0.5);
        padding: 8px 14px;
        border-radius: 999px;
        margin: 5px;
        font-weight: 700;
    }

    .pink-badge {
        display: inline-block;
        background: rgba(236,72,153,0.18);
        color: #fbcfe8;
        border: 1px solid rgba(244,114,182,0.5);
        padding: 8px 14px;
        border-radius: 999px;
        margin: 5px;
        font-weight: 700;
    }

    .green-badge {
        display: inline-block;
        background: rgba(34,197,94,0.18);
        color: #bbf7d0;
        border: 1px solid rgba(74,222,128,0.5);
        padding: 8px 14px;
        border-radius: 999px;
        margin: 5px;
        font-weight: 700;
    }

    .warning-box {
        background: rgba(251, 191, 36, 0.15);
        border: 1px solid rgba(251, 191, 36, 0.5);
        border-radius: 15px;
        padding: 15px;
        color: #fde68a;
        font-weight: 700;
    }

    .success-box {
        background: rgba(34, 197, 94, 0.15);
        border: 1px solid rgba(34, 197, 94, 0.5);
        border-radius: 15px;
        padding: 15px;
        color: #bbf7d0;
        font-weight: 800;
        margin-top: 20px;
    }

    div.stButton > button {
        width: 100%;
        height: 58px;
        border-radius: 18px;
        border: none;
        background: linear-gradient(90deg, #38bdf8, #8b5cf6, #ec4899);
        color: white;
        font-size: 19px;
        font-weight: 900;
        box-shadow: 0 5px 20px rgba(139,92,246,0.5);
        transition: 0.3s;
    }

    div.stButton > button:hover {
        transform: scale(1.02);
        box-shadow: 0 8px 30px rgba(236,72,153,0.6);
    }

    .footer {
        text-align: center;
        color: #94a3b8;
        margin-top: 40px;
        font-size: 14px;
    }

    label {
        color: #e5e7eb !important;
        font-weight: 700 !important;
    }

    .stTextInput input, .stTextArea textarea {
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown('<div class="main-title">🎓 CareerGuide AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Advanced student career recommendation chatbot with match scoring</div>',
    unsafe_allow_html=True
)


# ---------------- CAREER DATABASE ----------------
career_database = {
    "Software Developer": {
        "keywords": ["Programming", "Solving problems", "Working with computers", "Computer / ICT", "Math"],
        "courses": ["Computer Science", "Information Technology", "Software Engineering"],
        "skills": ["Python", "Java", "Problem-solving", "Database", "Web development"],
        "difficulty": "Medium to Hard",
        "salary": "High potential",
        "description": "Builds apps, websites, software systems, and digital tools."
    },
    "Data Analyst": {
        "keywords": ["Analyzing data", "Math", "Solving problems", "Computer / ICT", "Research work"],
        "courses": ["Data Science", "Statistics", "Information Technology", "Computer Science"],
        "skills": ["Excel", "Python", "SQL", "Data visualization", "Statistics"],
        "difficulty": "Medium",
        "salary": "High potential",
        "description": "Studies data to find patterns and help organizations make decisions."
    },
    "Cybersecurity Specialist": {
        "keywords": ["Programming", "Solving problems", "Computer / ICT", "Working with computers"],
        "courses": ["Cybersecurity", "Information Technology", "Computer Science"],
        "skills": ["Networking", "Security basics", "Ethical hacking", "Linux", "Problem-solving"],
        "difficulty": "Hard",
        "salary": "Very high potential",
        "description": "Protects computer systems, networks, and data from cyber attacks."
    },
    "UI/UX Designer": {
        "keywords": ["Designing", "Creative work", "Arts", "Computer / ICT", "Communication"],
        "courses": ["Multimedia Arts", "Information Technology", "Graphic Design"],
        "skills": ["Figma", "Design thinking", "Color theory", "Wireframing", "User research"],
        "difficulty": "Medium",
        "salary": "Medium to high potential",
        "description": "Designs user-friendly apps, websites, and digital experiences."
    },
    "Teacher": {
        "keywords": ["Teaching", "Helping people", "English", "Social Studies", "Communication"],
        "courses": ["Education", "English", "Psychology", "Communication"],
        "skills": ["Public speaking", "Patience", "Lesson planning", "Communication", "Leadership"],
        "difficulty": "Medium",
        "salary": "Stable potential",
        "description": "Helps students learn, grow, and understand different subjects."
    },
    "Nurse": {
        "keywords": ["Health care", "Helping people", "Science", "Working with people"],
        "courses": ["Nursing", "Biology", "Health Science"],
        "skills": ["Patient care", "Communication", "Observation", "Empathy", "Attention to detail"],
        "difficulty": "Hard",
        "salary": "Stable to high potential",
        "description": "Provides care to patients and supports doctors in medical settings."
    },
    "Business Manager": {
        "keywords": ["Business", "Business work", "Communication", "Solving problems", "Working with people"],
        "courses": ["Business Administration", "Management", "Marketing"],
        "skills": ["Leadership", "Decision-making", "Communication", "Planning", "Financial literacy"],
        "difficulty": "Medium",
        "salary": "High potential",
        "description": "Leads teams, manages operations, and helps businesses grow."
    },
    "Entrepreneur": {
        "keywords": ["Business", "Creative work", "Solving problems", "Communication"],
        "courses": ["Entrepreneurship", "Business Administration", "Marketing"],
        "skills": ["Creativity", "Risk-taking", "Marketing", "Leadership", "Financial planning"],
        "difficulty": "Hard",
        "salary": "Unlimited potential",
        "description": "Starts and manages a business based on an idea or opportunity."
    },
    "Civil Engineer": {
        "keywords": ["Technology / Engineering", "Building things", "Math", "Hands-on practical work"],
        "courses": ["Civil Engineering", "Architecture", "Engineering Technology"],
        "skills": ["Math", "Technical drawing", "Project planning", "Problem-solving", "Critical thinking"],
        "difficulty": "Hard",
        "salary": "High potential",
        "description": "Designs and builds infrastructure like roads, bridges, and buildings."
    },
    "Graphic Designer": {
        "keywords": ["Designing", "Arts", "Creative work", "Communication"],
        "courses": ["Graphic Design", "Multimedia Arts", "Fine Arts"],
        "skills": ["Canva", "Photoshop", "Creativity", "Branding", "Color theory"],
        "difficulty": "Easy to Medium",
        "salary": "Medium potential",
        "description": "Creates visual designs for brands, posters, social media, and advertisements."
    }
}


# ---------------- FUNCTIONS ----------------
def calculate_match(subject, interests, work_style):
    user_answers = [subject, work_style] + interests
    results = []

    for career, data in career_database.items():
        score = 0

        for answer in user_answers:
            if answer in data["keywords"]:
                score += 1

        percentage = int((score / len(data["keywords"])) * 100)

        if percentage > 100:
            percentage = 100

        results.append({
            "career": career,
            "score": percentage,
            "courses": data["courses"],
            "skills": data["skills"],
            "difficulty": data["difficulty"],
            "salary": data["salary"],
            "description": data["description"]
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)
    return results[:3]


def get_personality(subject, interests, work_style):
    if subject == "Computer / ICT" or "Programming" in interests:
        return "Tech Explorer 💻", "You enjoy technology, systems, and digital problem-solving."
    elif "Designing" in interests or subject == "Arts":
        return "Creative Visionary 🎨", "You enjoy creativity, visuals, and expressing ideas."
    elif "Helping people" in interests or "Health care" in interests:
        return "Human Helper 🤝", "You like supporting people and making a positive impact."
    elif "Business" in interests or work_style == "Business work":
        return "Future Leader 📈", "You are interested in leadership, planning, and opportunities."
    elif "Building things" in interests:
        return "Problem Builder 🏗️", "You enjoy creating, fixing, and building practical solutions."
    else:
        return "Career Explorer 🌟", "You are still exploring different possible career paths."


def create_report(name, grade_level, subject, interests, skills, work_style, personality, explanation, top_results):
    report = f"""
CAREERGUIDE AI RESULT REPORT
Generated on: {datetime.now().strftime("%B %d, %Y - %I:%M %p")}

Student Name: {name}
Grade/Year Level: {grade_level}
Favorite Subject: {subject}
Preferred Work Style: {work_style}

Interests:
{", ".join(interests)}

Current Skills:
{skills if skills.strip() else "No skills entered"}

Career Personality:
{personality}

Personality Explanation:
{explanation}

TOP CAREER RECOMMENDATIONS:
"""

    for index, item in enumerate(top_results, start=1):
        report += f"""

{index}. {item["career"]}
Match Score: {item["score"]}%
Description: {item["description"]}
Difficulty Level: {item["difficulty"]}
Salary Potential: {item["salary"]}
Recommended Courses: {", ".join(item["courses"])}
Skills to Improve: {", ".join(item["skills"])}
"""

    report += """

Reminder:
This result is only a guide. Students should still ask advice from teachers, parents,
or career counselors before choosing a course or career.
"""
    return report


# ---------------- MAIN FORM ----------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("## 🧠 Student Career Quiz")

colA, colB = st.columns(2)

with colA:
    name = st.text_input("👤 Enter your name:")
    grade_level = st.selectbox(
        "🎒 What is your grade/year level?",
        [
            "Select one",
            "Grade 7",
            "Grade 8",
            "Grade 9",
            "Grade 10",
            "Grade 11",
            "Grade 12",
            "1st Year College",
            "2nd Year College",
            "3rd Year College",
            "4th Year College"
        ]
    )

with colB:
    favorite_subject = st.selectbox(
        "📚 What is your favorite subject?",
        [
            "Select one",
            "Computer / ICT",
            "Science",
            "Math",
            "English",
            "Business",
            "Arts",
            "Social Studies",
            "Technology / Engineering"
        ]
    )

    work_style = st.radio(
        "💼 What type of work do you prefer?",
        [
            "Working with computers",
            "Working with people",
            "Creative work",
            "Business work",
            "Research work",
            "Hands-on practical work"
        ]
    )

interests = st.multiselect(
    "✨ Choose your interests:",
    [
        "Programming",
        "Designing",
        "Helping people",
        "Solving problems",
        "Business",
        "Teaching",
        "Writing",
        "Science experiments",
        "Building things",
        "Analyzing data",
        "Health care",
        "Communication"
    ]
)

skills = st.text_area("🛠️ What skills do you already have?")

confidence = st.slider(
    "📊 How confident are you in choosing a career right now?",
    0,
    100,
    50
)

button = st.button("🚀 Analyze My Career Path")

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- RESULTS ----------------
if button:
    if name.strip() == "":
        st.markdown('<div class="warning-box">⚠️ Please enter your name first.</div>', unsafe_allow_html=True)

    elif grade_level == "Select one":
        st.markdown('<div class="warning-box">⚠️ Please select your grade/year level.</div>', unsafe_allow_html=True)

    elif favorite_subject == "Select one":
        st.markdown('<div class="warning-box">⚠️ Please select your favorite subject.</div>', unsafe_allow_html=True)

    elif len(interests) == 0:
        st.markdown('<div class="warning-box">⚠️ Please choose at least one interest.</div>', unsafe_allow_html=True)

    else:
        top_results = calculate_match(favorite_subject, interests, work_style)
        personality, explanation = get_personality(favorite_subject, interests, work_style)

        st.markdown(
            f'<div class="success-box">✅ Analysis complete! Hello, {name}. CareerGuide AI found your best career matches.</div>',
            unsafe_allow_html=True
        )

        # PROFILE SUMMARY
        st.markdown('<div class="section-title">👤 Student Profile Summary</div>', unsafe_allow_html=True)

        profile_col1, profile_col2, profile_col3 = st.columns(3)

        with profile_col1:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.metric("Grade/Year Level", grade_level)
            st.markdown('</div>', unsafe_allow_html=True)

        with profile_col2:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.metric("Favorite Subject", favorite_subject)
            st.markdown('</div>', unsafe_allow_html=True)

        with profile_col3:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.metric("Career Confidence", f"{confidence}%")
            st.markdown('</div>', unsafe_allow_html=True)

        # PERSONALITY
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown(f"## 🌟 Career Personality: {personality}")
        st.write(explanation)

        st.markdown("### Your Interests")
        for interest in interests:
            st.markdown(f'<span class="badge">{interest}</span>', unsafe_allow_html=True)

        if skills.strip():
            st.markdown("### Skills You Already Have")
            st.write(skills)

        st.markdown('</div>', unsafe_allow_html=True)

        # TOP CAREERS
        st.markdown('<div class="section-title">🏆 Top 3 Career Matches</div>', unsafe_allow_html=True)

        for index, item in enumerate(top_results, start=1):
            st.markdown('<div class="career-card">', unsafe_allow_html=True)

            c1, c2 = st.columns([2, 1])

            with c1:
                st.markdown(f'<div class="career-title">#{index} {item["career"]}</div>', unsafe_allow_html=True)
                st.write(item["description"])

                st.markdown("### Recommended Courses")
                for course in item["courses"]:
                    st.markdown(f'<span class="green-badge">📘 {course}</span>', unsafe_allow_html=True)

                st.markdown("### Skills to Improve")
                for skill in item["skills"]:
                    st.markdown(f'<span class="badge">⭐ {skill}</span>', unsafe_allow_html=True)

            with c2:
                st.markdown(f'<div class="match-score">{item["score"]}%</div>', unsafe_allow_html=True)
                st.write("Career Match")

                st.markdown(f'<span class="pink-badge">Difficulty: {item["difficulty"]}</span>', unsafe_allow_html=True)
                st.markdown(f'<span class="green-badge">Salary: {item["salary"]}</span>', unsafe_allow_html=True)

                st.progress(item["score"] / 100)

            st.markdown('</div>', unsafe_allow_html=True)

        # ROADMAP
        st.markdown('<div class="section-title">🗺️ Personalized Learning Roadmap</div>', unsafe_allow_html=True)

        best_career = top_results[0]

        roadmap1, roadmap2, roadmap3 = st.columns(3)

        with roadmap1:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.markdown("### 1️⃣ Beginner")
            st.write(f"Learn the basics of {best_career['career']}.")
            st.write("Watch beginner tutorials and understand the career role.")
            st.markdown('</div>', unsafe_allow_html=True)

        with roadmap2:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.markdown("### 2️⃣ Practice")
            st.write("Create small activities or projects related to this career.")
            st.write("Practice the recommended skills one by one.")
            st.markdown('</div>', unsafe_allow_html=True)

        with roadmap3:
            st.markdown('<div class="mini-card">', unsafe_allow_html=True)
            st.markdown("### 3️⃣ Portfolio")
            st.write("Save your works, certificates, and projects.")
            st.write("Ask feedback from teachers or mentors.")
            st.markdown('</div>', unsafe_allow_html=True)

        # REPORT DOWNLOAD
        report_text = create_report(
            name,
            grade_level,
            favorite_subject,
            interests,
            skills,
            work_style,
            personality,
            explanation,
            top_results
        )

        st.download_button(
            label="📄 Download My Career Report",
            data=report_text,
            file_name=f"{name}_career_report.txt",
            mime="text/plain"
        )

        st.info(
            "Reminder: This is only a guide. You should still ask advice from teachers, "
            "parents, or career counselors before choosing a course or career."
        )


# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">CareerGuide AI © 2026 | Advanced Streamlit Career Chatbot</div>',
    unsafe_allow_html=True
)