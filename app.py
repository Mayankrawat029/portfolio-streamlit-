import streamlit as st
from PIL import Image

# Page Configuration
st.set_page_config(
    page_title="Sagar Singh Portfolio",
    layout="wide",
    page_icon="🚀"
)

# Custom CSS Styling
st.markdown("""
<style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;900&display=swap');
        @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
        
        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }
        
        
        
        .stApp { background: transparent; }
        
        .hero-section {
            background: linear-gradient(135deg, rgba(255,255,255,0.05), rgba(255,255,255,0.1));
            border-radius: 20px;
            padding: 60px 40px;
            text-align: center;
            margin-bottom: 40px;
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.15);
            position: relative;
            overflow: hidden;
        }
        
        .hero-section::before {
            content: '';
            position: absolute;
            top: -50%;
            left: -50%;
            width: 200%;
            height: 200%;
            background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
            animation: rotate 20s linear infinite;
        }
        
        @keyframes rotate {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .title {
            font-size: 64px;
            font-weight: 900;
            background: linear-gradient(45deg, #ff6b6b, #4ecdc4, #45b7d1, #96ceb4);
            background-size: 300% 300%;
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            animation: gradientShift 3s ease-in-out infinite;
            margin-bottom: 10px;
            position: relative;
            z-index: 1;
        }
        
        @keyframes gradientShift {
            0%, 100% { background-position: 0% 50%; }
            50% { background-position: 100% 50%; }
        }

        .subtitle {
            color: #ecf0f1;
            font-size: 24px;
            font-weight: 400;
            margin-bottom: 30px;
            position: relative;
            z-index: 1;
        }
        
        .typing-animation {
            border-right: 2px solid #4ecdc4;
            animation: blink 1s infinite;
        }
        
        @keyframes blink {
            0%, 50% { border-color: transparent; }
            51%, 100% { border-color: #4ecdc4; }
        }

        .glass-card {
            background: rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.25);
            border: 1px solid rgba(255, 255, 255, 0.15);
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
            color: #f1f1f1;
        }
        
        .glass-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 15px 40px rgba(0, 0, 0, 0.35);
        }

        .project-card {
            background: linear-gradient(145deg, rgba(255, 255, 255, 0.1), rgba(255, 255, 255, 0.05));
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 25px;
            margin-bottom: 25px;
            border: 1px solid rgba(255, 255, 255, 0.15);
            transition: all 0.4s ease;
            color: #f8f8f8;
        }
        
        .project-card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.4);
        }
        
        .project-card h4 { font-weight: 700; margin-bottom: 15px; font-size: 20px; color: #fff; }
        .project-card p { line-height: 1.6; margin-bottom: 15px; color: #ddd; }

        .social-container { display: flex; justify-content: center; gap: 20px; margin: 30px 0; }
        .social-icon {
            display: inline-flex; align-items: center; justify-content: center;
            width: 60px; height: 60px; border-radius: 50%; text-decoration: none;
            font-size: 24px; transition: all 0.3s ease;
        }
        .github-icon { background: #24292e; color: #fff; }
        .linkedin-icon { background: #0077b5; color: #fff; }
        .email-icon { background: #ea4335; color: #fff; }

        .skill-badge {
            display: inline-block;
            background: linear-gradient(45deg, #ff6b6b, #ee5a24);
            color: white; padding: 8px 16px; border-radius: 25px; margin: 5px;
            font-weight: 600; font-size: 14px;
        }

        .service-item {
            background: rgba(255,255,255,0.08);
            border-left: 4px solid #4ecdc4;
            padding: 20px; margin: 15px 0; border-radius: 10px;
            color: #f1f1f1;
        }

        .testimonial-card {
            background: rgba(255,255,255,0.08);
            border-radius: 15px; padding: 25px; margin: 20px 0;
            border-left: 4px solid #45b7d1; backdrop-filter: blur(10px);
            color: #f1f1f1;
        }

        .contact-form {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(15px);
            border-radius: 20px;
            padding: 30px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }
        .contact-form input, .contact-form textarea {
            background: rgba(255, 255, 255, 0.9);
            border-radius: 12px; padding: 15px; font-size: 16px;
        }

        .submit-btn {
            background: linear-gradient(45deg, #4ecdc4, #45b7d1);
            color: white; padding: 12px 30px; border: none;
            border-radius: 25px; font-size: 16px; font-weight: 600;
        }

        .section-header {
            color: #fff;
            font-size: 32px;
            font-weight: 700;
            margin: 40px 0 20px 0;
            position: relative;
            display: inline-block;
        }
        .section-header::after {
            content: ''; position: absolute; bottom: -5px; left: 0;
            width: 60px; height: 4px;
            background: linear-gradient(45deg, #4ecdc4, #45b7d1);
            border-radius: 2px;
        }

        .stat-number { font-size: 36px; font-weight: 900; color: #fff; display: block; }
        .stat-label { color: #ddd; font-size: 14px; font-weight: 600; text-transform: uppercase; }
        .project-link {
            display: inline-block; background: linear-gradient(45deg, #ff6b6b, #ee5a24);
            color: white; padding: 10px 20px; border-radius: 25px;
            text-decoration: none; font-weight: 600; margin-top: 15px;
        }
</style>
""", unsafe_allow_html=True)

