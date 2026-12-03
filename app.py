import streamlit as st
from pathlib import Path
PROFILE_IMAGE = Path("assets") / "Sunlit Portrait Among Greenery.png"


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Jeetesh Gourav | Python & AI/ML Developer",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM MINT THEME + ANIMATIONS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --mint: #10b981;
    --dark-green: #064e3b;
    --light-mint: #d1fae5;
    --text: #183b32;
    --muted: #647b72;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #d1fae5 0%, transparent 30%),
        radial-gradient(circle at 90% 30%, #ccfbf1 0%, transparent 28%),
        linear-gradient(135deg, #f7fffb, #ecfdf5, #f0fdfa);
    color: var(--text);
}

#MainMenu, footer {
    visibility: hidden;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff, #ecfdf5);
    border-right: 1px solid #ccebdd;
}

[data-testid="stSidebar"] * {
    color: #164e3b;
}

/* Hero */

.hero {
    position: relative;
    overflow: hidden;
    padding: 65px 45px;
    border-radius: 28px;
    background: linear-gradient(120deg, #064e3b, #047857, #10b981);
    box-shadow: 0 20px 50px rgba(16, 185, 129, 0.18);
    animation: appear 1s ease;
}

.hero:before {
    content: "";
    position: absolute;
    width: 280px;
    height: 280px;
    border-radius: 50%;
    background: rgba(255,255,255,0.10);
    right: -60px;
    top: -100px;
    animation: float 6s ease-in-out infinite;
}

.hero:after {
    content: "";
    position: absolute;
    width: 170px;
    height: 170px;
    border-radius: 50%;
    background: rgba(255,255,255,0.08);
    right: 180px;
    bottom: -100px;
    animation: float 8s ease-in-out infinite reverse;
}

.hero h1 {
    color: white;
    font-size: clamp(35px, 5vw, 58px);
    font-weight: 900;
    line-height: 1.15;
    margin: 15px 0;
    position: relative;
    z-index: 2;
}

.hero p {
    color: #d1fae5;
    font-size: 17px;
    line-height: 1.8;
    position: relative;
    z-index: 2;
}
/* Animated profile picture */
.profile-wrapper {
    display: flex;
    justify-content: center;

    /* MANUAL POSITION CONTROLS */
    margin-top: 80px;
    margin-left: 20px;
    margin-right: 0px;
    transform: translate(20px, -320px);
}

.profile-frame {
    width: 330px;       /* Picture width */
    height: 330px;      /* Picture height */

    border-radius: 50%;
    padding: 7px;
    position: relative;

    background: linear-gradient(
        135deg,
        #10b981,
        #a7f3d0,
        #047857,
        #6ee7b7
    );

    background-size: 300% 300%;

    animation:
        gradientMove 5s ease infinite,
        profileFloat 4s ease-in-out infinite;

    box-shadow: 0 0 25px rgba(16, 185, 129, 0.35);
}

.profile-frame::before {
    content: "";
    position: absolute;
    inset: -9px;
    border-radius: 50%;
    border: 2px dashed #10b981;
    animation: rotateRing 12s linear infinite;
}

.profile-frame img {
    width: 100%;
    height: 100%;
    border-radius: 50%;
    object-fit: cover;
    border: 4px solid white;
    display: block;
}

@keyframes rotateRing {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes profileFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-12px); }
}

@keyframes gradientMove {
    0%, 100% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
}
.hero-label {
    color: #a7f3d0;
    font-size: 13px;
    letter-spacing: 3px;
    font-weight: 800;
    position: relative;
    z-index: 2;
}

.hero-tags {
    position: relative;
    z-index: 2;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.13);
    color: white;
    border: 1px solid rgba(255,255,255,0.25);
    padding: 9px 15px;
    margin: 5px;
    border-radius: 25px;
    font-size: 12px;
}

/* Floating robot */

.robot {
    position: absolute;
    right: 7%;
    top: 25%;
    font-size: 85px;
    animation: float 3.5s ease-in-out infinite;
    filter: drop-shadow(0 10px 15px rgba(0,0,0,0.15));
    z-index: 3;
}

