import streamlit as st
import streamlit.components.v1 as components
import base64
import os

# Page setup
st.set_page_config(layout="wide", page_title="Portfolio")

# In image_9091d8.png, index.html is in the main folder
html_file = "index.html"

if os.path.exists(html_file):
    with open(html_file, "r", encoding="utf-8") as f:
        html_content = f.read()
    
    # We add a height to make sure the scrollbar works for your full CV
    components.html(html_content, height=2000, scrolling=True)
else:
    st.error("Cannot find index.html. Check the file name in your repo!")


# --- UTILS ---
def load_file(file_path):
    """Loads text content from a file."""
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""

def get_base64_image(image_path):
    """Encodes an image to a base64 string."""
    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    return ""

# Load external assets
css = load_file("assets/style.css")
js = load_file("assets/script.js")
html_template = load_file("assets/index.html")
profile_b64 = get_base64_image("assets/profile.jpg")

# Inject custom JavaScript for interactive effects and navigation
components.html(f"<script>{js}</script>", height=0, width=0)

# Configure the Streamlit page
st.set_page_config(
    page_title="Iqra Gulzar | Data Scientist & Support Engineer",
    page_icon="👩‍💻",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom Premium CSS and HTML structure for background effects
st.markdown(f"""
<style>
{css}
</style>

<!-- Background Orbs and Mouse Glow Spotlight -->
<div class="mouse-glow"></div>
<div class="bg-orb orb-1"></div>
<div class="bg-orb orb-2"></div>
<div class="bg-orb orb-3"></div>

<!-- Animated CSS Particles -->
<div class="particles-container">
    <div class="particle" style="width: 2px; height: 2px; top: 90%; left: 10%; animation-duration: 15s;"></div>
    <div class="particle" style="width: 3px; height: 3px; top: 80%; left: 30%; animation-duration: 25s;"></div>
    <div class="particle" style="width: 2px; height: 2px; top: 70%; left: 50%; animation-duration: 20s;"></div>
    <div class="particle" style="width: 4px; height: 4px; top: 60%; left: 80%; animation-duration: 18s;"></div>
    <div class="particle" style="width: 2px; height: 2px; top: 50%; left: 20%; animation-duration: 22s;"></div>
    <div class="particle" style="width: 3px; height: 3px; top: 40%; left: 60%; animation-duration: 28s;"></div>
    <div class="particle" style="width: 2px; height: 2px; top: 30%; left: 90%; animation-duration: 12s;"></div>
    <div class="particle" style="width: 3px; height: 3px; top: 20%; left: 40%; animation-duration: 30s;"></div>
</div>
""", unsafe_allow_html=True)

# ----------------- DATA PREPARATION -----------------
# Generate Skills HTML dynamically
skills = {
    "AI & Machine Learning": [
        "Supervised & Unsupervised Learning", "Neural Networks & CNNs", "Computer Vision (OpenCV, FER)", 
        "Image Processing", "PyTorch", "TensorFlow", "Scikit-Learn", "NLP", "RAG Systems", 
        "Predictive Modelling", "Hyperparameter Tuning", "Model Evaluation"
    ],
    "Data Engineering & Analysis": [
        "Python (Pandas, NumPy)", "SQL (PostgreSQL, BigQuery)", "ETL Pipelines", 
        "Power BI", "Tableau", "Altair", "Statistical Analysis", "Data Visualization",
        "Data Cleaning & Preprocessing", "RStudio"
    ],
    "Cloud & Big Data": [
        "AWS (EC2, S3)", "GCP (Dataproc)", "Apache Spark", "PySpark", "Hadoop (HDFS)", 
        "Distributed Computing", "Multi-Cloud Infrastructure", "MLOps"
    ],
    "Networking & Systems": [
        "Ubuntu / Linux Admin", "Windows Admin", "SSH Tunneling", "Cybersecurity",
        "VPC & Network Config", "Shell Scripting (Bash)", "Server Management", "Virtual Machines"
    ],
    "Management & Compliance": [
        "Data Governance & Ethics", "Information Systems Management", "Cybersecurity Risk Assessment", 
        "Data Privacy & Compliance", "Agile / Scrum Methodologies", "System Analysis & Design", "SDLC"
    ],
    "Programming": [
        "Python", "Java", "R", "SQL", "Vercel (Deployment)"
    ],
    "Engineering & Pre-sales": [
        "ELV System Design", "CCTV & Access Control", "BOQ Preparation", 
        "Technical Submittals", "Cost Estimations"
    ]
}

skills_html = ""
for category, tag_list in skills.items():
    tags_html = "".join([f"<span class='skill-tag'>{tag}</span>" for tag in tag_list])
    skills_html += f"""
<div class='glass-card' style='text-align: center; margin-bottom: 0;'>
<h3 style='font-size: 1.2rem; color: #f8fafc; margin-bottom: 1rem;'>{category}</h3>
<div>{tags_html}</div>
</div>
"""

# Generate Certifications HTML
certs = ["IT Essentials", "Cybersecurity Essentials", "Computer Networks", "IoT Connecting Things", "Routing and Switching", "Enterprise Networking Security", "Linux Administration System", "Database Management Essentials"]
certs_html = "".join([f"<span class='skill-tag'>{cert}</span>" for cert in certs])

# ----------------- RENDER TEMPLATE -----------------
# Replace placeholders in the HTML template
final_html = html_template.replace("{{profile_b64}}", profile_b64)
final_html = final_html.replace("{{skills_content}}", skills_html)
final_html = final_html.replace("{{certs_content}}", certs_html)

# Inject the final structured HTML
st.markdown(final_html, unsafe_allow_html=True)