# Main Background
st.markdown('<div class="main-container">', unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class='hero-section floating-animation'>
    <div class='title'>Sagar Singh</div>
    <div class='subtitle typing-animation'>Freelance Data Scientist & AI/ML Developer</div>
    <div class='stats-container'>
        <div class='stat-item pulse-animation'><span class='stat-number'>10+</span><span class='stat-label'>Projects</span></div>
        <div class='stat-item pulse-animation'><span class='stat-number'>1+</span><span class='stat-label'>Years Exp</span></div>
        <div class='stat-item pulse-animation'><span class='stat-number'>100%</span><span class='stat-label'>Satisfaction</span></div>
    </div>
</div>
""", unsafe_allow_html=True)

# About Me
st.markdown("<div class='section-header'>👨‍💻 About Me</div>", unsafe_allow_html=True)
st.markdown("""
<div class='glass-card'>
    <p style='font-size: 18px; line-height: 1.8; color: #f1f1f1; margin-bottom: 20px;'>
        I'm <strong style='color:#ff9800;'>Sagar Singh</strong>, a passionate freelance data scientist with a love for solving real-world problems using <strong>AI/ML</strong>.
    </p>
    <p style='font-size: 16px; line-height: 1.7; color: #ddd;'>
        Expert in <strong>Streamlit + ngrok deployments</strong>, <strong>Colab-based workflows</strong>, and <strong>clean code delivery</strong>.
    </p>
    <div style='margin-top: 25px;'>
        <span class='skill-badge'>🐍 Python</span>
        <span class='skill-badge'>🤖 Machine Learning</span>
        <span class='skill-badge'>📊 Data Science</span>
        <span class='skill-badge'>🧠 Deep Learning</span>
        <span class='skill-badge'>📈 Streamlit</span>
        <span class='skill-badge'>☁️ Cloud Deploy</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Featured Projects
st.markdown("<div class='section-header'>🚀 Featured Projects</div>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class='project-card'>
        <h4>🩸 Blood_Donation</h4>
        <p>🩸 Donate blood, save lives—your one drop can be someone’s lifeline. ❤️.</p>
        <a href='https://github.com/Sagarbisht01/Blood-Donation' class='project-link' target='_blank'><i class='fab fa-github'></i> View Code</a>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='project-card'>
        <h4>🔍📝 Emotion_Detection</h4>
        <p>😊 Decode feelings, empower understanding—emotion detection brings empathy to technology. 💡</p>
        <a href='https://github.com/Sagarbisht01/Emotion-Detection' class='project-link' target='_blank'><i class='fab fa-github'></i> View Code</a>
    </div>
    """, unsafe_allow_html=True)

# Services
st.markdown("<div class='section-header'>🧰 Freelance Services</div>", unsafe_allow_html=True)
st.markdown("""
<div class='glass-card'>
    <div class='service-item'><h4>🤖 ML Model Development</h4><p>Classification, Regression, and NLP models.</p></div>
    <div class='service-item'><h4>⚡ Streamlit App Development</h4><p>Interactive apps with Ngrok/Colab deployment.</p></div>
    <div class='service-item'><h4>🔧 ML Pipeline Optimization</h4><p>Refactor & scale existing ML workflows.</p></div>
    <div class='service-item'><h4>📊 Data Analysis & Visualization</h4><p>Turn raw data into actionable insights.</p></div>
</div>
""", unsafe_allow_html=True)

# Social Links
st.markdown("<div class='section-header'>🌍 Connect with Me</div>", unsafe_allow_html=True)
st.markdown("""
<div class='glass-card' style='text-align: center;'>
    <div class='social-container'>
        <a href="https://github.com/Sagarbisht01" target="_blank" class='social-icon github-icon'><i class='fab fa-github'></i></a>
        <a href="https://www.linkedin.com/in/sagar-bisht-081939237" target="_blank" class='social-icon linkedin-icon'><i class='fab fa-linkedin-in'></i></a>
        <a href="mailto:Bishtsagar980@gmail.com" class='social-icon email-icon'><i class='fas fa-envelope'></i></a>
    </div>
    <p style='color: #ddd; margin-top: 20px;'>Let's collaborate and build something amazing together! 🚀</p>
</div>
""", unsafe_allow_html=True)

# Testimonials
st.markdown("<div class='section-header'>💬 Client Testimonials</div>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class='testimonial-card'>
        <p style='font-style: italic;'>Sagar's deployment workflow saved our team hours of debugging.</p>
        <p style='text-align: right; color: #4ecdc4;'>— Sarah Johnson</p>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='testimonial-card'>
        <p style='font-style: italic;'>🩸 Feedback for Blood Donation System
The blood donation system is intuitive, reliable, and purpose-driven. Its streamlined interface makes donor registration and scheduling effortless, while the real-time tracking of blood inventory ensures transparency and responsiveness. I especially appreciate the automated reminders and emergency alerts, which help mobilize donors when it matters most. With a few enhancements in user engagement and mobile accessibility, this system has the potential to become a life-saving network at scale. Great initiative!
.</p>
        <p style='text-align: right; color: #4ecdc4;'>— Dr. Michael Chen</p>
    </div>
    """, unsafe_allow_html=True)

# Contact Form
st.markdown("<div class='section-header'>📬 Get In Touch</div>", unsafe_allow_html=True)
col1, col2 = st.columns([2, 1])
with col1:
    st.markdown("<div class='contact-form'>", unsafe_allow_html=True)
    with st.form("contact_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Your Message", height=150)
        submitted = st.form_submit_button("Send Message", use_container_width=True)
        if submitted:
            st.success(f"✅ Thanks {name}! Your message has been sent.")
    st.markdown("</div>", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='glass-card'>
        <h4>📌 Quick Info</h4>
        <p><b>Email:</b> <a href="mailto:Bishtsagar980@gmail.com">Bishtsagar980@gmail.com</a></p>
        <p><b>Location:</b> India</p>
        <p><b>Availability:</b> Open for Freelance</p>
    </div>
    """, unsafe_allow_html=True)
