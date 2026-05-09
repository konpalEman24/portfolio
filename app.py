import streamlit as st

# Page Config
st.set_page_config(
    page_title="My Portfolio",
    page_icon="💼",
    layout="wide"
)

# Custom CSS — Elegant & Professional
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Inter:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0f0f0f 0%, #1a1a2e 50%, #16213e 100%);
    color: #e8e8e8;
}

#MainMenu, footer, header { visibility: hidden; }

.hero-container {
    text-align: center;
    padding: 4rem 2rem 3rem;
    border-bottom: 1px solid rgba(197, 164, 100, 0.2);
    margin-bottom: 3rem;
}
.hero-tag {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #c5a464;
    border: 1px solid rgba(197, 164, 100, 0.4);
    padding: 5px 16px;
    border-radius: 2px;
    margin-bottom: 1.5rem;
}
.hero-name {
    font-family: 'Playfair Display', serif;
    font-size: 4rem;
    font-weight: 700;
    color: #f5f0e8;
    line-height: 1.1;
    margin-bottom: 1rem;
    letter-spacing: -0.02em;
}
.hero-name span { color: #c5a464; font-style: italic; }
.hero-subtitle {
    font-size: 0.95rem;
    font-weight: 300;
    color: #888;
    letter-spacing: 0.08em;
}
.hero-subtitle b { color: #c5a464; font-weight: 500; }

.section-wrapper {
    max-width: 860px;
    margin: 0 auto 3rem auto;
    padding: 0 1.5rem;
}
.section-label {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #c5a464;
    margin-bottom: 0.6rem;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.9rem;
    font-weight: 600;
    color: #f5f0e8;
    margin-bottom: 1.4rem;
    padding-bottom: 0.8rem;
    border-bottom: 1px solid rgba(197, 164, 100, 0.15);
}
.about-text {
    font-size: 1.05rem;
    line-height: 1.85;
    color: #aaa;
    font-weight: 300;
}
.about-text strong { color: #e8e8e8; font-weight: 500; }

.skills-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-top: 0.5rem;
}
.skill-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(197, 164, 100, 0.15);
    border-radius: 8px;
    padding: 1rem 1.2rem;
    display: flex;
    align-items: center;
    gap: 10px;
}
.skill-card:hover { border-color: rgba(197, 164, 100, 0.5); }
.skill-icon { font-size: 1.4rem; }
.skill-name {
    font-size: 0.9rem;
    font-weight: 500;
    color: #d4d4d4;
    letter-spacing: 0.02em;
}

.contact-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 12px;
    margin-top: 0.5rem;
}
.contact-card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(197, 164, 100, 0.15);
    border-radius: 8px;
    padding: 1.2rem 1.4rem;
    text-align: center;
}
.contact-card-icon { font-size: 1.6rem; margin-bottom: 0.4rem; }
.contact-card-label {
    font-size: 0.68rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: #c5a464;
    margin-bottom: 0.3rem;
}
.contact-card-value { font-size: 0.88rem; color: #ccc; }
.contact-card-value a { color: #ccc; text-decoration: none; }
.contact-card-value a:hover { color: #c5a464; }

.gold-divider {
    width: 60px;
    height: 2px;
    background: linear-gradient(90deg, #c5a464, transparent);
    margin: 0 auto 2.5rem auto;
}
</style>
""", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-container">
    <div class="hero-tag">Portfolio · 2025</div>
    <div class="hero-name">Konpal <span>Eman</span></div>
    <div class="hero-subtitle">
        <b>Python AI Developer</b> &nbsp;·&nbsp; Machine Learning &nbsp;·&nbsp; Image Generation
    </div>
</div>
<div class="gold-divider"></div>
""", unsafe_allow_html=True)

# ── ABOUT ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrapper">
    <div class="section-label">Introduction</div>
    <div class="section-title">About Me</div>
    <div class="about-text">
        I am a <strong>Computer Science student</strong> passionate about AI and Machine Learning.
        I build intelligent solutions using Python — from <strong>medical AI models</strong>
        to <strong>image generation applications</strong> that push the boundaries of what technology can create.
    </div>
</div>
""", unsafe_allow_html=True)

# ── SKILLS ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrapper">
    <div class="section-label">Expertise</div>
    <div class="section-title">Skills</div>
    <div class="skills-grid">
        <div class="skill-card"><span class="skill-icon">🐍</span><span class="skill-name">Python</span></div>
        <div class="skill-card"><span class="skill-icon">🤖</span><span class="skill-name">Machine Learning</span></div>
        <div class="skill-card"><span class="skill-icon">📊</span><span class="skill-name">Streamlit</span></div>
        <div class="skill-card"><span class="skill-icon">🎨</span><span class="skill-name">Image Generation</span></div>
        <div class="skill-card"><span class="skill-icon">💬</span><span class="skill-name">NLP</span></div>
        <div class="skill-card"><span class="skill-icon">🧠</span><span class="skill-name">Deep Learning</span></div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── CONTACT ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="section-wrapper">
    <div class="section-label">Get In Touch</div>
    <div class="section-title">Contact</div>
    <div class="contact-grid">
        <div class="contact-card">
            <div class="contact-card-icon">💼</div>
            <div class="contact-card-label">LinkedIn</div>
            <div class="contact-card-value"><a href="https://www.linkedin.com/in/konpal-eman-1b9048384/" target="_blank">Konpal Eman</a></div>
        </div>
        <div class="contact-card">
            <div class="contact-card-icon">🐙</div>
            <div class="contact-card-label">GitHub</div>
            <div class="contact-card-value"><a href="https://github.com/konpalEman24" target="_blank">konpalEman24</a></div>
        </div>
        <div class="contact-card">
            <div class="contact-card-icon">📧</div>
            <div class="contact-card-label">Email</div>
            <div class="contact-card-value">konpaleman24@gmail.com</div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)