import streamlit as st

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
        background: linear-gradient(135deg, #0f172a, #1e1b4b, #312e81);
        color: white;
    }

    .main-title {
        font-size: 55px;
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
        border-radius: 22px;
        padding: 28px;
        border: 1px solid rgba(255, 255, 255, 0.18);
        box-shadow: 0 8px 32px rgba(0,0,0,0.35);
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }

    .career-card {
        background: linear-gradient(135deg, rgba(59,130,246,0.25), rgba(168,85,247,0.25));
        border-radius: 18px;
        padding: 18px;
        margin-bottom: 15px;
        border: 1px solid rgba(255,255,255,0.18);
        box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    }

    .career-title {
        font-size: 21px;
        font-weight: 800;
        color: #ffffff;
    }

    .section-title {
        font-size: 30px;
        font-weight: 800;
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
        font-weight: 600;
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
        font-weight: 700;
        margin-top: 20px;
    }

    div.stButton > button {
        width: 100%;
        height: 55px;
        border-radius: 18px;
        border: none;
        background: linear-gradient(90deg, #38bdf8, #8b5cf6, #ec4899);
        color: white;
        font-size: 18px;
        font-weight: 800;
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
        font-weight: 600 !important;
    }

    .stTextInput input, .stTextArea textarea {
        border-radius: 14px;
    }

    div[data-baseweb="select"] {
        border-radius: 14px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown('<div class="main-title">🎓 CareerGuide AI</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">A futuristic career recommendation chatbot for students</div>',
    unsafe_allow_html=True
)


# ---------------- RECOMMENDATION LOGIC ----------------
def recommend_career(subject, interests, work_style):
    careers = []
    courses = []
    skills_to_improve = []
    reason = ""
    personality = ""

    if subject == "Computer / ICT" or "Programming" in interests or "Analyzing data" in interests:
        careers = [
            "Software Developer",
            "Data Analyst",
            "Cybersecurity Specialist",
            "Web Developer"
        ]
        courses = [
            "Computer Science",
            "Information Technology",
            "Software Engineering",
            "Data Science"
        ]
        skills_to_improve = [
            "Programming",
            "Problem-solving",
            "Database management",
            "Web development",
            "Cybersecurity basics"
        ]
        reason = "You seem interested in technology, computers, programming, or data."
        personality = "Tech Explorer 💻"

    elif subject == "Science" or "Science experiments" in interests or "Health care" in interests:
        careers = [
            "Nurse",
            "Medical Technologist",
            "Pharmacist",
            "Laboratory Scientist"
        ]
        courses = [
            "Nursing",
            "Medical Technology",
            "Pharmacy",
            "Biology"
        ]
        skills_to_improve = [
            "Observation",
            "Scientific thinking",
            "Patience",
            "Attention to detail",
            "Communication"
        ]
        reason = "You seem interested in science, health, and helping people."
        personality = "Science Helper 🧪"

    elif subject == "Business" or "Business" in interests or work_style == "Business work":
        careers = [
            "Entrepreneur",
            "Accountant",
            "Marketing Specialist",
            "Business Manager"
        ]
        courses = [
            "Business Administration",
            "Accountancy",
            "Marketing",
            "Entrepreneurship"
        ]
        skills_to_improve = [
            "Leadership",
            "Communication",
            "Financial literacy",
            "Decision-making",
            "Marketing skills"
        ]
        reason = "You seem interested in business, management, or entrepreneurship."
        personality = "Future Boss 📈"

    elif subject == "Arts" or "Designing" in interests or work_style == "Creative work":
        careers = [
            "Graphic Designer",
            "Multimedia Artist",
            "UI/UX Designer",
            "Animator"
        ]
        courses = [
            "Multimedia Arts",
            "Fine Arts",
            "Graphic Design",
            "Information Technology"
        ]
        skills_to_improve = [
            "Creativity",
            "Design tools",
            "Color theory",
            "Digital editing",
            "Portfolio building"
        ]
        reason = "You seem interested in creativity, design, and visual work."
        personality = "Creative Visionary 🎨"

    elif "Teaching" in interests or subject == "English" or subject == "Social Studies":
        careers = [
            "Teacher",
            "Guidance Counselor",
            "Writer",
            "Public Speaker"
        ]
        courses = [
            "Education",
            "Psychology",
            "Communication",
            "English"
        ]
        skills_to_improve = [
            "Public speaking",
            "Writing",
            "Patience",
            "Leadership",
            "Communication"
        ]
        reason = "You seem interested in teaching, communication, or helping students learn."
        personality = "Future Mentor 🗣️"

    elif subject == "Technology / Engineering" or "Building things" in interests or work_style == "Hands-on practical work":
        careers = [
            "Civil Engineer",
            "Electrical Engineer",
            "Mechanical Engineer",
            "Architect"
        ]
        courses = [
            "Civil Engineering",
            "Electrical Engineering",
            "Mechanical Engineering",
            "Architecture"
        ]
        skills_to_improve = [
            "Math skills",
            "Technical drawing",
            "Problem-solving",
            "Project planning",
            "Critical thinking"
        ]
        reason = "You seem interested in building, designing, and solving technical problems."
        personality = "Problem Builder 🏗️"

    else:
        careers = [
            "General Career Explorer",
            "Customer Service Specialist",
            "Office Staff",
            "Project Assistant"
        ]
        courses = [
            "General Education",
            "Business Administration",
            "Communication",
            "Information Technology"
        ]
        skills_to_improve = [
            "Communication",
            "Basic computer skills",
            "Teamwork",
            "Time management",
            "Confidence"
        ]
        reason = "Your answers are general, so these careers can match different interests."
        personality = "Career Explorer 🌟"

    return careers, courses, skills_to_improve, reason, personality


# ---------------- MAIN CHATBOT FORM ----------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown("## 🧠 Tell CareerGuide AI about yourself")

name = st.text_input("👤 Enter your name:")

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

interests = st.multiselect(
    "✨ What are your interests?",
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

button = st.button("🚀 Generate My Career Path")

st.markdown('</div>', unsafe_allow_html=True)


# ---------------- RESULT SECTION ----------------
if button:
    if name.strip() == "":
        st.markdown(
            '<div class="warning-box">⚠️ Please enter your name first.</div>',
            unsafe_allow_html=True
        )

    elif favorite_subject == "Select one":
        st.markdown(
            '<div class="warning-box">⚠️ Please select your favorite subject.</div>',
            unsafe_allow_html=True
        )

    elif len(interests) == 0:
        st.markdown(
            '<div class="warning-box">⚠️ Please choose at least one interest.</div>',
            unsafe_allow_html=True
        )

    else:
        careers, courses, skills_to_improve, reason, personality = recommend_career(
            favorite_subject,
            interests,
            work_style
        )

        st.markdown(
            f'<div class="success-box">✅ Hello, {name}! CareerGuide AI created your career path.</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f'<div class="section-title">🌟 Your Career Personality: {personality}</div>',
            unsafe_allow_html=True
        )

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 💡 Why this fits you")
        st.write(reason)

        if skills.strip() != "":
            st.markdown("### 🛠️ Skills you already have")
            st.write(skills)
        st.markdown('</div>', unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### 🚀 Recommended Careers")
            for career in careers:
                st.markdown(
                    f"""
                    <div class="career-card">
                        <div class="career-title">✅ {career}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
            st.markdown('</div>', unsafe_allow_html=True)

        with col2:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### 📘 Recommended Courses")
            for course in courses:
                st.markdown(
                    f'<span class="badge">📘 {course}</span>',
                    unsafe_allow_html=True
                )
            st.markdown('</div>', unsafe_allow_html=True)

        with col3:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown("### ⭐ Skills to Improve")
            for skill in skills_to_improve:
                st.markdown(
                    f'<span class="badge">⭐ {skill}</span>',
                    unsafe_allow_html=True
                )
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🗺️ Simple Career Roadmap")
        st.write("1. Learn the basic skills related to your recommended career.")
        st.write("2. Watch beginner tutorials or take free online lessons.")
        st.write("3. Create small projects to practice.")
        st.write("4. Build a portfolio or collection of your works.")
        st.write("5. Ask advice from teachers, parents, or career counselors.")
        st.markdown('</div>', unsafe_allow_html=True)

        st.info(
            "Reminder: This is only a guide. You should still ask advice from teachers, "
            "parents, or career counselors before choosing a course or career."
        )


# ---------------- FOOTER ----------------
st.markdown(
    '<div class="footer">CareerGuide AI © 2026 | Built with Python and Streamlit</div>',
    unsafe_allow_html=True
)