@keyframes float {
    0%, 100% {
        transform: translateY(0px) rotate(-3deg);
    }
    50% {
        transform: translateY(-18px) rotate(4deg);
    }
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(25px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Headings */

.section-title {
    color: #065f46;
    font-size: 30px;
    font-weight: 900;
    margin-top: 35px;
    margin-bottom: 8px;
}

.section-subtitle {
    color: #647b72;
    margin-bottom: 25px;
}

/* Cards */

.card {
    background: rgba(255,255,255,0.90);
    border: 1px solid #d1fae5;
    border-radius: 20px;
    padding: 24px;
    margin-bottom: 17px;
    box-shadow: 0 8px 25px rgba(6,78,59,0.05);
    transition: all 0.3s ease;
    animation: appear 0.7s ease;
}

.card:hover {
    transform: translateY(-7px);
    border-color: #34d399;
    box-shadow: 0 15px 35px rgba(16,185,129,0.14);
}

.card h3 {
    color: #047857;
    font-size: 19px;
    font-weight: 800;
}

.card p, .card li {
    color: #52675f;
    line-height: 1.75;
}

.card-label {
    display: inline-block;
    background: #d1fae5;
    color: #065f46;
    border-radius: 20px;
    padding: 6px 12px;
    font-size: 11px;
    font-weight: 700;
    margin-bottom: 10px;
}

/* Skill cards */

.skill-card {
    background: #ffffff;
    border: 1px solid #d1fae5;
    border-radius: 15px;
    padding: 16px;
    text-align: center;
    margin-bottom: 12px;
    transition: 0.3s;
    animation: appear 0.6s ease;
}

.skill-card:hover {
    transform: scale(1.04);
    background: #ecfdf5;
    border-color: #10b981;
}

.skill-card h4 {
    color: #047857;
    margin: 0;
    font-size: 14px;
}

/* Timeline */

.timeline {
    border-left: 3px solid #34d399;
    padding-left: 22px;
    margin: 20px 0;
}

.timeline-item {
    margin-bottom: 28px;
    position: relative;
}

.timeline-item:before {
    content: "";
    position: absolute;
    width: 12px;
    height: 12px;
    background: #10b981;
    border-radius: 50%;
    left: -30px;
    top: 5px;
    box-shadow: 0 0 0 5px #d1fae5;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(120deg, #059669, #10b981);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: 700;
    padding: 10px 20px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: #047857;
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(16,185,129,0.25);
    color: white;
}

/* Footer */

.footer {
    text-align: center;
    padding: 35px 10px;
    margin-top: 45px;
    color: #647b72;
    border-top: 1px solid #ccebdd;
}

/* Mobile */

@media(max-width: 750px) {
    .robot {
        font-size: 45px;
        right: 5%;
        top: 12%;
    }

    .hero {
        padding: 40px 22px;
    }
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("# 🌿 JEETESH")
    st.caption("PYTHON • AI/ML • BACKEND")

    st.markdown("---")

    page = st.radio(
        "EXPLORE PORTFOLIO",
        [
            "Home",
            "About Me",
            "Experience",
            "Education",
            "Technical Skills",
            "Machine Learning",
            "NLP Projects",
            "Other Projects",
            "Certifications",
            "Contact"
        ]
    )

    st.markdown("---")

    st.markdown("### 🟢 CURRENT STATUS")
    st.success("Immediate Joiner")

    st.markdown("### 📍 LOCATION")
    st.write("Indore, Madhya Pradesh, India")

    st.markdown("---")
    st.caption("Built with Python & Streamlit")


# =====================================================
# REUSABLE FUNCTIONS
# =====================================================

def project_card(title, description, technology, category):

    st.markdown(f"""
    <div class="card">
        <span class="card-label">{category}</span>
        <h3>{title}</h3>
        <p>{description}</p>
        <p><b>Technologies:</b> {technology}</p>
    </div>
    """, unsafe_allow_html=True)


def heading(title, subtitle=""):

    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def skill_card(skill):

    st.markdown(
        f'<div class="skill-card"><h4>✦ {skill}</h4></div>',
        unsafe_allow_html=True
    )


# =====================================================
# HOME
# =====================================================

if page == "Home":
    st.markdown("""
    <div class="hero">
        <div class="robot">🤖</div>
        <div class="hero-label">HELLO, WORLD! I'M</div>
        <h1>Jeetesh Gourav</h1>
        <p>
            Python Developer | Machine Learning Enthusiast<br>
            Building intelligent applications and reliable backend solutions.
        </p>
        <div class="hero-tags">
            <span class="hero-tag">Python</span>
            <span class="hero-tag">Machine Learning</span>
            <span class="hero-tag">NLP</span>
            <span class="hero-tag">Flask & Django</span>
            <span class="hero-tag">SQL</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    heading(
        "ABOUT MY JOURNEY",
        "A little introduction to my professional profile."
    )

    st.markdown("""
    <div class="card">
        <h3>👨‍💻 Computer Science & Engineering Graduate</h3>
        <p>
        I am a Computer Science and Engineering graduate specializing in
        Python development, with a strong foundation in Object-Oriented
        Programming, Data Structures and Algorithms, and SQL.
        </p>
        <p>
        I have hands-on experience with backend applications, REST APIs,
        data analysis, and machine learning concepts. I enjoy understanding
        new codebases, debugging problems, and building practical,
        data-driven solutions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    heading("PORTFOLIO HIGHLIGHTS")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Projects", "6")
    c2.metric("Internships", "2")
    c3.metric("Certifications", "3")
    c4.metric("CGPA", "7.97 / 10")

    heading("WHAT I WORK ON")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="card">
            <h3>🐍 Python Development</h3>
            <p>Backend applications, REST APIs, database integration,
            debugging, and problem solving.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="card">
            <h3>🧠 Machine Learning</h3>
            <p>Data preprocessing, exploratory analysis, predictive
            modelling, and classification.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="card">
            <h3>💬 NLP</h3>
            <p>Text preprocessing, feature extraction, and
            emotion classification.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("🌱 Open to opportunities | Immediate Joiner | Indore, India")


# =====================================================
# ABOUT ME
# =====================================================

elif page == "About Me":

    heading(
        "ABOUT ME",
        "Get to know more about my journey and passion."
    )

    col1, col2 = st.columns([2, 1], gap="large")

    with col1:
        st.markdown("""
        ### Hello! I'm Jeetesh Gourav 👋

        I am a Computer Science and Engineering graduate
        passionate about Python Development, Machine Learning,
        Data Analytics, and Backend Development.

        I enjoy solving problems, building intelligent
        applications, and learning new technologies.

        I have experience working with Python, SQL, Flask,
        Django, Machine Learning, and Natural Language Processing.

        **My Career Goal**

        To build impactful software solutions and grow as
        a Python Developer and Machine Learning Engineer.
        """)

    with col2:
        st.markdown("<div style='height: 220px'></div>",
                    unsafe_allow_html=True)

        if PROFILE_IMAGE.exists():
            import base64

            with open(PROFILE_IMAGE, "rb") as image_file:
                encoded_image = base64.b64encode(
                    image_file.read()
                ).decode("utf-8")

            st.markdown(f"""
                <div class="profile-wrapper">
                    <div class="profile-frame">
                        <img src="data:image/png;base64,{encoded_image}"
                             alt="Jeetesh Gourav">
                    </div>
                </div>
            """, unsafe_allow_html=True)


# =====================================================
# EXPERIENCE
# =====================================================

elif page == "Experience":

    heading(
        "PROFESSIONAL EXPERIENCE 💼",
        "My professional journey and internship experience."
    )

    # DATA ANALYST INTERNSHIP

    st.markdown("""
    <div class="timeline">
        <div class="timeline-item">
            <div class="card">
                <span class="card-label">JAN 2026 – MAY 2026</span>
                <h3>📊 Data Analyst Intern</h3>
                <p><b>HCL Career Shaper Program</b></p>
                <ul>
                    <li>Performed exploratory data analysis using Python, Pandas, and NumPy.</li>
                    <li>Analyzed datasets and provided actionable recommendations.</li>
                    <li>Developed data pipelines for cleaning, transformation, and feature engineering.</li>
                    <li>Extracted insights to improve data-driven processes.</li>
                    <li>Improved data quality through preprocessing and validation.</li>
                </ul>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # CYBERSECURITY INTERNSHIP
    # This is deliberately a separate HTML block.

    st.markdown("""
    <div class="timeline">
        <div class="timeline-item">
            <div class="card">
                <span class="card-label">JUN 2025 – JUL 2025</span>
                <h3>🔐 Cybersecurity Intern</h3>
                <p><b>Medicaps University – Palo Alto Lab</b></p>
                <ul>
                    <li>Monitored system logs and analyzed network traffic.</li>
                    <li>Configured firewall rules, NAT, and secure network zones.</li>
                    <li>Troubleshot network scenarios using TCP/IP and HTTP/HTTPS.</li>
                    <li>Diagnosed system failures and investigated root causes.</li>
                    <li>Improved system performance through log analysis and troubleshooting.</li>
                </ul>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# EDUCATION
# =====================================================

elif page == "Education":

    heading(
        "EDUCATION 🎓",
        "My academic background and qualifications."
    )

    st.markdown("""
    <div class="card">
        <span class="card-label">2022 – 2026</span>
        <h3>🎓 Bachelor of Technology</h3>
        <p><b>Computer Science and Engineering</b></p>
        <p>Medicaps University, Indore</p>
        <h3>CGPA: 7.97 / 10</h3>
        <p><b>Relevant Coursework:</b></p>
        <ul>
            <li>Data Structures and Algorithms</li>
            <li>Object-Oriented Programming</li>
            <li>Database Management Systems</li>
            <li>Operating Systems</li>
            <li>Computer Networks</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# TECHNICAL SKILLS
# =====================================================

elif page == "Technical Skills":

    heading(
        "TECHNICAL SKILLS ⚡",
        "Tools, technologies, and core competencies"
    )

    skills = {
        "🐍 Programming Language": [
            "Python"
        ],
        "🧩 Core CS Concepts": [
            "OOPs",
            "Data Structures & Algorithms",
            "DBMS"
        ],
        "🗄️ Database": [
            "SQL",
            "MySQL",
            "PostgreSQL"
        ],
        "⚙️ Backend Frameworks": [
            "Flask",
            "Django",
            "REST APIs"
        ],
        "🧠 Machine Learning & AI": [
            "Machine Learning Fundamentals",
            "Neural Networks",
            "CNN",
            "Generative AI"
        ],
        "📊 Data Analysis": [
            "Pandas",
            "NumPy",
            "Matplotlib",
            "Seaborn"
        ],
        "🛠️ DevOps & Tools": [
            "Docker",
            "Git",
            "GitHub",
            "Jupyter Notebook",
            "Google Colab"
        ],
        "🎨 Design & Prototyping": [
            "Figma"
        ],
        "💬 NLP": [
            "NLTK",
            "Text Preprocessing",
            "Bag of Words",
            "TF-IDF"
        ]
    }

    for category, items in skills.items():

        st.markdown(f"### {category}")

        cols = st.columns(3)

        for i, skill in enumerate(items):
            with cols[i % 3]:
                skill_card(skill)


# =====================================================
# MACHINE LEARNING PROJECTS
# =====================================================

elif page == "Machine Learning":

    heading(
        "MACHINE LEARNING PROJECTS 🧠",
        "Exploring data, developing models, and solving predictive problems."
    )

    project_card(
        "❤️ Heart Disease Prediction",
        """
        Analyzed a heart disease dataset containing patient health
        attributes. Performed exploratory data analysis, handled
        zero-value entries, encoded categorical variables, and
        standardized numerical features to prepare the data for
        binary classification.
        """,
        "Python, Pandas, NumPy, Seaborn, Matplotlib, Scikit-learn",
        "BINARY CLASSIFICATION – DATA PREPARATION"
    )

    project_card(
        "💰 Medical Insurance Cost Analysis",
        """
        Explored medical insurance data to understand factors associated
        with insurance charges. Performed data cleaning, categorical
        encoding, BMI feature engineering, scaling, correlation analysis,
        and chi-square statistical testing to prepare for cost prediction.
        """,
        "Python, Pandas, NumPy, SciPy, Seaborn, Scikit-learn",
        "REGRESSION – DATA ANALYSIS"
    )

    project_card(
        "🚢 Titanic Survival Prediction",
        """
        Developed a passenger survival classification workflow using
        Logistic Regression, K-Nearest Neighbors, Gaussian Naive Bayes,
        Decision Tree, and Support Vector Machine. Evaluated models using
        accuracy, confusion matrices, and classification reports.
        """,
        "Python, Pandas, Seaborn, Scikit-learn",
        "BINARY CLASSIFICATION"
    )

    st.info(
        "Note: Heart Disease and Medical Insurance projects currently "
        "focus on data preparation and analysis; predictive model "
        "training is a future development step."
    )


# =====================================================
# NLP PROJECTS
# =====================================================

elif page == "NLP Projects":

    heading(
        "NATURAL LANGUAGE PROCESSING 💬",
        "Understanding emotions and extracting meaning from text."
    )

    project_card(
        "😊 Text-Based Emotion Detection",
        """
        Developed a text emotion classification workflow using a labelled
        text dataset. Applied lowercasing, punctuation and number removal,
        emoji filtering, and stop-word removal using Python and NLTK.
        Explored Bag of Words and TF-IDF for text representation and
        trained Multinomial Naive Bayes and Logistic Regression models.
        """,
        "Python, Pandas, NLTK, CountVectorizer, TF-IDF, Scikit-learn",
        "MULTI-CLASS TEXT CLASSIFICATION"
    )

    heading("NLP WORKFLOW")

    workflow = [
        "Text Data Collection",
        "Text Cleaning and Normalization",
        "Stop Word Removal",
        "Text Vectorization",
        "Machine Learning Model Training",
        "Model Evaluation"
    ]

    for i, step in enumerate(workflow, 1):

        st.markdown(f"""
        <div class="card">
            <h3>STEP {i:02d} · {step}</h3>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# OTHER PROJECTS
# =====================================================

elif page == "Other Projects":

    heading(
        "SOFTWARE & AI PROJECTS 🚀",
        "Backend development, APIs, and applied AI."
    )

    project_card(
        "🏥 MedCare – AI-Based Medical Diagnosis Platform",
        """
        Built an AI-based medical diagnosis platform focused on MRI
        brain tumor detection using a VGG16-based CNN approach.
        Developed Flask REST APIs for prediction requests and worked
        on debugging, testing, performance optimization, and handling
        concurrent user requests.
        """,
        "Python, Flask, CNN, VGG16, SQL",
        "AI / MEDICAL IMAGING"
    )

    project_card(
        "🌦️ Sky Info – Weather Prediction System",
        """
        Built a weather application integrating external APIs for
        dynamic weather data retrieval. Worked on analyzing data
        patterns, backend processing, API error handling, and
        reliability improvements for consistent data flow.
        """,
        "Python, Machine Learning, REST APIs",
        "WEATHER APPLICATION"
    )


# =====================================================
# CERTIFICATIONS
# =====================================================

elif page == "Certifications":

    heading(
        "CERTIFICATIONS 🏅",
        "Professional learning and achievements"
    )

    certificates = [
        ("📊", "Introduction to Data Analytics", "IBM"),
        ("🐍", "Introduction to Python", "Infosys"),
        ("💻", "Introduction to Software Engineering", "IBM")
    ]

    for icon, name, issuer in certificates:

        st.markdown(f"""
        <div class="card">
            <h3>{icon} {name}</h3>
            <p>Issued by <b>{issuer}</b></p>
        </div>
        """, unsafe_allow_html=True)


# =====================================================
# CONTACT
# =====================================================

elif page == "Contact":

    heading(
        "LET'S CONNECT! 🤝",
        "Have an opportunity, project, or idea? Let's talk."
    )

    st.markdown("""
    <div class="card">
        <h3>👨‍💻 Jeetesh Gourav</h3>
        <p>📍 Indore, Madhya Pradesh, India</p>
        <p>📞 +91 </p>
        <p>📧 Jeeteshgourav290@gmail.com</p>
        <p>🟢 Immediate Joiner</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🔗 Professional Profiles")

    st.markdown(
        "[📧 Send Email](mailto:Jeeteshgourav290@gmail.com)"
    )

    # Replace these with your actual profile URLs.
    st.markdown("[💼 LinkedIn Profile](https://www.linkedin.com/)")
    st.markdown("[💻 GitHub Profile](https://github.com/)")

    st.markdown("---")

    st.markdown("### ✉️ Send a Message")

    with st.form("contact_form"):

        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message")

        submit = st.form_submit_button("Send Message 🚀")

        if submit:

            if name.strip() and email.strip() and message.strip():

                st.success(
                    "Thank you! Your message has been entered."
                )

                st.info(
                    "This demonstration form does not send emails yet. "
                    "Connect an email service to receive messages."
                )

            else:
                st.warning("Please complete all fields.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <h2>🌿 Thanks for Exploring My Portfolio</h2>
    <p>Designed & Developed by <b>Jeetesh Gourav</b></p>
    <p>
        Python | Machine Learning | Deep Learning |
        Neural Networks | LLMs | NLP | Backend Development
    </p>
    <p>© 2026 Jeetesh Gourav. All Rights Reserved.</p>
</div>
""", unsafe_allow_html=True)
